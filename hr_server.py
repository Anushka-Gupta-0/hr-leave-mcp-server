from mcp.server.fastmcp import FastMCP
import mysql.connector

# MCP Server
mcp = FastMCP("hr-leave-server")

# Database Connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Anushka@112",
        database="hr_leave_db"
    )

# ✅ READ - Sare employees dekho
@mcp.tool()
def get_all_employees() -> str:
    """Get all employees from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()
    result = ""
    for row in rows:
        result += f"ID: {row[0]} | Name: {row[1]} | Dept: {row[3]} | Position: {row[4]}\n"
    return result

# ✅ READ - Sari leave requests dekho
@mcp.tool()
def get_leave_requests() -> str:
    """Get all leave requests with employee names."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT lr.id, e.name, lt.leave_name, lr.start_date, 
               lr.end_date, lr.reason, lr.status
        FROM leave_requests lr
        JOIN employees e ON lr.employee_id = e.id
        JOIN leave_types lt ON lr.leave_type_id = lt.id
    """)
    rows = cursor.fetchall()
    conn.close()
    result = ""
    for row in rows:
        result += f"ID: {row[0]} | {row[1]} | {row[2]} | {row[3]} to {row[4]} | Status: {row[6]}\n"
    return result

# ✅ CREATE - Naya leave request daalo
@mcp.tool()
def apply_leave(employee_id: int, leave_type_id: int, start_date: str, end_date: str, reason: str) -> str:
    """Apply for a new leave request."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO leave_requests (employee_id, leave_type_id, start_date, end_date, reason)
        VALUES (%s, %s, %s, %s, %s)
    """, (employee_id, leave_type_id, start_date, end_date, reason))
    conn.commit()
    conn.close()
    return f"Leave applied successfully!"

# ✅ UPDATE - Leave status update karo
@mcp.tool()
def update_leave_status(leave_id: int, status: str) -> str:
    """Update leave request status - Approved or Rejected."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE leave_requests SET status=%s WHERE id=%s", (status, leave_id))
    conn.commit()
    conn.close()
    return f"Leave ID {leave_id} status updated to {status}!"

# ✅ DELETE - Leave request delete karo
@mcp.tool()
def delete_leave_request(leave_id: int) -> str:
    """Delete a leave request by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM leave_requests WHERE id=%s", (leave_id,))
    conn.commit()
    conn.close()
    return f"Leave ID {leave_id} deleted successfully!"

if __name__ == "__main__":
    mcp.run(transport="stdio")
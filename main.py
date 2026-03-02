import random
from fastmcp import FastMCP

mcp = FastMCP(name="my mcp")

@mcp.tool()
def random_num(a,b)->int:
    return random.randint(a,b)


if __name__=="__main__":
    mcp.run()
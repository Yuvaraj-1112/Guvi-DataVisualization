import pandas as pd
from bokeh.plotting import figure, show
from bokeh.models import HoverTool, ColumnDataSource

# Load data
data = pd.read_csv("sales_data.csv")
data["Date"] = pd.to_datetime(data["Date"], format="%d-%m-%Y")

source = ColumnDataSource(data)

# Create figure
p = figure(
    title="Monthly Sales Trend",
    x_axis_type="datetime",
    x_axis_label="Date",
    y_axis_label="Sales Amount",
    tools="pan,wheel_zoom,box_zoom,reset"
)

# Plot line and points
p.line(x="Date", y="Revenue", source=source, line_width=3)
p.circle(x="Date", y="Revenue", source=source, size=8, marker="circle")


# Hover tool (FIXED)
hover = HoverTool(
    tooltips=[
        ("Date", "@Date{%F}"),
        ("Sales", "@Revenue"),
        ("Product", "@Product")
    ],
    formatters={
        "@Date": "datetime"
    }
)

p.add_tools(hover)

show(p)

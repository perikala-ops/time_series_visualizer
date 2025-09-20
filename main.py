# main.py
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

if __name__ == "__main__":
    # Run and save the plots
    print("Drawing line plot...")
    draw_line_plot()

    print("Drawing bar plot...")
    draw_bar_plot()

    print("Drawing box plots...")
    draw_box_plot()

    print("All plots generated successfully! Check your folder for PNG files.")

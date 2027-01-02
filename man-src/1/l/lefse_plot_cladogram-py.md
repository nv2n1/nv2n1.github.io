---
title: "lefse_plot_cladogram.py(1)"
name: "lefse_plot_cladogram-py"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lefse_plot_cladogram-py/"
description: "lefse_plot_cladogram.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>lefse_plot_cladogram.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: lefse_plot_cladogram.py [-h] [--clade_sep CLADE_SEP]</p>
<dl> 
<dt>[--max_lev MAX_LEV]</dt> 
<dd>[--max_point_size MAX_POINT_SIZE] [--min_point_size MIN_POINT_SIZE] [--point_edge_width MARKEREDGEWIDTH] [--siblings_connector_width SIBLINGS_CONNECTOR_WIDTH] [--parents_connector_width PARENTS_CONNECTOR_WIDTH] [--radial_start_lev RADIAL_START_LEV] [--labeled_start_lev LABELED_START_LEV] [--labeled_stop_lev LABELED_STOP_LEV] [--abrv_start_lev ABRV_START_LEV] [--abrv_stop_lev ABRV_STOP_LEV] [--expand_void_lev EXPAND_VOID_LEV] [--class_legend_vis CLASS_LEGEND_VIS] [--colored_connector COLORED_CONNECTORS] [--alpha ALPHA] [--title TITLE] [--sub_clade SUB_CLADE] [--title_font_size TITLE_FONT_SIZE] [--right_space_prop R_PROP] [--left_space_prop L_PROP] [--label_font_size LABEL_FONT_SIZE] [--background_color {k,w}] [--colored_labels {0,1}] [--class_legend_font_size CLASS_LEGEND_FONT_SIZE] [--dpi DPI] [--format {png,svg,pdf}] [--all_feats ALL_FEATS] INPUT_FILE OUTPUT_FILE</dd>
</dl>
<p>Cladoplot</p> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT_FILE</dt> 
<dd>tab delimited input file</dd> 
<dt>OUTPUT_FILE</dt> 
<dd>the file for the output image</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
<p><b>--clade_sep</b> CLADE_SEP</p>
<p><b>--max_lev</b> MAX_LEV</p>
<p><b>--max_point_size</b> MAX_POINT_SIZE</p>
<p><b>--min_point_size</b> MIN_POINT_SIZE</p>
<p><b>--point_edge_width</b> MARKEREDGEWIDTH</p>
<p><b>--siblings_connector_width</b> SIBLINGS_CONNECTOR_WIDTH</p>
<p><b>--parents_connector_width</b> PARENTS_CONNECTOR_WIDTH</p>
<p><b>--radial_start_lev</b> RADIAL_START_LEV</p>
<p><b>--labeled_start_lev</b> LABELED_START_LEV</p>
<p><b>--labeled_stop_lev</b> LABELED_STOP_LEV</p>
<p><b>--abrv_start_lev</b> ABRV_START_LEV</p>
<p><b>--abrv_stop_lev</b> ABRV_STOP_LEV</p>
<p><b>--expand_void_lev</b> EXPAND_VOID_LEV</p>
<p><b>--class_legend_vis</b> CLASS_LEGEND_VIS</p>
<p><b>--colored_connector</b> COLORED_CONNECTORS</p>
<p><b>--alpha</b> ALPHA</p>
<p><b>--title</b> TITLE</p>
<p><b>--sub_clade</b> SUB_CLADE</p>
<p><b>--title_font_size</b> TITLE_FONT_SIZE</p>
<p><b>--right_space_prop</b> R_PROP</p>
<p><b>--left_space_prop</b> L_PROP</p>
<p><b>--label_font_size</b> LABEL_FONT_SIZE</p>
<dl> 
<dt><b>--background_color</b> {k,w}</dt> 
<dd>set the color of the background</dd> 
<dt><b>--colored_labels</b> {0,1}</dt> 
<dd>draw the label with class color (1) or in black (0)</dd>
</dl>
<p><b>--class_legend_font_size</b> CLASS_LEGEND_FONT_SIZE</p>
<p><b>--dpi</b> DPI</p>
<dl> 
<dt><b>--format</b> {png,svg,pdf}</dt> 
<dd>the format for the output file</dd>
</dl>
<p><b>--all_feats</b> ALL_FEATS</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

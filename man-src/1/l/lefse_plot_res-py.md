---
title: "lefse_plot_res.py(1)"
name: "lefse_plot_res-py"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lefse_plot_res-py/"
description: "lefse_plot_res.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>lefse_plot_res.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: lefse_plot_res.py [-h] [--feature_font_size FEATURE_FONT_SIZE]</p>
<dl> 
<dt>[--format {png,svg,pdf}] [--dpi DPI] [--title TITLE]</dt> 
<dd>[--title_font_size TITLE_FONT_SIZE] [--class_legend_font_size CLASS_LEGEND_FONT_SIZE] [--width WIDTH] [--height HEIGHT] [--left_space LS] [--right_space RS] [--orientation {h,v}] [--autoscale {0,1}] [--background_color {k,w}] [--subclades N_SCL] [--max_feature_len MAX_FEATURE_LEN] [--all_feats ALL_FEATS] [--otu_only] [--report_features] INPUT_FILE OUTPUT_FILE</dd>
</dl>
<p>Plot results</p> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT_FILE</dt> 
<dd>tab delimited input file</dd> 
<dt>OUTPUT_FILE</dt> 
<dd>the file for the output image</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--feature_font_size</b> FEATURE_FONT_SIZE</dt> 
<dd>the file for the output image</dd> 
<dt><b>--format</b> {png,svg,pdf}</dt> 
<dd>the format for the output file</dd>
</dl>
<p><b>--dpi</b> DPI</p>
<p><b>--title</b> TITLE</p>
<p><b>--title_font_size</b> TITLE_FONT_SIZE</p>
<p><b>--class_legend_font_size</b> CLASS_LEGEND_FONT_SIZE</p>
<p><b>--width</b> WIDTH</p>
<dl> 
<dt><b>--height</b> HEIGHT</dt> 
<dd>only for vertical histograms</dd>
</dl>
<p><b>--left_space</b> LS</p>
<p><b>--right_space</b> RS</p>
<p><b>--orientation</b> {h,v}</p>
<p><b>--autoscale</b> {0,1}</p>
<dl> 
<dt><b>--background_color</b> {k,w}</dt> 
<dd>set the color of the background</dd> 
<dt><b>--subclades</b> N_SCL</dt> 
<dd>number of label levels to be displayed (starting from the leaves, <b>-1</b> means all the levels, 1 is default )</dd> 
<dt><b>--max_feature_len</b> MAX_FEATURE_LEN</dt> 
<dd>Maximum length of feature strings (def 60)</dd>
</dl>
<p><b>--all_feats</b> ALL_FEATS</p>
<dl> 
<dt><b>--otu_only</b></dt> 
<dd>Plot only species resolved OTUs (as opposed to all levels)</dd> 
<dt><b>--report_features</b></dt> 
<dd>Report important features to STDOUT</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

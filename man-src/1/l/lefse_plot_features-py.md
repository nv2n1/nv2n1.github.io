---
title: "lefse_plot_features.py(1)"
name: "lefse_plot_features-py"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lefse_plot_features-py/"
description: "lefse_plot_features.py – determine features of organisms, clades, taxonomic units, genes"
---

<p>lefse_plot_features.py – determine features of organisms, clades, taxonomic units, genes</p> <h2>DESCRIPTION</h2>
<p>usage: lefse_plot_features.py [-h] [--width WIDTH] [--height HEIGHT]</p>
<dl> 
<dt>[--top TOP] [--bot BOT]</dt> 
<dd>[--title_font_size TITLE_FONT_SIZE] [--class_font_size CLASS_FONT_SIZE] [--class_label_pos {up,down}] [--subcl_mean {y,n}] [--subcl_median {y,n}] [--font_size FONT_SIZE] [-n flt] [--format {png,pdf,svg}] [-f {all,diff,one}] [--feature_name FEATURE_NAME] [--feature_num FEATURE_NUM] [--archive {zip,none}] [--background_color {k,w}] [--dpi DPI] INPUT_FILE INPUT_FILE OUTPUT_FILE</dd>
</dl>
<p>Cladoplot</p> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT_FILE</dt> 
<dd>dataset files</dd> 
<dt>INPUT_FILE</dt> 
<dd>LEfSe output file</dd> 
<dt>OUTPUT_FILE</dt> 
<dd>the file for the output (the zip file if an archive is required, the output directory otherwise)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
<p><b>--width</b> WIDTH</p>
<p><b>--height</b> HEIGHT</p>
<dl> 
<dt><b>--top</b> TOP</dt> 
<dd>set maximum y limit (<b>-1</b>.0 means automatic limit)</dd> 
<dt><b>--bot</b> BOT</dt> 
<dd>set minimum y limit (default 0.0, <b>-1</b>.0 means automatic limit)</dd>
</dl>
<p><b>--title_font_size</b> TITLE_FONT_SIZE</p>
<p><b>--class_font_size</b> CLASS_FONT_SIZE</p>
<p><b>--class_label_pos</b> {up,down}</p>
<p><b>--subcl_mean</b> {y,n}</p>
<p><b>--subcl_median</b> {y,n}</p>
<p><b>--font_size</b> FONT_SIZE</p>
<dl> 
<dt><b>-n</b> flt</dt> 
<dd>unused</dd> 
<dt><b>--format</b> {png,pdf,svg}</dt> 
<dd>the format for the output file</dd> 
<dt><b>-f</b> {all,diff,one}</dt> 
<dd>whether to plot all features (all), only those differentially abundant according to LEfSe or only one (the one given with <b>--feature_name</b>)</dd> 
<dt><b>--feature_name</b> FEATURE_NAME</dt> 
<dd>The name of the feature to plot (levels separated by .)</dd> 
<dt><b>--feature_num</b> FEATURE_NUM</dt> 
<dd>The number of the feature to plot</dd>
</dl>
<p><b>--archive</b> {zip,none}</p>
<dl> 
<dt><b>--background_color</b> {k,w}</dt> 
<dd>set the color of the background</dd>
</dl>
<p><b>--dpi</b> DPI</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

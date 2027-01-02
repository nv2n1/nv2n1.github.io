---
title: "muplot(1)"
name: "muplot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-muplot/"
description: "muplot – plot a multi-curve figure from multiple data by using Gnuplot"
---

<p>muplot – plot a multi-curve figure from multiple data by using Gnuplot</p> <h2>SYNOPSIS</h2>
<pre><code>muplot [OPTION]... [STYLE] [FILE] [AXES] [FILE] [AXES] ...</code></pre><h2>DESCRIPTION</h2>
<p>Muplot is a simple, non-interactive gnuplot-wrapper to plot a multi-curve figure from multiple data (files). It can produce PostScript, PDF, PNG or JPEG output file formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>|-H</dt> 
<dd>display help</dd> 
<dt><b>-h</b></dt> 
<dd>display short help</dd> 
<dt><b>-V</b></dt> 
<dd>print program version number</dd> 
<dt><b>-s</b></dt> 
<dd>create PostScript-file</dd> 
<dt><b>-S</b></dt> 
<dd>send PostScript output to STDOUT (the same as '-s -o -')</dd> 
<dt><b>-n</b></dt> 
<dd>create PNG-file</dd> 
<dt><b>-j</b></dt> 
<dd>create JPEG-file</dd> 
<dt><b>-p</b></dt> 
<dd>create PDF-file (requires the gnuplot &quot;pdfcairo&quot; driver)</dd> 
<dt><b>-X</b></dt> 
<dd>don't set the terminal to 'x11' (use gnuplot's default instead)</dd> 
<dt><b>-r0</b></dt> 
<dd>reload data files continuously (default 8640:10)</dd> 
<dt><b>-r</b> &lt;N:dt&gt;</dt> 
<dd>reload data files continuously by the specified config values</dd> 
<dt><b>-c</b> &lt;cmd&gt;</dt> 
<dd>execute gnuplot command(s) (using the default plot style)</dd> 
<dt><b>-m</b></dt> 
<dd>monochrome plot (valid for PostScript or PDF)</dd> 
<dt><b>-l</b></dt> 
<dd>set plot size to 800x600 (valid for PNG and JPEG)</dd> 
<dt><b>-o</b></dt> 
<dd>base name of the output file</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode (all messages except errors to be suppressed)</dd> 
<dt><b>-F</b> &lt;str&gt;</dt> 
<dd>input-data field separator (default is a single space character)</dd> 
<dt><b>-i</b></dt> 
<dd>ignore local command file './.muplotset'</dd> 
<dt><b>-I</b> &lt;file&gt;</dt> 
<dd>specify an alternative command file instead of './.muplotset'</dd> 
<dt><b>-U</b></dt> 
<dd>do not sort the file list</dd> 
<dt><b>-T</b> &lt;dir&gt;</dt> 
<dd>use this directory for temporary/working output files</dd>
</dl> <h3>Styles/Settings:</h3>
<dl> 
<dt>lp</dt> 
<dd>lines and points</dd> 
<dt>l</dt> 
<dd>lines</dd> 
<dt>p</dt> 
<dd>points</dd> 
<dt>pp</dt> 
<dd>circle points</dd> 
<dt>nn</dt> 
<dd>various points (types)</dd> 
<dt>d</dt> 
<dd>dots</dd> 
<dt>b</dt> 
<dd>boxes</dd> 
<dt>g</dt> 
<dd>grid</dd> 
<dt>nk</dt> 
<dd>do not plot keys (skip file names lables)</dd> 
<dt>e</dt> 
<dd>errorbars - default used columns are 1:2:3 (x:y:yerror)</dd> 
<dt>a</dt> 
<dd>fields with arrows; The data file has a special format in this case. Use 'prefield' to prepare such data files.</dd> 
<dt>dt=&lt;fmt&gt;</dt> 
<dd>date/time series with the specified format; For example: dt=&quot;%H:%M.%S@%H:%M&quot; where the first part, in front of &quot;@&quot;, defines the data format, and the second part defines the format that will be used for tic labels. Here, hours and minutes are separated by `:', respectively minutes and seconds by `.' Another example is date and time stamp: dt=&quot;%Y-%m-%d %H:%M:%S&quot;</dd> 
<dt>3d</dt> 
<dd>plot 3-d data using 1:2:3</dd> 
<dt>u=&lt;fmt&gt;</dt> 
<dd>user specified plot style format (as defined in Gnuplot); For example: u=&quot;points pointtype 2 pointsize 3&quot;; To see the present terminal and palette capabilities of gnuplot use the command 'muplot -c test'.</dd> 
<dt>s=&lt;opt&gt;</dt> 
<dd>user specified setting (as defined in Gnuplot); For example: s=&quot;logscale x&quot;</dd>
</dl> <h3>Axes:</h3>
<dl> 
<dt>x:y,x:y-z</dt> 
<dd>columns in the file defining the x/y-axes of the curve(s); Default are 1:2 or 1:2:3 for data with errors. In case that only one column is provided the default axes are 0:1 - the x-axis will be a simple index then.</dd>
</dl>
<p>File(s) could be a single file name whereas '-' means &lt;stdin&gt;, many files enclosed in '' or &quot;&quot; like &quot;file1 file2 file3&quot;, or any valid shell pattern as for example &quot;*.dat&quot;. The files '$HOME/.muplotset' and './.muplotset', if existing, will be included at the beginning of the gnuplot script. The command block between &quot;#BEGIN&quot; and &quot;#END&quot; in those files will be pasted to the end of the script. If you want that the global '$HOME/.muplotset' is ignored, create in your local directory a file named '.muplotset.noglobal'. In case you want to view the output, define the env variable MUPLOT_VIEWER and export it, for example:</p>
<dl> 
 
<dd>MUPLOT_VIEWER=&quot;xpdf -z page&quot;; export MUPLOT_VIEWER</dd>
</dl>
<p>Then the program will prompt you to view the plot, and after confirmation the viewer will present the graphics. If the postscript file format is chosen ('-s' option), and MUPLOT_VIEWER is not defined, the viewer is preset to 'gv', and per default you are prompted to view the output. To disable this behavior use the command &quot;unset MUPLOT_VIEWER&quot;.</p> <h2>EXAMPLES</h2>
<p>1) On X-terminal view a multi-curve plot of all data-files with extension 'dat'</p>
<dl> 
 
<dd>muplot &quot;*.dat&quot;</dd>
</dl>
<p>2) Print a sinus curve in black-and-white color on a PostScript-printer</p>
<dl> 
 
<dd>muplot -m -S -c &quot;set title 'Function f(x)=sin(x)'; plot sin(x);&quot; | lpr</dd>
</dl>
<p>3) Plot data from file &quot;example.dat&quot; using columns 1:2, 3:4, and 3:5 as x/y-axes in the multi-curve plot; a PostScript-file with the name &quot;example.ps&quot; is automatically created.</p>
<dl> 
 
<dd>muplot -s example.dat 1:2,3:4-5</dd>
</dl>
<p>4) Create graphics in PDF-format reading data from file &quot;example.1.dat&quot; (columns 1:2), and from file &quot;example.2.dat&quot; (columns 3:4)</p>
<dl> 
 
<dd>muplot -p lp example.1.dat 1:2 example.2.dat 3:4</dd>
</dl>
<p>5) View file where the first column is data, and the third and forth columns are date of the form 'yyyy-mm-dd' and time in the form 'hh:mm:ss'</p>
<dl> 
 
<dd>cat example_counts_per_second.dat | muplot dt=&quot;%Y-%m-%d %H:%M:%S&quot; - 3:1</dd>
</dl>
<p>6) Plot 3-dimensional data from file &quot;example_3d.dat&quot; using the 1,3, and 5-th data columns with dots-plot-style, enabling grid, setting the xrange to [0:10], disabling keys and defining a plot-title</p>
<dl> 
 
<dd>muplot nk g d 3d s=&quot;xrange [0:10]&quot; s=&quot;title 'This is a 3-d plot'&quot; example_3d.dat 1:3:5</dd>
</dl>
<p>7) Replot data 1000 times every 5 seconds and write temporary created files in the '/tmp' directory; This scenario is useful in case of growing or otherwise changing over time data-file</p>
<dl> 
 
<dd>muplot -T /tmp -r 1000:5 example.dat</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;gnu@mirendom.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996-2009, 2011-2014 Dimitar Ivanov</p>
<p>License: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

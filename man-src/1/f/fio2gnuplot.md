---

title: "fio2gnuplot(1)"
name: "fio2gnuplot"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fio2gnuplot/"
description: "fio2gnuplot – Render fio's output files with gnuplot"
---

<p><b>fio2gnuplot </b>- Render fio's output files with gnuplot</p> <h2>SYNOPSIS</h2>
<pre><code>fio2gnuplot [-ghbiodvk] [-t title] [-o outputfile]
               [-d output_dir] [-p pattern]
               [-G type] [-m min_time] [-M max_time]</code></pre><h2>DESCRIPTION</h2>
<p><b>fio2gnuplot</b> analyze a set of fio's log files to turn them into a set of graphical traces using gnuplot tool. Several flavor of plotting are produced</p>
<dl> 
<dt><b>Individual 2D Graph</b></dt> 
<dd>Each file is plotted in a separate image file with several option</dd>
</dl> <ul> <li>raw : Plot the exact reported performance. This plotting could be difficult to read</li> <li>smooth :a smoother version of the raw print Using csplines option of gnuplot, the rendering is filtered to get an easier to read graph.</li> <li>trend : an even smoother version of the raw print to get trends Bezier's curves makes much more filtered plots The resulting graph helps at understanding trends.</li>
</ul> <dl> 
<dt><b>Grouped 2D graph</b></dt> 
<dd>All files are plotted in a single image to ease the comparison. The same rendering options as per the individual 2D graph are used :</dd>
</dl> <ul> <li>raw</li> <li>smooth</li> <li>trend</li>
</ul> <dl> 
<dt><b>Grouped 3D graph</b></dt> 
<dd>All files are plotted into a single 3D graph. The 3D plotting generates a 'surface' to estimate how close were the performance. A flat surface means a good coherency between traces. A rugged surface means a lack of coherency between traces</dd> 
<dt><b>Mathemical Plotting</b></dt> 

</dl> <dl> 
<dt><b>Average graph</b></dt> 
<dd>A bar graph to show the average performance of each file. A green line is added to show the global average performance. This green line helps at understanding how far from the average is every individual file.</dd> 
<dt><b>Min graph</b></dt> 
<dd>A green line is added to show the global average of minimal performance. This green line helps at understanding how far from the average is every individual file.</dd> 
<dt><b>Max graph</b></dt> 
<dd>A bar graph to show the maximum performance of each file. A green line is added to show the global average of maximal performance. This green line helps at understanding how far from the average is every individual file.</dd> 
<dt><b>Standard Deviation</b></dt> 
<dd>A bar graph to show the standard deviation of each file. A green line is added to show the global average of standard deviation. This green line helps at understanding how far from the average is every individual file.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b> or <b>--help</b></b></dt> 
<dd>The option <b>-h</b> displays help</dd> 
<dt><b><b>-p</b> '<i>pattern</i>' or --<i>pattern</i> '<i>pattern</i>'</b></dt> 
<dd>A <i>pattern</i> in regexp to select fio input files. Don't forget the simple quotes to avoid shell's interactions</dd> 
<dt><b><b>-b</b> or <b>--bandwidth</b></b></dt> 
<dd>A predefined <i>pattern</i> for selecting *_bw.log files</dd> 
<dt><b><b>-i</b> or <b>--iops</b></b></dt> 
<dd>A predefined <i>pattern</i> for selecting *_iops.log files</dd> 
<dt><b><b>-g</b> or <b>--gnuplot</b></b></dt> 
<dd>Render gnuplot traces before exiting</dd> 
<dt><b><b>-o</b> file or --<i>outputfile</i> file</b></dt> 
<dd>The basename for gnuplot traces (set with the <i>pattern</i> if defined)</dd> 
<dt><b><b>-d</b> dir or <b>--outputdir</b> dir</b></dt> 
<dd>The directory where gnuplot shall render files.</dd> 
<dt><b><b>-t</b> <i>title</i> or --<i>title</i> <i>title</i></b></dt> 
<dd>The <i>title</i> of the gnuplot traces. Title is set with the block size detected in fio trace</dd> 
<dt><b><b>-G</b> <i>type</i> or <b>--Global</b> <i>type</i></b></dt> 
<dd>Search for '<i>type</i>' in .global files match by a <i>pattern</i>. Available types are : min, max, avg, stddev. The .global extension is added automatically to the <i>pattern</i></dd> 
<dt><b><b>-m</b> time or --<i>min_time</i> time</b></dt> 
<dd>Only consider data starting from 'time' seconds. Default is 0</dd> 
<dt><b><b>-M</b> time or --<i>max_time</i> time</b></dt> 
<dd>Only consider data ending before 'time' seconds. Default is <b>-1</b> aka nolimit</dd> 
<dt><b><b>-v</b> or <b>--verbose</b></b></dt> 
<dd>Increasing verbosity</dd> 
<dt><b><b>-k</b> or <b>--keep</b></b></dt> 
<dd>Keep all temporary files from gnuplot's output dir</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt><b>To plot all the traces named like 'host*_read_4k_iops.log'</b></dt> 
<dd>$ <b>fio2gnuplot</b> <b>-p</b> 'host*_read_4k_iops.log' <b>-g</b></dd> 
<dt><b>To plot all IO oriented log files from the current directory</b></dt> 
<dd>$ <b>fio2gnuplot</b> <b>-g</b> <b>-i</b></dd> 
<dt><b>To plot all Bandwidth oriented log files from the current directory</b></dt> 
<dd>$ <b>fio2gnuplot</b> <b>-g</b> <b>-b</b></dd> 
<dt><b>To plot all Bandwidth oriented log files in a directory name 'outdir'</b></dt> 
<dd>$ <b>fio2gnuplot</b> <b>-g</b> <b>-b</b> <b>-d</b> outdir</dd>
</dl> <h2>AUTHOR</h2>
<p>Erwan Velu &lt;erwan@enovance.com&gt;</p>

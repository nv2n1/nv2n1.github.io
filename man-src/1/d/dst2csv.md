---
title: "dst2csv(1)"
name: "dst2csv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dst2csv/"
description: "dst2csv – Convert DST record files to CSV"
---

<p>dst2csv – Convert DST record files to CSV</p> <h2>SYNOPSIS</h2>
<pre><code>dst2csv
dst2csv -i dst_directory
dst2csv -d -i dst_directory</code></pre><h2>DESCRIPTION</h2>
<p>This is a small utility to convert the binary record file produced when performing distance calculations to a CSV file for further processing. <br/> Distance calculations are triggered by performing by using the filenames voacapd.dat and voacapd.out for voacap input/output files. e.g. <br/> voacapl ~/itshfbc voacapd.dat voacapd.out</p> <h2>OPTIONS</h2>
<dl> 
<dt>dst_directory</dt> 
<dd>The location of the .dst file and corresponding .idx file. The output csv file is saved in this directory. If this parameter is not specified, the current working directory will be used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>dst2csv <br/> Creates a CSV files (voacapd.csv) using the values found in the voacap.dst and voacapd.idx files located in the current working directory. <br/> dst2csv -i my_directory <br/> Creates a CSV file (my_directory/voacapd.csv) using the values found in the voacap.dst and voacapd.idx files located in the directory 'my_directory'. <br/> dst2csv -d -i my_directory <br/> Creates a CSV file (my_directory/voacapd.csv) using the values found in the voacap.dst and voacapd.idx files and a 'dump' file (my_directory/voacapd.dmp)</p>
 <h2>FILES</h2>
<p><i>voacapd.dst voacapd.idx</i></p>
<p>dst2csv requires access to the dst and corresponding index (.idx) files to run.</p> <h2>ENVIRONMENT</h2>
<p>dst2csv does not make use of any environment variables.</p> <h2>AUTHOR</h2>
<p>James Watson &lt;jimwatson at mac dot com&gt;.</p> <h2>SEE ALSO</h2>
<p>www.voacap.com</p>

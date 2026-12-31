---

title: "sge_share_mon(1)"
name: "sge_share_mon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sge_share_mon/"
description: "sge_share_mon – print Grid Engine live share tree"
---

<p>sge_share_mon – print Grid Engine live share tree</p> <h2>SYNOPSIS</h2>
<pre><code>sge_share_mon [-c count] [-d delimiter] [-f field,field...] [-h] [-i interval] [-l delimiter] [-m output_mode] [-n] [-o output_file] [-r delimiter] [-s string_format] [-t] [-u] [-x]</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_share_mon</i> prints the live state of the Grid Engine share tree (as opposed to <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1)'s static graphical view). It does so for a given number (default infinite) of intervals; use <b>-c 1</b> for a snapshot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>count</i></dt> 
<dd>Print <i>count</i> collections (default infinite).</dd> 
<dt><b>-d </b><i>delimiter</i></dt> 
<dd>Delimit output columns with string <i>delimiter</i> (default a tab).</dd> 
<dt><b>-f </b><i>field,...</i></dt> 
<dd>Print the given <i>field</i>s. The available fields in the default order are <b>curr_time</b>, <b>usage_time</b>, <b>node_name</b>, <b>user_name</b>, <b>project_name</b>, <b>shares</b>, <b>job_count</b>, <b>level%</b>, <b>total%</b>, <b>long_target_share</b>, <b>short_target_share</b>, <b>actual_share</b>, <b>usage</b>, <b>cpu</b>, <b>mem</b>, <b>io</b>, <b>ltcpu</b>, <b>ltmem</b>, <b>ltio</b>.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a header listing field names.</dd> 
<dt><b>-i </b><i>interval</i></dt> 
<dd>Collect over <i>interval</i> seconds (default 15)</dd> 
<dt><b>-l </b><i>delimiter</i></dt> 
<dd>Delimit nodes output with string <i>delimiter</i> (default a carriage return).</dd> 
<dt><b>-m </b><i>output_mode</i></dt> 
<dd>Open <i>output_file</i> in <i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3) mode <i>output_mode</i> (default <b>w</b>). The meaningful alternative is <b>a</b> to append to the file.</dd> 
<dt><b>-n</b></dt> 
<dd>Print in the form <i>name</i>=<i>value</i></dd> 
<dt><b>-o </b><i>output_file</i></dt> 
<dd>Print to file <i>output_file</i> (default standard output).</dd> 
<dt><b>-r </b><i>delimiter</i></dt> 
<dd>Delimit collection records with string <i>delimiter</i> (default a carriage return).</dd> 
<dt><b>-s </b><i>string_format</i></dt> 
<dd><i><a href="/docs/linux/man/3-printf/">printf</a></i>(3)-style format for strings (default <b>%s</b>)</dd> 
<dt><b>-t</b></dt> 
<dd>Show times formatted per <i><a href="/docs/linux/man/3-ctime/">ctime</a></i>(3). (Default is seconds since the epoch.)</dd> 
<dt><b>-u</b></dt> 
<dd>Print decayed usage (since timestamp) in nodes.</dd> 
<dt><b>-x</b></dt> 
<dd>Don't print non-leaf nodes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-fopen/">fopen</a></i>(3), <i><a href="/docs/linux/man/3-printf/">printf</a></i>(3), <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1), <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5).</p>

---
title: "otfprofile-mpi(1)"
name: "otfprofile-mpi"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfprofile-mpi/"
description: "otfprofile – Generate a profile of an OTF trace"
---

<p>otfprofile – Generate a profile of an OTF trace</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otfprofile - Generate a profile of an OTF trace in LaTeX format.</dd> 
 
<dd>Syntax: otfprofile <b>-i</b> &lt;input file name&gt; [options]</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-v</b></dt> 
<dd>increase output verbosity (can be used more than once)</dd> 
<dt><b>-i</b> &lt;file&gt;</dt> 
<dd>specify the input trace name</dd> 
<dt><b>-p</b></dt> 
<dd>show progress</dd> 
<dt><b>-f</b> &lt;n&gt;</dt> 
<dd>max. number of filehandles available per rank (default: 50)</dd> 
<dt><b>-b</b> &lt;size&gt;</dt> 
<dd>set buffersize of the reader (default: 1048576)</dd> 
<dt><b>-o</b> &lt;prefix&gt;</dt> 
<dd>specify the prefix of output file(s) (default: result)</dd> 
<dt><b>-g</b> &lt;n&gt;</dt> 
<dd>max. number of process groups in LaTeX output (range: 1-16, default: 16)</dd>
</dl>
<p><b>-c</b>, <b>--cluster</b> do additional clustering of processes/threads</p>
<dl> 
<dt><b>--cluster-alg</b> &lt;alg&gt;</dt> 
<dd>set comparison algorithm for clustering to &quot;KMEANS&quot; or &quot;CLINKAGE&quot; (default: KMEANS)</dd> 
<dt><b>-s</b> &lt;prefix&gt;</dt> 
<dd>call otfshrink to apply the cluster mapping to input trace and produce a new trace named &lt;prefix&gt; with symbolic links to the original (implies <b>-c</b>)</dd> 
<dt><b>-H</b></dt> 
<dd>use hard groups for CLINKAGE clustering (implies <b>--cluster-alg</b> CLINKAGE)</dd> 
<dt><b>-q</b> &lt;0-1&gt;</dt> 
<dd>quality threshold for CLINKAGE clustering (implies <b>--cluster-alg</b> CLINKAGE, default: 0.1)</dd> 
<dt><b>-d</b>, <b>--disp</b> &lt;options&gt;</dt> 
<dd>do additional analysis of irregularities using various output options to be specified in a comma-separated list possible values are:</dd> 
<dt>filter</dt> 
<dd>create VampirTrace filter rules from analysis information,</dd> 
<dt>info</dt> 
<dd>add information of irregularities to PDF output,</dd> 
<dt>marker</dt> 
<dd>add marker information to trace file</dd>
<dd>(implies <b>--tex</b>, default: info)</dd></dl>
<dl> 
<dt><b>--disp-mode</b> &lt;mode&gt;</dt> 
<dd>set profiling level within the analysis to &quot;per-function&quot; or &quot;per-call-path&quot; (default: per-function)</dd> 
<dt><b>--disp-reduction</b> &lt;percentage&gt;</dt> 
<dd>set percentage of call-paths to be filtered. (default: 15)</dd> 
<dt><b>--disp-filter</b> &lt;file&gt;</dt> 
<dd>name of the previous filter file that will be added to the new filter file</dd> 
<dt><b>-M</b>, <b>--csv-msg-matrix</b></dt> 
<dd>write communication matrix in CSV file (implies <b>--csv</b>)</dd> 
<dt><b>-S</b>, <b>--csv-msg-size</b></dt> 
<dd>write message length statistics in CSV file (implies <b>--csv</b>)</dd> 
<dt><b>--stat</b></dt> 
<dd>read only summarized information, no events</dd> 
<dt><b>--[no]csv</b></dt> 
<dd>enable/disable producing CSV output (default: disabled)</dd> 
<dt><b>--[no]tex</b></dt> 
<dd>enable/disable producing LaTeX output (default: enabled)</dd>
<dd>PDF creation requires the PGFPLOTS package version &gt;1.4 http://sourceforge.net/projects/pgfplots/</dd></dl>

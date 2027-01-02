---
title: "filedumperx(1)"
name: "filedumperx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filedumperx/"
description: "filedumperx – dump contents of planetsplitter intermediate data"
---

<p>filedumperx – dump contents of planetsplitter intermediate data</p> <h2>SYNOPSIS</h2>
<pre><code>filedumperx
[--help] [--dir=dirname] [--prefix=name] [--dump [--nodes] [--ways] [--route-relations] [--turn-relations] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>filedumperx</b> is a modified version of <b>filedumper</b>(1), that will dump out the contents of the intermediate data that is saved by <b>planetsplitter</b>(1), after processing using the <b>--keep</b> or <b>--changes</b> option. This is intended for test purposes only and gives no useful information about the <b>routino</b> routing database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints usage information</dd> 
<dt><b>--dir</b>=<i>dirname</i></dt> 
<dd>Sets the directory name in which to read the local database. Defaults to the current directory.</dd> 
<dt><b>--prefix</b>=<i>name</i></dt> 
<dd>Sets the filename prefix for the files in the local database.</dd> 
<dt><b>--dump</b></dt> 
<dd>Dumps the complete set of data in the intermediate files that are written by <b>planetsplitter</b>(1), using the <b>--keep</b> or <b>--changes</b> options.</dd>
</dl> <dl> 
<dt><b>--nodes</b></dt> 
<dd>Dumps the node data.</dd> 
<dt><b>--ways</b></dt> 
<dd>Dumps the way data.</dd> 
<dt><b>--route-relations</b></dt> 
<dd>Dumps the route relation data.</dd> 
<dt><b>--turn-relations</b></dt> 
<dd>Dumps the turn relation data.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>filedumper</b>(1), <b>planetsplitter</b>(1)</p>

---
title: "otfprint(1)"
name: "otfprint"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfprint/"
description: "otfprint – Convert an OTF trace into a human readable, long version"
---

<p>otfprint – Convert an OTF trace into a human readable, long version</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otfprint - Convert an OTF trace or parts of it into a human readable, long</dd> 
 
<dd>version.</dd> 
 
<dd>Syntax: otfprint [options] &lt;input file name&gt;</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-f</b> &lt;n&gt;</dt> 
<dd>set max number of filehandles available (default: 50)</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>output file if the ouput file is unspecified the stdout will be used</dd>
</dl>
<p><b>--num</b> &lt;a&gt; &lt;b&gt; output only records no. [a,b]</p>
<dl> 
<dt><b>--time</b> &lt;a&gt; &lt;b&gt;</dt> 
<dd>output only records with time stamp in [a,b]</dd> 
<dt><b>--nodef</b></dt> 
<dd>omit definition records</dd> 
<dt><b>--noevent</b></dt> 
<dd>omit event records</dd> 
<dt><b>--nostat</b></dt> 
<dd>omit statistic records</dd> 
<dt><b>--nosnap</b></dt> 
<dd>omit snapshot records</dd> 
<dt><b>--nomarker</b></dt> 
<dd>omit marker records</dd> 
<dt><b>--nokeyvalue</b></dt> 
<dd>omit key-value pairs</dd> 
<dt><b>--fullkeyvalue</b></dt> 
<dd>show key-value pairs including the contents of byte-arrays</dd> 
<dt><b>--procs</b> &lt;a&gt;</dt> 
<dd>show only processes &lt;a&gt; &lt;a&gt; is a space-seperated list of process-tokens</dd> 
<dt><b>--records</b> &lt;a&gt; show only records &lt;a&gt;</dt> 
<dd>&lt;a&gt; is a space-seperated list of record-type-numbers record-type-numbers can be found in OTF_Definitions.h (OTF_*_RECORD)</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>do not display anything except the time otfprint needed to read the tracefile</dd>
</dl>

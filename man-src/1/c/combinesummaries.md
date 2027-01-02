---
title: "combinesummaries(1)"
name: "combinesummaries"
section: "1"
letter: "c"
url: "/docs/linux/man/1-combinesummaries/"
description: "combinesummaries – Scalar Summary Combination Tool"
---

<p><code>combinesummaries</code> – Scalar Summary Combination Tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>combinesummaries</code></td> <td>[Output File] [Var Names] <code>-quiet</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>combinesummaries</code> is a combination tool for GNU R data files: it creates a single data table from multiple input files. CombineSummaries supports on-the-fly BZip2 compression. After startup, the program accepts the following commands from standard input (*not* as command-line arguments!):</p>
<dl> 
<dt><code>--values=Values</code></dt> 
<dd>Sets the values of the output variables for the next input file to the provided space-separated values. One value for each variable has to be provided.</dd> 
<dt><code>--input=Filename</code></dt> 
<dd>Process the given input file.</dd> 
<dt><code>--simulationdirectory=Directory</code></dt> 
<dd>Sets the directory where to find the input files.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt>Output File</dt> 
<dd>The name of the output file to be created.</dd> 
<dt>Var Names</dt> 
<dd>A space-separated list of output variable names to be added to the output data tables.</dd> 
<dt><code>-quiet</code></dt> 
<dd>Do not print verbose status information.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Consider two data tables v1.data.bz2 (created with ParameterY=Alpha) and v2.data.bz2 (created with ParameterY=Beta). The output data table should be written to output.data.bz2. <br/> ( echo &quot;--values=\&quot;Alpha\&quot;&quot; &amp;&amp; \ <br/> echo &quot;--input=v1.data.bz2&quot; &amp;&amp; \ <br/> echo &quot;--values=\&quot;Beta\&quot;&quot; &amp;&amp; \ <br/> echo &quot;--input=v2.data.bz2&quot; ) | combinesummaries output.data.bz2 &quot;ParameterY&quot;</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>

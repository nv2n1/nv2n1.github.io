---
title: "createsummary(1)"
name: "createsummary"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createsummary/"
description: "createsummary – Scalar File Summarization Tool"
---

<p><code>createsummary</code> – Scalar File Summarization Tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>createsummary</code></td> <td>[Var Names] <code>-batch</code> <code>-interactive</code> <code>-compress=Level</code> <code>-ignore-scalar-file-errors</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>createsummary</code> is a summarization tool for scalar files: it creates one GNU R data table file for each scalar. CreateSummary supports on-the-fly BZip2 compression. After startup, the program accepts the following commands from standard input (*not* as command-line arguments!):</p>
<dl> 
<dt><code>--varnames=Variables</code></dt> 
<dd>A space-separated list of output variable names to be added to the output data tables.</dd> 
<dt><code>--values=Values</code></dt> 
<dd>Sets the values of the output variables for the next scalar file to the provided space-separated values. One value for each variable has to be provided.</dd> 
<dt><code>--logfile=Name</code></dt> 
<dd>Sets the log file for the next scalar file. On an error related to this scalar file, the log file's name is displayed. This option can be used to identify bad simulation/measurement runs by pointing to the log file being created for the simulation/measurement.</dd> 
<dt><code>--statusfile=Name</code></dt> 
<dd>Sets the status file for the next scalar file. On an error related to this scalar file, the status file is deleted. This option can be used to repeat bad simulation/measurement runs by re-running the simulation/measurement on missing status files.</dd> 
<dt><code>--input=Filename</code></dt> 
<dd>Process the given scalar file.</dd> 
<dt><code>--skip=Prefix</code></dt> 
<dd>All scalars beginning with the given prefix are not written to output tables. This option can be used to filter out unneeded results.</dd> 
<dt><code>--simulationdirectory=Directory</code></dt> 
<dd>Sets the directory where to find the scalar files.</dd> 
<dt><code>--resultsdirectory=Directory</code></dt> 
<dd>Sets the directory where to write the summary tables to.</dd> 
<dt><code>--ignore-scalar-file-errors</code></dt> 
<dd>Ignore skalar file erros (that is, missing input files) instead of aborting.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt>Var Names</dt> 
<dd>A space-separated list of output variable names to be added to the output data tables.</dd> 
<dt><code>-batch</code></dt> 
<dd>Run in batch mode. The program is aborted on errors.</dd> 
<dt><code>-interactive</code></dt> 
<dd>Run in interactive mode. On errors, the program is continued.</dd> 
<dt><code>-compress=0-9</code></dt> 
<dd>Sets the BZip2 compression level; 1=none, 9=highest (default).</dd> 
<dt><code>-ignore-scalar-file-errors</code></dt> 
<dd>Ignore skalar file erros (that is, missing input files) instead of aborting.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Consider two simulation results test1.sca.bz2 (created with ParameterX=One) and test2.sca.bz2 (created with ParameterX=Two). The scalar files are located in the current directory, the output tables should be written to /tmp with compression level 5: <br/> ( echo &quot;--simulationsdirectory=.&quot; &amp;&amp; \ <br/> echo &quot;--resultsdirectory=/tmp&quot; &amp;&amp; \ <br/> echo &quot;--values=One&quot; &amp;&amp; \ <br/> echo &quot;--input=test1.sca.bz2&quot; &amp;&amp; \ <br/> echo &quot;--values=Two&quot; &amp;&amp; \ <br/> echo &quot;--input=test2.sca.bz2&quot; ) | createsummary &quot;ParameterX&quot; -compress=5</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>

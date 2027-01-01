---
title: "condor_dag_checker(1)"
name: "condor_dag_checker"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_dag_checker/"
description: "condor_dag_checker – HTCondor Manual"
---

<p>condor_dag_checker – HTCondor Manual</p>
<p>Process provided DAG file(s) for syntactical and logical issues.</p>

 <h2>SYNOPSIS</h2>
<p>condor_dag_checker [-help]</p><p>condor_dag_checker [OPTIONS] DAG_File [DAG_File ...]</p><p>condor_dag_checker [-AllowIllegalChars] [-UseDagDir] [-[No]JoinNodes] [-json | -Statistics] [-CheckExternalFiles] [-CheckJDL] [-CheckScripts] [-CheckSubDags] [-Strict]</p><h2>DESCRIPTION</h2>
<p>Process provided DAG file(s) for any issues that would prevent the creation and execution of a DAG. Issues include, but are not limited to, incorrect DAG command syntax, referencing undefined nodes, and cyclic dependencies.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-AllowIllegalChars</b></dt> 
<dd>Allow use of illegal characters in node names.</dd> 
<dt><b>-CheckExternalFiles</b></dt> 
<dd>Process external submit and Sub-DAG files if they exist.</dd> 
<dt><b>-CheckJDL</b></dt> 
<dd>Best effort process node submit descriptions similar to condor_submit <i>-dry-run</i></dd> 
<dt><b>-CheckScripts</b></dt> 
<dd>Check that node scripts exist.</dd> 
<dt><b>-CheckSubDags</b></dt> 
<dd>Best effort process Sub-DAG files.</dd> 
<dt><b>-[No]JoinNodes</b></dt> 
<dd>Enable/Disable use of join nodes in produced DAG. Enabled by default.</dd> 
<dt><b>-json</b></dt> 
<dd>Print results into JSON format.</dd> 
<dt><b>-Statistics</b></dt> 
<dd>Print statistics about the parsed DAG.</dd> 
<dt><b>-Strict</b></dt> 
<dd>Require external files checked to exists during processing or be considered an error.</dd> 
<dt><b>-UseDagDir</b></dt> 
<dd>Switch into the DAG file's directory prior to parsing.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>This tool by default does not check any external files that are used by the DAG (i.e. scripts, submit files, Sub-DAGs) because these can be dynamically generated during DAGMan's lifetime. Using <b>-CheckExternalFiles</b> will enable this tool to also process Sub-DAGs and submit files (akin to condor_submit <i>-dry-run</i>). This is best effort and only process the external files if they exist. Use <b>-Strict</b> to report an error if these external files do not exist.</p>
<p>This tool will process files specified by the INCLUDE &lt;href=&quot;../automated-workflows/dagman-reference.html#INCLUDE&quot;&gt; and SPLICE &lt;href=&quot;../automated-workflows/dagman-reference.html#SPLICE&quot;&gt; commands.</p> <h2>EXIT STATUS</h2>
<p>0 - Success (No issues detected in DAG files(s))</p>
<p>1 - Failure (Issue detected with DAG file(s))</p>
<p>2 - Tool execution failure</p> <h2>EXAMPLES</h2>
<p>Example checking DAG file <b>diamond.dag</b> for issues:</p> 
<pre>$ condor_dag_checker diamond.dag
</pre>
<p>Example getting statistics about DAG file <b>diamond.dag</b>:</p> 
<pre>$ condor_dag_checker -statistics diamond.dag
</pre>
<p>Example getting JSON formatted information about DAG file <b>diamond.dag</b>:</p> 
<pre>$ condor_dag_checker -json diamond.dag
</pre>
<p>Example checking multiple DAG files for issues:</p> 
<pre>$ condor_dag_checker first.dag second.dag third.dag
</pre>
<p>Example use DAG file directories during processing:</p> 
<pre>$ condor_dag_checker -usedagdir subdir1/simple.dag subdir2/simple.dag
</pre>
<p>Example comparing DAG file with and without join nodes:</p> 
<pre>$ condor_dag_checker -stat -JoinNodes sample.dag
$ condor_dag_checker -stat -NoJoinNodes sample.dag
</pre>
<p>Example processing Sub-DAGs best effort:</p> 
<pre>$ condor_dag_checker -CheckSubDags russian-nested.dag
</pre>
<p>Example processing node submit descriptions best effort:</p> 
<pre>$ condor_dag_checker -CheckJDL sample.dag
</pre>
<p>Example verifying all node scripts exist:</p> 
<pre>$ condor_dag_checker -CheckScripts sample.dag
</pre>
<p>Example checking all external files for existence and validity:</p> 
<pre>$ condor_dag_checker -CheckExternalFiles -strict sample.dag
</pre>
<h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>None</dd>
</dl><h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p>
<p>Introduced in v24.10.1 of HTCondor</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>

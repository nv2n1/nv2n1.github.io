---
title: "condor_transform_ads(1)"
name: "condor_transform_ads"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_transform_ads/"
description: "condor_transform_ads – HTCondor Manual"
---

<p>condor_transform_ads – HTCondor Manual</p>
<p>Transform ClassAds according to specified rules, and output the transformed ClassAds.</p>
 <h2>SYNOPSIS</h2>
<p>condor_transform_ads [-help [rules] ]</p><p>condor_transform_ads [-rules rules-file] [-jobtransforms name-list] [-jobroute route-name] [-in[:&lt;form&gt;] ** *infile*] [-out[:&lt;form&gt;[, nosort]] ** outfile] [&lt;key&gt;=&lt;value&gt; ] [-long ] [-json ] [-xml ] [-verbose ] [-terse ] [-debug ] [-unit-test ] [-testing ] [-convertoldroutes ] [infile1 ...infileN ]</p><p>Note that one or more transforms must be specified in the form of a rules file or a JOB_TRANSFORM_ or JOB_ROUTER_ROUTE_ name and at least one input file must be specified. Transforms will be applied in the order they are given on the command line. If a rules file has a TRANSFORM statement with arguments it must be the last rules file. If no output file is specified, output will be written to stdout.</p><h2>DESCRIPTION</h2>
<p><i>condor_transform_ads</i> reads ClassAds from a set of input files, transforms them according to rules defined in a rules files or read from configuration, and outputs the resulting transformed ClassAds.</p>
<p>See the classads/transforms:Classad Transforms section for a description of the transform language.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help [rules | convert]</b></dt> 
<dd>Display usage information and exit. <b>-help rules</b> displays information about the available transformation rules. <b>-help convert</b> displays information about the <b>-convertoldroutes</b> option.</dd> 
<dt><b>-rules</b> <i>rules-file</i></dt> 
<dd>Specifies the file containing definitions of the transformation rules, or configuration that declares a <b>JOB_TRANSFORM_&lt;name&gt;</b> or <b>JOB_ROUTER_ROUTE_&lt;name&gt;</b> variable for use in a subsequent <b>-jobtransforms &lt;name&gt;</b> or <b>-jobroute &lt;name&gt;</b> argument.</dd> 
<dt><b>-jobtransforms</b> <i>name-list</i></dt> 
<dd>A comma-separated list of more transform names. The transform rules will be read from a previous rules file or the configured <b>JOB_TRANSFORM_&lt;name&gt;</b> values</dd> 
<dt><b>-jobroute</b> <i>name</i></dt> 
<dd>A job route. The transform rules will be read from a previous rules file or the configured <b>JOB_ROUTER_ROUTE_&lt;name&gt;</b> values</dd> 
<dt><b>-in[:&lt;form&gt;]</b> <i>infile</i></dt> 
<dd>Specifies an input file containing ClassAd(s) to be transformed. <b>&lt;form&gt;</b>, if specified, is one of:</dd>
</dl> <ul> <li><b>long</b>: traditional long form (default)</li> <li><b>xml</b>: XML form</li> <li><b>json</b>: JSON ClassAd form</li> <li><b>new</b>: &quot;new&quot; ClassAd form without newlines</li> <li><b>auto</b>: guess format by reading the input</li>
</ul>
<pre>If <b>-</b> is specified for <i>infile</i>, input is read from <b>stdin</b>.</pre>

<dl> 
<dt><b>-out[:&lt;form&gt;[, nosort]</b> <i>outfile</i></dt> 
<dd>Specifies an output file to receive the transformed ClassAd(s). <b>&lt;form&gt;</b>, if specified, is one of:</dd>
</dl> <ul> <li><b>long</b>: traditional long form (default)</li> <li><b>xml</b>: XML form</li> <li><b>json</b>: JSON ClassAd form</li> <li><b>new</b>: &quot;new&quot; ClassAd form without newlines</li> <li><b>auto</b>: use the same format as the first input</li>
</ul>
<pre>ClassAds are storted by attribute unless <b>nosort</b> is specified.</pre>

<dl> 
<dt><b>[<i>&lt;key&gt;=&lt;value&gt;</i> ]</b></dt> 
<dd>Assign key/value pairs before rules file is parsed; can be used to pass arguments to rules. (More detail needed here.)</dd> 
<dt><b>-long</b></dt> 
<dd>Use long form for both input and output ClassAd(s). (This is the default.)</dd> 
<dt><b>-json</b></dt> 
<dd>Use JSON form for both input and output ClassAd(s).</dd> 
<dt><b>-xml</b></dt> 
<dd>Use XML form for both input and output ClassAd(s).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Verbose mode, echo to stderr the transform names as they are applied and individual transform rules as they are executed.</dd> 
<dt><b>-terse</b></dt> 
<dd>Disable the <b>-verbose</b> option.</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_transform_ads</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>Here's a simple example that transforms the given input ClassAds according to the given rules:</p>
<p>Input file (my_input)</p> 
<pre># File: my_input
ResidentSetSize = 500
DiskUsage = 2500000
NumCkpts = 0
TransferrErr = false
Err = &quot;/dev/null&quot;
</pre>
<p>Rules file (my_rules)</p> 
<pre># File: my_rules
EVALSET MemoryUsage ( ResidentSetSize / 100 )
EVALMACRO WantDisk = ( DiskUsage * 2 )
SET RequestDisk ( $(WantDisk) / 1024 )
RENAME NumCkpts NumCheckPoints
DELETE /(.+)Err/
</pre>
<p>Command execution</p> 
<pre>$ condor_transform_ads -rules my_rules -in my_input
</pre>
<p>Resulting ClassAd output</p> 
<pre>DiskUsage = 2500000
Err = &quot;/dev/null&quot;
MemoryUsage = 5
NumCheckPoints = 0
RequestDisk = ( 5000000 / 1024 )
ResidentSetSize = 500
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>

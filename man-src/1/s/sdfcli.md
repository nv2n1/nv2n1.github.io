---
title: "sdfcli(1)"
name: "sdfcli"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdfcli/"
description: "sdfcli – Command Line Interface Utility"
---

<p>sdfcli – Command Line Interface Utility</p> <h2>PURPOSE</h2>
<p><i>sdfcli</i> extracts command line interface (CLI) information from applications and formats it into <i>SDF</i>.</p> <h2>USAGE</h2>
<pre> usage  : sdfcli [-h[help]] [-o[out_ext]]
         [-l[log_ext]] [-O[out_dir]] [-w wrap]
         utility ...
purpose: format a utility's command line interface into SDF
version: 2.000    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -o           output file extension
 -l           log file extension
 -O           output to input file's (or explicit) directory
 -w           column at which to wrap option specifications
</pre> <h2>DESCRIPTION</h2>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>By default, generated output goes to standard output. To direct output to a file per input file, use the -o option to specify an extension for output files. If the -o option is specified without a parameter, an extension of <i>out</i> is assumed.</p>
<p>Likewise, error messages go to standard error by default. Use the -l option to create a log file per input file. If the -l option is specified without a parameter, an extension of <i>log</i> is assumed.</p>
<p>By default, generated output and log files are created in the current directory. Use the -O option to specify an explicit output directory. If the -O option is specified without a parameter, the input file's directory is used.</p>
<p><i>sdfcli</i> executes each argument with a -h flag and converts the resultant output to nicely formatted <i>SDF</i>. An argument of &quot;-&quot; specifies that the help should be read from standard input.</p>
<p>Formatting is done as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>lines are tagged as <i>Example</i> paragraphs, with the first line formatted to wrap option usage specifications nicely</dd> 
<dt>2.</dt> 
<dd>if a line is found that starts with 'options:', it is replaced with a <i>Body</i> paragraph saying &quot;The options are:&quot;, and the following lines are formatted as a table of codes and descriptions</dd> 
<dt>3.</dt> 
<dd>if a line is found that starts with 'aliases:', it is replaced with a <i>Body</i> paragraph saying &quot;The aliases are:&quot;, and the following lines are formatted as a table of names and descriptions</dd> 
<dt>4.</dt> 
<dd>each option code in the table is formatted as a hypertext jump to a tag called <i>cmd_opt</i> where:</dd>
</dl> <ul> <li><i>cmd</i> is the command name</li> <li><i>opt</i> is the option code</li>
</ul> 
<p>The -w option specifies at what column to wrap option specifications. The default is 50 - this is the best for output imported into the <i>Mincom</i> templates.</p> <h2>LIMITATIONS AND FUTURE DIRECTIONS</h2>
<p>The table formats used are hard coded.</p>

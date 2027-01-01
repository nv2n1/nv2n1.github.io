---
title: "dbconfig-generate-include(1)"
name: "dbconfig-generate-include"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbconfig-generate-include/"
description: "dbconfig-generate-include – generate custom format db include files"
---

<p>dbconfig-generate-include – generate custom format db include files</p>
 <h2>SYNOPSIS</h2>
<pre><code>dbconfig-generate-include [-hv] [-f format] [-o options] [-a] [-d[varname]] [-u[varname]] [-p[varname]] [-s[varname]] [-P[varname]] [-t[varname]] [-C[commentstr]] [-O owner[:group]] [-m mode] [-U] infile [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>dbconfig-generate-include</b> is a program to generate custom format include files containing the information necessary to connect a program to a database resource.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>infile</dt> 
<dd>use the given dbconfig-common config file as input</dd> 
<dt>outfile</dt> 
<dd>use the given file as output (default: stdout)</dd> 
<dt><b>-f</b>|--format</dt> 
<dd>use the given output format (default: sh)</dd> 
<dt><b>-o</b>|--options</dt> 
<dd>pass options specific to an output format in a semicolon separated list. see OUTPUT FORMATS/OPTIONS for more information.</dd> 
<dt><b>-a</b>|--all</dt> 
<dd>include all information in output (default)</dd> 
<dt><b>-d</b>|--dbname</dt> 
<dd>include the dbname in the output</dd> 
<dt><b>-p</b>|--dbpass</dt> 
<dd>include the dbpass in the output</dd> 
<dt><b>-s</b>|--dbserver</dt> 
<dd>include the dbserver in the output</dd> 
<dt><b>-P</b>|--dbport</dt> 
<dd>include the dbport in the output</dd> 
<dt><b>-u</b>|--dbuser</dt> 
<dd>include the dbuser in the output</dd> 
<dt><b>-t</b>|--dbtype</dt> 
<dd>include the dbtype in the output</dd> 
<dt><b>-C</b>|--comment</dt> 
<dd>&quot;comment out&quot; any unset variables, using a string appropriate comment string for the programming language in question. can be overridden with an optional parameter as an arbitrary comment.</dd> 
<dt><b>-O</b>|--owner</dt> 
<dd>set the owner:group of the output file</dd> 
<dt><b>-m</b>|--mode</dt> 
<dd>set the permissions on the output file</dd> 
<dt><b>-U</b>|--ucf</dt> 
<dd>register the outputfile with ucf</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>display this helpful message</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>output the version and exit  </dd>
</dl> <h2>OUTPUT FORMATS/OPTIONS</h2>
<p>format is one of a list of include-file style formats for various programming languages. the current list includes:</p>
<dl> 
<dt>sh</dt> 
<dd>/bin/sh style include file.</dd> 
<dt>perl</dt> 
<dd>perl parseable include file.</dd> 
<dt>php</dt> 
<dd>php parseable include file.</dd> 
<dt>template</dt> 
<dd>a file which contains a series of fields to be replaced with actual values. all substitutable fields consist of the underlying dbc_ variable name capitalized and surrounded with underscores. for example: _DBC_DBUSER_. <b> options: </b> template_infile (path to input file containing template)</dd> 
<dt>cpp</dt> 
<dd>c-style header file, using #define'd constants.  </dd>
</dl>

---
title: "dbconfig-load-include(1)"
name: "dbconfig-load-include"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbconfig-load-include/"
description: "dbconfig-load-include – parse custom format db config files"
---

<p>dbconfig-load-include – parse custom format db config files</p>
 <h2>SYNOPSIS</h2>
<pre><code>dbconfig-load-include [-hv] [-a] [-d[varname]] [-u[varname]] [-p[varname]] [-s[varname]] [-P[varname]] [-t[varname]] -f format infile</code></pre><h2>DESCRIPTION</h2>
<p><b>dbconfig-load-include</b> is a program to parse custom format include files containing the information necessary to connect a program to a database resource. This is primarily intended to be used by the dbconfig-common package to import database settings of packages with pre-existing configurations that have migrated to dbconfig-common. for more information, please see /usr/share/doc/dbconfig-common.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>infile</dt> 
<dd>use the given config file as input</dd> 
<dt><b>-f</b>|--format</dt> 
<dd>use the given output format (default: sh)</dd> 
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
<dt><b>-h</b>|--help</dt> 
<dd>display this helpful message</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>output the version and exit  </dd>
</dl>
<p>format is one of a list of include-file style formats for various programming languages. the current list includes:</p>
<dl> 
<dt>sh</dt> 
<dd>/bin/sh style include file</dd> 
<dt>perl</dt> 
<dd>perl parseable include file</dd> 
<dt>php</dt> 
<dd>php parseable include file</dd> 
<dt>exec</dt> 
<dd>run the file as a script and interpret its output</dd>
</dl>

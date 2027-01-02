---
title: "mysql_import_combined_log2(1)"
name: "mysql_import_combined_log2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysql_import_combined_log2/"
description: "mysql_import_combined_log.pl – Imports an Apache combined log into a MySQL database."
---

<p>mysql_import_combined_log.pl – Imports an Apache combined log into a MySQL database.</p> <h2>SYNOPSIS</h2>
<pre><code>mysql_import_combined_log.pl -d &lt;database name&gt; -t &lt;table name&gt; [-h &lt;host name&gt;] [-u &lt;user name&gt;] [-p &lt;password&gt;] [-f &lt;filename&gt;]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--host|-h &lt;host name&gt;</b></dt> 
<dd> <p>The host to connect to. Default is localhost.</p> </dd> 
<dt><b>--database|-d &lt;database name&gt;</b></dt> 
<dd> <p>The database to use. Required.</p> </dd> 
<dt><b>--username|-u &lt;username&gt;</b></dt> 
<dd> <p>The user to connect as.</p> </dd> 
<dt><b>--password|-p &lt;password&gt;</b></dt> 
<dd> <p>The user's password.</p> </dd> 
<dt><b>--table|-t &lt;table name&gt;</b></dt> 
<dd> <p>The name of the table in which to insert data.</p> </dd> 
<dt><b>--logfile|-f &lt;file name&gt;</b></dt> 
<dd> <p>The file to read from. If not given, data is read from stdin.</p> </dd> 
<dt><b>--help|-?</b></dt> 
<dd> <p>Print out this help message.</p> </dd> 
<dt><b>--version</b></dt> 
<dd> <p>Print out the version of this software.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Aaron Jenson</p>
<p>Updated to work under Perl 5.6.1 by Edward Rudd</p>
 <h2>MAN PAGE CREATED BY</h2>
<p>Michael A. Toth &lt;lirul.lists@gmail.com&gt; - based on content of script</p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man (1)</b> by the same author.</p>

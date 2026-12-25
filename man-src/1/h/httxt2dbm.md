---

title: "httxt2dbm(1)"
name: "httxt2dbm"
section: "1"
letter: "h"
url: "/docs/linux/man/1-httxt2dbm/"
description: "httxt2dbm – Generate dbm files for use with RewriteMap"
---

<p>httxt2dbm – Generate dbm files for use with RewriteMap</p>
 <h2>SYNOPSIS</h2>
<pre><code>httxt2dbm [ -v ] [ -f DBM_TYPE
    ] -i SOURCE_TXT -o OUTPUT_DBM </code></pre><h2>SUMMARY</h2>
<p><b>httxt2dbm</b> is used to generate dbm files from text input, for use in RewriteMap with the <b>dbm</b> map type.</p>

<p>If the output file already exists, it will not be truncated. New keys will be added and existing keys will be updated.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>More verbose output</dd> 
<dt><b>-f </b><i>DBM_TYPE</i></dt> 
<dd>Specify the DBM type to be used for the output. If not specified, will use the APR Default. Available types are: <b>GDBM</b> for GDBM files, <b>SDBM</b> for SDBM files, <b>DB</b> for berkeley DB files, <b>NDBM</b> for NDBM files, <b>default</b> for the default DBM type.</dd> 
<dt><b>-i </b><i>SOURCE_TXT</i></dt> 
<dd>Input file from which the dbm is to be created. The file should be formatted with one record per line, of the form: <b>key value</b>. See the documentation for RewriteMap for further details of this file's format and meaning.</dd> 
<dt><b>-o </b><i>OUTPUT_DBM</i></dt> 
<dd>Name of the output dbm files.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre> 
httxt2dbm -i rewritemap.txt -o rewritemap.dbm
httxt2dbm -f SDBM -i rewritemap.txt -o rewritemap.dbm
 </pre>

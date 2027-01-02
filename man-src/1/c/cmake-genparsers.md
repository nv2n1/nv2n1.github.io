---
title: "cmake-genparsers(1)"
name: "cmake-genparsers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmake-genparsers/"
description: "cmake-genparsers – Parse cmake listfiles, find function and macro declarations, and generate parsers for them."
---

<p>cmake-genparsers – Parse cmake listfiles, find function and macro declarations, and generate parsers for them.</p> <h2>SYNOPSIS</h2>
<pre><code>cmake-genparsers [-h] [-o OUTFILE_PATH] infilepath [infilepath ...]</code></pre><h2>DESCRIPTION</h2>
<p>Parse cmake listfiles, find function and macro declarations, and generate parsers for them.</p>

<dl> 
<dt><b>infilepaths</b></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-l</b> <i>{error,warning,info,debug}</i>, <b>--log-level</b> <i>{error,warning,info,debug}</i></dt> 
 
<dt><b>-o</b> <i>OUTFILE_PATH</i>, <b>--outfile-path</b> <i>OUTFILE_PATH</i></dt> 
<dd>Write results to this file. Default is stdout.  </dd> 
<dt><b>-f</b> <i>{json,yaml,python}</i>, <b>--output-format</b> <i>{json,yaml,python}</i></dt> 

</dl> <h2>AUTHOR</h2>
<pre>Josh Bialkowski</pre>
<pre>josh.bialkowski@gmail.com</pre>
 <h2>DISTRIBUTION</h2>
<p>The latest version of cmake-genparsers may be downloaded from <a href="https://github.com/cheshirekow/cmake_format">https://github.com/cheshirekow/cmake_format</a></p>

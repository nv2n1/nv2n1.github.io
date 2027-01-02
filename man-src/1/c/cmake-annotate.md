---
title: "cmake-annotate(1)"
name: "cmake-annotate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmake-annotate/"
description: "cmake-annotate – Parse cmake listfiles and re-emit them with semantic annotations in HTML."
---

<p>cmake-annotate – Parse cmake listfiles and re-emit them with semantic annotations in HTML.</p> <h2>SYNOPSIS</h2>
<pre><code>cmake-annotate [-h] [--format {page,stub}] [-o OUTFILE_PATH] [-c CONFIG_FILE] infilepath [infilepath ...]</code></pre><h2>DESCRIPTION</h2>
<p>Parse cmake listfiles and re-emit them with semantic annotations in HTML.</p>
<p>Some options regarding parsing are configurable by providing a configuration file. The configuration file format is the same as that used by cmake-format, and the same file can be used for both programs.</p>
<p>cmake-format can spit out the default configuration for you as starting point for customization. Run with `--dump-config [yaml|json|python]`.</p>

<dl> 
<dt><b>infilepaths</b></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-f</b> <i>{page,stub,iframe}</i>, <b>--format</b> <i>{page,stub,iframe}</i></dt> 
<dd>whether to output a standalone `page` complete with &lt;html&gt;&lt;/html&gt; tags, or just the annotated content  </dd> 
<dt><b>-o</b> <i>OUTFILE_PATH</i>, <b>--outfile-path</b> <i>OUTFILE_PATH</i></dt> 
<dd>Where to write the formatted file. Default is stdout.  </dd> 
<dt><b>-c</b> <i>CONFIG_FILE</i>, <b>--config-file</b> <i>CONFIG_FILE</i></dt> 
<dd>path to configuration file  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Josh Bialkowski</pre>
<pre>josh.bialkowski@gmail.com</pre>
 <h2>DISTRIBUTION</h2>
<p>The latest version of cmake-annotate may be downloaded from <a href="https://github.com/cheshirekow/cmake_format">https://github.com/cheshirekow/cmake_format</a></p>

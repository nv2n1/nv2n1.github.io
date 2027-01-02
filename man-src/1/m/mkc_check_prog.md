---
title: "mkc_check_prog(1)"
name: "mkc_check_prog"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_prog/"
description: "mkc_check_prog – detects presense of header file."
---

<p>mkc_check_prog – detects presense of header file.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_prog &lt;progname&gt;
mkc_check_prog -h</code></pre><h2>DESCRIPTION</h2>
<p><b>mkc_check_prog</b> takes a name and looks for the file with that name which would be executable. Executable is searched for along the user's PATH. If appropriate executable is found, a path to it is printed. Otherwise, an error message is printed and <b>mkc_check_prog</b> exits with error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-i</b><i> progid</i></dt> 
<dd><i>progid</i> will be used as a part of _mkc_* cache file name.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PATH</b></dt> 
<dd>List of colon-separated directories.</dd> 
<dt><b>MKC_VERBOSE</b></dt> 
<dd>If set to 1, verbose messages are output to stderr.</dd> 
<dt><b>MKC_SHOW_CACHED</b></dt> 
<dd>If set to 1 and MKC_VERBOSE is set to 1, cached results are output to stderr.</dd> 
<dt><b>MKC_CACHEDIR</b></dt> 
<dd>Directory where temporary and cache files are created. If unset they are created in a current directory.</dd> 
<dt><b>MKC_NOCACHE</b></dt> 
<dd>All results are cached unless MKC_NOCACHE variable is set to 1.</dd> 
<dt><b>MKC_DELETE_TMPFILES</b></dt> 
<dd>If set to 1, temporary files are removed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   mkc_check_prog gawk
   mkc_check_prog c++
   mkc_check_prog lua
</pre> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>

---
title: "FileCache(3)"
name: "filecache"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filecache/"
description: "FileCache – keep more files open than the system permits"
---

<p>FileCache – keep more files open than the system permits</p> <h2>SYNOPSIS</h2>
<pre><code>    no strict 'refs';
    use FileCache;
    # or
    use FileCache maxopen =&gt; 16;
    cacheout $mode, $path;
    # or
    cacheout $path;
    print $path @data;
    $fh = cacheout $mode, $path;
    # or
    $fh = cacheout $path;
    print $fh @data;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;cacheout&quot; function will make sure that there's a filehandle open for reading or writing available as the pathname you give it. It automatically closes and re-opens files if you exceed your system's maximum number of file descriptors, or the suggested maximum <i>maxopen</i>.</p>
<dl> 
<dt>cacheout EXPR</dt> 
<dd>The 1-argument form of cacheout will open a file for writing ('&gt;') on it's first use, and appending ('&gt;&gt;') thereafter. <p>Returns EXPR on success for convenience. You may neglect the return value and manipulate EXPR as the filehandle directly if you prefer.</p> </dd> 
<dt>cacheout MODE, EXPR</dt> 
<dd>The 2-argument form of cacheout will use the supplied mode for the initial and subsequent openings. Most valid modes for 3-argument &quot;open&quot; are supported namely; '&gt;', '+&gt;', '&lt;', '&lt;+', '&gt;&gt;',  '|-'  and '-|'  <p>To pass supplemental arguments to a program opened with '|-'  or  '-|'  append them to the command string as you would system EXPR.</p> <p>Returns EXPR on success for convenience. You may neglect the return value and manipulate EXPR as the filehandle directly if you prefer.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>While it is permissible to &quot;close&quot; a FileCache managed file, do not do so if you are calling &quot;FileCache::cacheout&quot; from a package other than which it was imported, or with another module which overrides &quot;close&quot;. If you must, use &quot;FileCache::cacheout_close&quot;.</p>
<p>Although FileCache can be used with piped opens ('-|' or '|-') doing so is strongly discouraged. If FileCache finds it necessary to close and then reopen a pipe, the command at the far end of the pipe will be reexecuted - the results of performing IO on FileCache'd pipes is unlikely to be what you expect. The ability to use FileCache on pipes may be removed in a future release.</p>
<p>FileCache does not store the current file offset if it finds it necessary to close a file. When the file is reopened, the offset will be as specified by the original &quot;open&quot; file mode. This could be construed to be a bug.</p>
<p>The module functionality relies on symbolic references, so things will break under 'use strict' unless 'no strict &quot;refs&quot;' is also specified.</p> <h2>BUGS</h2>
<p><i>sys/param.h</i> lies with its &quot;NOFILE&quot; define on some systems, so you may have to set <i>maxopen</i> yourself.</p>

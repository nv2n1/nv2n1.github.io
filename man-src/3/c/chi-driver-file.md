---
title: "CHI::Driver::File(3)"
name: "chi-driver-file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-file/"
description: "CHI::Driver::File – File-based cache using one file per entry in a multi-level directory structure"
---

<p>CHI::Driver::File – File-based cache using one file per entry in a multi-level directory structure</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    my $cache = CHI-&gt;new(
        driver         =&gt; 'File',
        root_dir       =&gt; '/path/to/cache/root',
        depth          =&gt; 3,
        max_key_length =&gt; 64
    );</code></pre><h2>DESCRIPTION</h2>
<p>This cache driver stores data on the filesystem, so that it can be shared between processes on a single machine, or even on multiple machines if using NFS.</p>
<p>Each item is stored in its own file. By default, during a set, a temporary file is created and then atomically renamed to the proper file. While not the most efficient, it eliminates the need for locking (with multiple overlapping sets, the last one &quot;wins&quot;) and makes this cache usable in environments like NFS where locking might normally be undesirable.</p>
<p>By default, the base filename is the key itself, with unsafe characters escaped similar to URL escaping. If the escaped key is larger than &quot;max_key_length&quot; (default 248 characters), it will be digested. You may want to lower &quot;max_key_length&quot; if you are storing a lot of items as long filenames can be more expensive to work with.</p>
<p>The files are evenly distributed within a multi-level directory structure with a customizable &quot;depth&quot;, to minimize the time needed to search for a given entry.</p> <h2>CONSTRUCTOR OPTIONS</h2>
<p>When using this driver, the following options can be passed to CHI-&gt;<b>new()</b> in addition to the CHI.</p>
<dl> 
<dt>root_dir</dt> 
<dd>The location in the filesystem that will hold the root of the cache. Defaults to a directory called 'chi-driver-file' under the OS default temp directory (e.g. '/tmp' on UNIX). This directory will be created as needed on the first cache set.</dd> 
<dt>depth</dt> 
<dd>The number of subdirectories deep to place cache files. Defaults to 2. This should be large enough that no leaf directory has more than a few hundred files. Each non-leaf directory contains up to 16 subdirectories (0-9, A-F).</dd> 
<dt>dir_create_mode</dt> 
<dd>Permissions mode to use when creating directories. Defaults to 0775.</dd> 
<dt>file_create_mode</dt> 
<dd>Permissions mode to use when creating files, modified by the current umask. Defaults to 0666.</dd> 
<dt>file_extension</dt> 
<dd>Extension to append to filename. Default is &quot;.dat&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>path_to_key ( $key )</dt> 
<dd>Returns the full path to the cache file representing $key, whether or not that entry exists. Returns the empty list if a valid path cannot be computed, for example if the key is too long.</dd> 
<dt>path_to_namespace</dt> 
<dd>Returns the full path to the directory representing this cache's namespace, whether or not it has any entries.</dd>
</dl> <h2>TEMPORARY FILE RENAME</h2>
<p>By default, during a set, a temporary file is created and then atomically renamed to the proper file. This eliminates the need for locking. You can subclass and override method <i>generate_temporary_filename</i> to either change the path of the temporary filename, or skip the temporary file and rename altogether by having it return undef.</p> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

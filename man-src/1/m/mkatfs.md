---
title: "mkatfs(1)"
name: "mkatfs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkatfs/"
description: "mkatfs – create and configure AtFS object repository and derived object cache"
---

<p>mkatfs – create and configure AtFS object repository and derived object cache</p> <h2>SYNOPSIS</h2>
<pre><code>mkatfs [-cAmax_cached_per_cacheattr] [-cNmax_cached_per_name] [-cTmax_total_cached] [-cQ] [-ggroup] [-h] [-lpath] [-mmode] [-v] pathnames</code></pre><h2>DESCRIPTION</h2>
<p><i>mkatfs</i> may be used to create an AtFS object repository, to link an existing repository, to configure a repository, or to set the size attributes of an derived object cache. It applies to all directories occurring in the <i>pathnames</i> list. If the list is empty, mkatfs performs its action in the current directory.</p>
<p>Creating an AtFS object repository makes a directory named <i>AtFS</i> with several files and subdirectories in it.</p>
<p>The <i>-l</i> option causes mkatfs to link an existing AtFS repository to the current directory (or the directories in the pathnames list). The -l option expects a pathname to a directory containing an AtFS repository or a link to an AtFS repository (links may be chained) as argument. When linking a repository, mkatfs either creates a symbolic link or, if symbolic links are not available on your system, a file containing the name of the target directory. The latter will be interpreted by AtFS like a symbolic link.</p>
<p>Configuring an AtFS repository means, that the group and the protection may be changed. These operations perform a <a href="/docs/linux/man/1-chgrp/">chgrp</a>(1) and a <a href="/docs/linux/man/1-chmod/">chmod</a>(1) operation on the AtFS directory and all its subdirectories.</p>
<p>The <i>-cT</i>, <i>-cN</i>, and <i>-cA</i> options set the size of the derived object cache in the created AtFS object repository. You may set the maximum total number (cT) of derived files to be stored, the maximum number of derived files per name (cN) and the maximum number of derived files with the same name and the same caching attribute (cA). The relationship of the three values must always be cT &gt;= cN &gt;= cA. For more information on that topic check the cacheadm(1) manual page. The <i>-cQ</i> option queries the actual settings for the derived object cache size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cA</b> <i>max_cached_per_cacheattr</i></dt> 
<dd>Set the maximum number of derived files with the same name and the same caching attribute to be stored. Default is 1.</dd> 
<dt><b>-cN</b> <i>max_cached_per_name</i></dt> 
<dd>Set the maximum number of derived files with the same name to be stored. Default is 3.</dd> 
<dt><b>-cT</b> <i>max_total_cached</i></dt> 
<dd>Set the total maximum number of derived files to be stored in the derived object cache. Default is 64. <b>-g</b> <i>group</i> Set the group id of the generated directory to <i>group</i> (see <a href="/docs/linux/man/1-chgrp/">chgrp</a>(1)). <b>-h</b> Display help message.</dd> 
<dt><b>-l</b> <i>path</i></dt> 
<dd>Create an AtFS directory entry by setting a symbolic link to an existing AtFS object repository, rather than creating a new (empty) one. On System V machines, a file containing the target directory name will be generated. The AtFS functions will interpret this as surrogate for a symbolic link.</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Set the mode of all generated directories to <i>mode</i> (see <a href="/docs/linux/man/1-chmod/">chmod</a>(1)).</dd> 
<dt><b>-v</b></dt> 
<dd>Output version identification string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chgrp/">chgrp</a>(1), <a href="/docs/linux/man/1-chmod/">chmod</a>(1), atfsrepair(1), af_cache(3)</p> <h2>AUTHOR</h2>
<p>Andreas.Lampen@cs.tu-berlin.de</p>

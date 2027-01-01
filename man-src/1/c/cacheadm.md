---
title: "cacheadm(1)"
name: "cacheadm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cacheadm/"
description: "cacheadm – administer and configure AtFS derived object cache"
---

<p>cacheadm – administer and configure AtFS derived object cache</p> <h2>SYNOPSIS</h2>
<pre><code>cacheadm [-Amax_cached_per_cacheattr] [-Nmax_cached_per_name] [-Tmax_total_cached] [-q] [-v] directories</code></pre><h2>DESCRIPTION</h2>
<p><i>cacheadm</i> provides control over the size of a derived object cache. You may set the maximum total number (T) of derived files to be stored, the maximum number of derived files per name (N) and the maximum number of derived files with the same name and the same caching attribute (A). Called without any options, <i>cacheadm</i> returns the actual sizes of the derived object caches in the named dirctories. An empty list of directories causes <i>cacheadm</i> to operate on the current directory.</p>
<p>The relationship of the three cache size values must always be T &gt;= N &gt;= A. The caching attribute mechanism is described on the af_cache(3) manual page. When calculating your caching sizes you should keep in mind that you may set the total size (<i>T</i>) to any value but your cache will never grow bigger than <i>N*number_of_names</i>. Number_of_names is the number of source object histories in your directories, where derived objects may be compiled from. If you set <i>T</i> to an astronomic value, the cache adapt it's size to the number of source histories automatically.</p>
<p>In the current implementation, the caching sizes can only be increased. Reduction of the maximum cache size is only possible when the cache is empty. Hence you have to clean your cache (atfsrepair -C (1)) first if you want to shrink its size.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b> <i>max_cached_per_cacheattr</i></dt> 
<dd>Set the maximum number of derived files with the same name and the same caching attribute to be stored. Default is 1.</dd> 
<dt><b>-N</b> <i>max_cached_per_name</i></dt> 
<dd>Set the maximum number of derived files with the same name to be stored. Default is 3.</dd> 
<dt><b>-T</b> <i>max_total_cached</i></dt> 
<dd>Set the total maximum number of derived files to be stored in the derived object cache. Default is 64. <b>-q</b> Quiet operation. Suppresses any output to stdout. This option does not affect error messages (stderr).</dd> 
<dt><b>-v</b></dt> 
<dd>Output version identification string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-chgrp/">chgrp</a>(1), <a href="/docs/linux/man/1-chmod/">chmod</a>(1), atfsrepair(1), af_cache(3)</p> <h2>AUTHOR</h2>
<p>Andreas.Lampen@cs.tu-berlin.de</p>

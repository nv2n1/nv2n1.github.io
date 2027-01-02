---
title: "dwww-cache(8)"
name: "dwww-cache"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-cache/"
description: "dwww-cache – manage the dwww cache of converted documents"
---

<p>dwww-cache – manage the dwww cache of converted documents</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-cache --lookup type location
dwww-cache --store type location
dwww-cache --list type location
dwww-cache --list-all
dwww-cache --clean</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-cache</b> manages the cache of converted documents; it is part of <b>dwww</b>(7). An option (the first argument) specifies the operation. Some operations operate on the whole cache, and need no other arguments. Others need the second and third argument to specify the type and pathname of the original document. (See <b>dwww-convert</b>(8) for more information about the arguments.)</p>
<p>The operations are:</p>
<dl> 
<dt><b>--lookup</b></dt> 
<dd>If the document is in the cache, output it to the standard output. Otherwise, output nothing and return a non-zero status.</dd> 
<dt><b>--store</b></dt> 
<dd>Read the document from the standard input, output it to the standard output and store it into the cache. If there was an older version already in the cache, remove it.</dd> 
<dt><b>--list</b></dt> 
<dd>Output information about one document in the cache to the standard output. The information is one line, with five space delimited fields: type, pathname of original file, pathname of cached file, size (actually the last two bytes of size) of the cached file, and cache entry validity indicator (which can be either &quot;valid&quot; or &quot;outdated&quot;).</dd> 
<dt><b>--list-all</b></dt> 
<dd>Like <b>--list</b>, but for all documents.</dd> 
<dt><b>--clean</b></dt> 
<dd>Forget all cached documents that are already outdated.</dd>
</dl>
<p><b>dwww-cache</b> maintains a database with information of the cached documents. The documents themselves are stored in separate files in the cache directory. When old documents are removed from the cache by a suitable crontab entry, they will still exist in the database. The <b>--clean</b> operation removes all entries from the database where either the original or the converted file is missing or where the converted file is outdated.</p>
<p>To stop the cache from growing too large, there should be an entry for <b>dwww-refresh-cache</b>(8) in system <i>crontab</i> to remove cached files that have not been accessed for a while. The <b>dwww-refresh-cache</b>(8) program internally uses commands similar to</p>
<p>find /var/cache/dwww -atime +$DWWW_KEEPDAYS | xargs rm -f
<br/>
dwww-cache --clean</p><p>to remove all documents that have not been accessed for a number of days specified in the <i>$DWWW_KEEPDAYS</i> configuration variable.</p><p>The idea is to first delete the old cached files and then clean up the database. The policy of cleaning the cache has been kept outside of <b>dwww-cache</b> to keep the program simple, and to allow maximum flexibility. The default <b>dwww</b> installation creates a <i>/etc/cron.daily/dwww</i>, which automatically cleans the cache each day.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/cache/dwww/db</i></dt> 
<dd>The cache directory.</dd> 
<dt><i>/var/cache/dwww/db/.cache_db</i></dt> 
<dd>The database with information about all cached documents. This is a binary file, specially encoded for small size and high speed, and should not be touched by anyone but <b>dwww-cache</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-convert</b>(8). <b>dwww-refresh-cache</b>(8).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius &lt;liw@iki.fi&gt;. Modified by Robert Luberda &lt;robert@debian.org&gt;. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>

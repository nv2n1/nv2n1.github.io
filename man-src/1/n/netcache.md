---
title: "netcache(1)"
name: "netcache"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netcache/"
description: "netcache – local Internet cache handler for offpunk"
---

<p><code>netcache</code> – local Internet cache handler for offpunk</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>netcache</code></td> <td>[<code>--path</code>] [<code>--ids</code>] [<code>--offline</code>] [<code>--max-size</code> <var>MAX_SIZE</var>] [<code>--timeout</code> <var>TIMEOUT</var>] [<var>URL ...</var>]</td> </tr>
</table><table> <tr> <td><code>netcache</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Netcache is a command-line tool to retrieve, cache and access networked content. By default, netcache will returns a cached version of a given URL, downloading it only if a cache version doesn't exist. A validity duration, in seconds, can also be given so netcache downloads the content only if the existing cache is older than the validity.</p>
<p>Netcache can be forced into offline mode, in order to only fetch resources from the local cache, otherwise it would always refresh it from the version available online. It is also useful for mapping a given URL to its location in the cache, independently of whether it has been downloaded first.</p> <h3>Positional arguments</h3> <dl> 
<dt><var>URL</var></dt> 
<dd>download the URL and output the content.</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>show a help message and exit.</dd> 
<dt><code>--path</code></dt> 
<dd>output the path to the cache instead of the content of the URL.</dd> 
<dt><code>--ids</code></dt> 
<dd>return a list of id's for the gemini-site instead of the content of the cache.</dd> 
<dt><code>--offline</code></dt> 
<dd>do not attempt to download, return the cached version instead, or error if absent from the cache.</dd> 
<dt><code>--max-size</code> <var>MAX_SIZE</var></dt> 
<dd>cancel download of items above that size. The value is expressed in megabytes.</dd> 
<dt><code>--timeout</code> <var>TIMEOUT</var></dt> 
<dd>time to wait before cancelling connection. The value is expressed in seconds.</dd> 
<dt><code>--cache-validity</code> <code>-CACHE_VALIDITY</code></dt> 
<dd>Maximum age (in second) of the cached version before redownloading a new version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>netcache</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>ENVIRONMENT</h2>
<p>Set <code>OFFPUNK_CACHE_PATH</code> environment variable to use another location.</p> <pre>OFFPUNK_CACHE_PATH=/home/ploum/custom-cache netcache.py gemini://some.url</pre> <h2>FILES</h2>
<p>Default cache path is ~/.cache/offpunk.</p> <h2>SEE ALSO</h2>
<p>ansicat(1), migrate-offpunk-cache(1), offpunk(1), openk(1), <a href="https://offpunk.net/">https://offpunk.net/</a></p> <h2>AUTHORS</h2>
<p>Lionel Dricot (Ploum) &lt;<a href="mailto:offpunk2">offpunk2</a> <a href="mailto:at">at</a> <a href="mailto:ploum.eu">ploum.eu</a>&gt;</p>

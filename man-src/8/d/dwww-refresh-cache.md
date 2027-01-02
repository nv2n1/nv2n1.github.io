---
title: "dwww-refresh-cache(8)"
name: "dwww-refresh-cache"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-refresh-cache/"
description: "dwww-refresh-cache – rebuilds dwww cache directory"
---

<p>dwww-refresh-cache – rebuilds dwww cache directory</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-refresh-cache</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-refresh-cache</b> is a simple shell script, which deletes outdated cache files and rebuilds contents of the dwww cache directory <i>/var/cache/dwww</i>. In default installation, the script is called from <i>/etc/cron.daily/dwww</i>, so the cache is refreshed every day.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt>DWWW_KEEPDAYS</dt> 
<dd>Specifies, how many days documents that have not been accessed should be kept in the cache. Default is <b>10</b> days.</dd> 
<dt>DWWW_QUICKFIND_DB</dt> 
<dd>Location of the installed packages and programs cache file, generated with help of <b>dwww-quickfind</b>(8). Default is <i>/var/cache/dwww/quickfind.dat</i>.</dd> 
<dt>DWWW_DOCBASE2PKG_DB</dt> 
<dd>Location of the cache file, which maps installed doc-base files to packages names, used by the <b>dwww-build-menu</b>(8). Default is <i>/var/cache/dwww/docbase2pkg.dat</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dwww/dwww.conf</i></dt> 
<dd>Configuration file for <b>dwww</b>(7).</dd> 
<dt><i>/var/cache/dwww</i></dt> 
<dd>dwww cache directory.</dd> 
<dt><i>/etc/cron.daily/dwww.</i></dt> 
<dd>dwww daily cron job</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-build-menu</b>(8), <b>dwww-cache</b>(8), <b>dwww-find</b>(8).</p> <h2>AUTHOR</h2>
<p>Robert Luberda. <br/> See <b>dwww</b>(7), for copyrights and stuff.</p>

---
title: "conjunct(1)"
name: "conjunct"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conjunct/"
description: "conjunct – find dates of equinox or new or full moon"
---

<p>conjunct – find dates of equinox or new or full moon</p> <h2>SYNOPSIS</h2>
<pre><code>conjunct [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>conjunct</b> searches for one of these events: spring equinox (default), summer solstice, autumn equinox, winter solstice, new moon, or full moon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --start <i>date</i></b></dt> 
<dd>Set starting date (default is current date). The date may be either a Julian day number (e.g. 2454180.0 for noon, 2007 March 20) or an ISO 8601 date (e.g. 2007-03-20).</dd> 
<dt><b>-e, --end <i>date</i></b></dt> 
<dd>Set ending date (default is one year from now).</dd> 
<dt><b>-V, --vernal, --spring</b></dt> 
<dd>Search for spring equinox (default).</dd> 
<dt><b>-S, --summer</b></dt> 
<dd>Search for summer solstice.</dd> 
<dt><b>-A, --autumn, --fall</b></dt> 
<dd>Search for autumn equinox.</dd> 
<dt><b>-W, --winter</b></dt> 
<dd>Search for winter solstice.</dd> 
<dt><b>-N, --newmoon</b></dt> 
<dd>Search for new moon.</dd> 
<dt><b>-F, --fullmoon</b></dt> 
<dd>Search for full moon.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aa/">aa</a></b>(1).</p> <h2>AUTHOR</h2>
<p>conjunct was written by Stephen L. Moshier &lt;steve@moshier.net&gt;.</p>
<p>This manual page was written by James R. Van Zandt &lt;jrv@debian.org&gt;, for the Debian project (but may be used by others).</p>

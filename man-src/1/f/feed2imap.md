---
title: "feed2imap(1)"
name: "feed2imap"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feed2imap/"
description: "feed2imap – clever RSS/ATOM feed aggregator"
---

<p>feed2imap – clever RSS/ATOM feed aggregator</p> <h2>SYNOPSIS</h2>
<pre><code>feed2imap [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>feed2imap is an RSS/Atom feed aggregator. After Downloading feeds (over HTTP or HTTPS), it uploads them to a specified folder of an IMAP mail server. The user can then access the feeds using Mutt, Evolution, Mozilla Thunderbird or even a webmail.</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Run in verbose mode.</dd> 
<dt><b>-c</b>, <b>--rebuild-cache</b></dt> 
<dd>Rebuilds the cache. Fetches all items and mark them as already seen. Useful if you lose your .feed2imap.cache file.</dd> 
<dt><b>-f</b>, <b>--config </b><i>file</i><b></b></dt> 
<dd>Use another config file (~/.feed2imaprc is the default).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Homepage : http://home.gna.org/feed2imap/</p>
<p><b>feed2imaprc</b>(5), <b>feed2imap-cleaner</b>(1), <b>feed2imap-dumpconfig</b>(1), <b>feed2imap-opmlimport</b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2005 Lucas Nussbaum lucas@lucas-nussbaum.net</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

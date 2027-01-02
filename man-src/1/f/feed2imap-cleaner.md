---
title: "feed2imap-cleaner(1)"
name: "feed2imap-cleaner"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feed2imap-cleaner/"
description: "feed2imap-cleaner – Removes old items from IMAP folders"
---

<p>feed2imap-cleaner – Removes old items from IMAP folders</p> <h2>SYNOPSIS</h2>
<pre><code>feed2imap-cleaner [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>feed2imap-cleaner deletes old items from IMAP folders specified in the configuration file. The actual query string used to determine whether an item is old is : &quot;SEEN NOT FLAGGED BEFORE (3 days ago)&quot;. Which means that an item WON'T be deleted if it satisfies one of the following conditions :</p>
<dl> 
<dt>•</dt> 
<dd>It isn't 3 days old ;</dd> 
<dt>•</dt> 
<dd>It hasn't been read yet ;</dd> 
<dt>•</dt> 
<dd>It is flagged (marked as Important, for example).</dd> 
<dt><b>-d</b>, <b>--dry-run</b></dt> 
<dd>Don't remove anything, but show what would be removed if run without this option.</dd> 
<dt><b>-f</b>, <b>--config </b><i>file</i><b></b></dt> 
<dd>Use another config file (~/.feed2imaprc is the default).</dd>
</dl> <h2>BUGS</h2>
<p>Deletion criterias should probably be more configurable.</p> <h2>SEE ALSO</h2>
<p>Homepage : http://home.gna.org/feed2imap/</p>
<p><b>feed2imaprc</b>(5), <b>feed2imap</b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2005 Lucas Nussbaum lucas@lucas-nussbaum.net</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

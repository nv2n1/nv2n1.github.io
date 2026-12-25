---
title: "storeid_file_rewrite(8)"
name: "storeid_file_rewrite"
section: "8"
letter: "s"
url: "/docs/linux/man/8-storeid_file_rewrite/"
description: "storeid_file_rewrite"
---

<pre> storeid_file_rewrite - File based Store-ID helper for Squid
</pre> <h2>SYNOPSIS</h2>
<pre><code> storeid_file_rewrite filepath</code></pre><h2>DESCRIPTION</h2>
<p>This program acts as a store_id helper program, rewriting URLs passed by Squid into storage-ids that can be used to achieve better caching for websites that use different URLs for the same content.</p>
<p>It takes a text file with two tab separated columns. Column 1: Regular expression to match against the URL Column 2: Rewrite rule to generate a Store-ID Eg: ^http:\/\/[^\.]+\.dl\.sourceforge\.net\/(.*) http://dl.sourceforge.net.squid.internal/$1</p>
<p>Rewrite rules are matched in the same order as they appear in the rules file. So for best performance, sort it in order of frequency of occurrence.</p>
<p>This program will automatically detect the existence of a concurrency channel-ID and adjust appropriately. It may be used with any value 0 or above for the store_id_children concurrency= parameter.</p> <h2>OPTIONS</h2>
<p>The only command line parameter this helper takes is the regex rules file name.</p> <h2>AUTHOR</h2>
<p>This program and documentation was written by <i>Alan Mizrahi &lt;alan@mizrahi.com.ve</i>&gt;</p>
<p>Based on prior work by <i>Eliezer Croitoru &lt;eliezer@ngtech.co.il</i>&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
 Copyright (C) 2013 Alan Mizrahi &lt;alan@mizrahi.com.ve&gt;
 Based on code from Eliezer Croitoru &lt;eliezer@ngtech.co.il&gt;
 This program is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License as published by
 the Free Software Foundation; either version 2 of the License, or
 (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
 You should have received a copy of the GNU General Public License
 along with this program; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307, USA.
</pre> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>squid (8), GPL (7),</p>
<p>The Squid wiki https://wiki.squid-cache.org/Features/StoreID</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

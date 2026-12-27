---
title: "ext_delayer_acl(8)"
name: "ext_delayer_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_delayer_acl/"
description: "ext_delayer_acl – Squid external acl helper; causes squid to delay responding to HTTP requests."
---

<pre> delayer - Squid external ACL helper adding artificial delay to requests
</pre> <h2>SYNOPSIS</h2>
<pre><code> delayer [--help] [--debug] [--log file] [--wait msec]</code></pre><h2>DESCRIPTION</h2>
<p>Squid external acl helper; causes squid to delay responding to HTTP requests.</p>
<p>By carefully crafting the ACLs of a Squid setup it is possible to selectively delay requests received by a proxy. After the configured amount of time, it will always return &quot;true&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>Print help message to stdout</dd> 
<dt><b>--debug</b> or <b>-d</b></dt> 
<dd>Emit debugging output to STDERR and ultimately cache.log</dd> 
<dt><b>--log /path/to/file</b> or <b>-l /path/to/file</b></dt> 
<dd>Emit debugging output to specified file instead of STDERR. Also turns on debugging</dd> 
<dt><b>--wait msec</b> or <b>-w msec</b></dt> 
<dd>Delay each request by the specified amount of msec. Unless this option is specified, by default each submitted request will be delayed by half a second (500 msec).</dd>
</dl> <h2>CONFIGURATION</h2>
<p>To engage it, this snippet of configuration template can be used in squid.conf:</p>

<pre> external_acl_type delayer concurrency=100000 children-max=2 children-startup=1 children-idle=1 cache=10 %URI /path/to/delayer -w 200
 acl delay external delayer
 http_access allow acl1 acl2 acl3 delay !all
</pre>
<p>It is important that the acl referencing the delayer be the penultimate clause in the http_access line. It will cause delay to all requests that match all the preceding acls in the line. The !all clause at the end of the line will make it so that no traffic is authorized by this ACL, only the delay to evaluate the delay clause will be inserted before evaluating following http_access lines. It is also important to place the http_access line carefully in the sequence of all http_access_lines; it should be near the beginning, but be careful not to insert unwanted slow acls (especially proxy_auth).</p>
<p>It is possible to customize how delay is calculated for each request by modifying the &quot;calc_delay&quot; PERL function in the script, documentation on this is embedded in the source code comments.</p> <h2>AUTHOR</h2>
<p>This software is written by Francesco Chemolli &lt;kinkie@squid-cache.org&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
 (C) 2014 Francesco Chemolli &lt;kinkie@squid-cache.org&gt;
 This program is free software. You may redistribute copies of it under the
 terms of the GNU General Public License version 2, or (at your opinion) any
 later version.
</pre> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>squid (8), GPL (7),</p>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

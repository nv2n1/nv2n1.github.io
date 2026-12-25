---
title: "ext_file_userip_acl(8)"
name: "ext_file_userip_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_file_userip_acl/"
description: "ext_file_userip_acl – Restrict users to certain IP addresses, using a text file backend."
---

<p>ext_file_userip_acl – Restrict users to certain IP addresses, using a text file backend.</p>
<p>Version 1.0</p> <h2>SYNOPSIS</h2>
<pre><code>ext_file_userip_acl [-dh] [-f file name ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_file_userip_acl</b> is an installed binary. An external helper for the Squid external acl scheme.</p>
<p>It works by reading a pair composed by an IP address and an username on STDIN and matching it against a configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Write debug info to stderr.</dd> 
<dt><b>-f file</b></dt> 
<dd>Configuration <b>file</b> to load.</dd> 
<dt><b>-h</b></dt> 
<dd>Display the binary help and command line syntax info using stderr.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The <b>squid.conf</b> configuration for the external ACL should be:</p>
<p><b>external_acl_type type-name %SRC %LOGIN /path/to/ext_file_userip_acl -f /path/to/config.file</b></p>
<p>If the helper program finds a matching username/ip in the configuration file, it returns <b>OK</b> , otherwise it returns <b>ERR .</b></p>
<p>The configuration file format is as follows:</p>
<p>ip_addr[/netmask]	username|@group|ALL|NONE</p>
<p>Where <b>ip_addr</b> is a dotted quad format IP address, the <b>netmask</b> must be in dotted quad format too.</p>
<p>When the second parameter is prefixed with an <b>@</b> , the program will lookup the <b>/etc/group</b> file entry for the specified username.</p>
<p>There are other two directives, <b>ALL</b> and <b>NONE</b> , which mean &quot;any user on this IP address may authenticate&quot; or &quot;no user on this IP address may authenticate&quot;.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Rodrigo Campos &lt;rodrigo@geekbunker.org&gt;</i></p>
<p>This manual was written by <i>Rodrigo Campos &lt;rodrigo@geekbunker.org&gt;</i> <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

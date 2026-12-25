---
title: "ext_wbinfo_group_acl(8)"
name: "ext_wbinfo_group_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_wbinfo_group_acl/"
description: "ext_wbinfo_group_acl"
---

<pre> ext_wbinfo_group_acl - external ACL helper for Squid to verify NT Domain group membership using wbinfo.
</pre> <h2>SYNOPSIS</h2>
<pre><code> ext_wbinfo_group_acl [-dhK]</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_wbinfo_group_acl</b> is an installed executable script. It uses <b>wbinfo</b> from Samba to lookup group membership of logged in users.</p>
<p>This helper must be used in with an authentication scheme (typically Basic or NTLM) based on Windows NT/2000 domain users.</p>
<p>It reads from the standard input the domain username and a list of groups and tries to match each against the groups membership of the specified username.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Write debug info to stderr.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the help.</dd> 
<dt><b>-K</b></dt> 
<dd>Downgrade Kerberos credentials to NTLM.</dd>
</dl> <h2>CONFIGURATION</h2>
<pre>  external_acl_type wbinfo_check %LOGIN /path/to/ext_wbinfo_group_acl
  acl allowed_group external wbinfo_check Group1 Group2
  http_access allow allowed_group
</pre>
<p>If the local perl interpreter is in a unusual location it may need to be added:</p>

<pre>  external_acl_type wbinfo_check %LOGIN /path/to/perl /path/to/ext_wbinfo_group_acl
</pre> <h2>AUTHOR</h2>
<p>This program was written by Jerry Murdock &lt;jmurdock@itraktech.com&gt;</p>
<p>This manual was written by Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
 This program is put in the public domain by Jerry Murdock
 &lt;jmurdock@itraktech.com&gt;. It is distributed in the hope that it will
 be useful, but WITHOUT ANY WARRANTY; without even the implied warranty
 of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

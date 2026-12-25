---
title: "ext_unix_group_acl(8)"
name: "ext_unix_group_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_unix_group_acl/"
description: "ext_unix_group_acl – Squid UNIX Group ACL helper"
---

<p>ext_unix_group_acl – Squid UNIX Group ACL helper</p> <h2>SYNOPSIS</h2>
<pre><code>ext_unix_group_acl [-d] [-g  group ] [-g  group 
    ...] [-p] [-s]</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_unix_group_acl</b> allows Squid to base access controls on users memberships in UNIX groups.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d </b></dt> 
<dd>Write debug info to stderr. <b>-g </b><i>group </i> Specifies a group name to match.</dd> 
<dt><b>-p</b></dt> 
<dd>Also match the users primary group from <b>/etc/passwd</b></dd> 
<dt><b>-s</b></dt> 
<dd>Strip NT domain name component from user names (/ or \ separated)</dd>
</dl> <h2>CONFIGURATION</h2>
<p>This <b>squid.conf</b> example defines two Squid acls. <i>usergroup1</i> matches users in <i>group1</i> , and <i>usergroup2</i> matches users in <i>group2</i> or <i>group3</i></p>
<p><b>external_acl_type unix_group %LOGIN /usr/local/squid/libexec/ext_unix_group_acl -p</b>
<br/>
<b>acl usergroup1 external unix_group group1</b>
<br/>
<b>acl usergroup2 external unix_group group2 group3</b></p>
<p>By default up to 11 groups can be matched in one acl (including commandline specified groups). This limit is defined by <b>MAX_GROUPS</b> in the source code.</p> <h2>KNOWN ISSUES</h2>
<p>Does not understand GID aliased groups sometimes used to work around groups size limitations. If you are using GID aliased groups then you must specify each alias by name.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Rodrigo Campos &lt;rodrigo@geekbunker.org&gt;</i></p>
<p>This manual was written by <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p>
<p>Additionally bugs or bug-fixes can be reported to <i>Rodrigo Campos &lt;rodrigo@geekbunker.org&gt;</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

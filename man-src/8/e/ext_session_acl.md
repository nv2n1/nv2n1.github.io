---
title: "ext_session_acl(8)"
name: "ext_session_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_session_acl/"
description: "ext_session_acl – Squid session tracking external acl helper."
---

<p>ext_session_acl – Squid session tracking external acl helper.</p>
<p>Version 1.2</p> <h2>SYNOPSIS</h2>
<pre><code>ext_session_acl [-t timeout ] [-b database
    ] [-a]</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_session_acl</b> maintains a concept of sessions by monitoring requests and timing out sessions. The timeout is based either on idle use ( <b>-t</b> ) or a fixed period of time ( <b>-T</b> ). The former is suitable for displaying terms and conditions to a user; the latter is suitable for the display of advertisements or other notices (both as a splash page - see config examples in the wiki online). The session helper can also be used to force users to re-authenticate if the <b>%LOGIN</b> and <b>-a</b> are both used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t timeout</b></dt> 
<dd>Idle timeout for any session. The default if not specified (set to 3600 seconds).</dd> 
<dt><b>-T timeout</b></dt> 
<dd>Fixed timeout for any session. This will end the session after the timeout regardless of a user's activity. If used with <b>active</b> mode, this will terminate the user's session after <b>timeout</b> , after which another <b>LOGIN</b> will be required. <b>LOGOUT</b> will reset the session and timeout.</dd> 
<dt><b>-b path</b></dt> 
<dd><b>Path</b> to persistent database. If a file is specified then that single file is used as the database. If a path is specified, a Berkeley DB database environment is created within the directory. The advantage of the latter is better database support between multiple instances of the session helper. Using multiple instances of the session helper with a single database file will cause synchronization problems between processes. If this option is not specified the session details will be kept in memory only and all sessions will reset each time Squid restarts its helpers (Squid restart or rotation of logs).</dd> 
<dt><b>-a</b></dt> 
<dd>Active mode. In this mode sessions are started by evaluating an acl with the argument <b>LOGIN</b> , or terminated by the argument <b>LOGOUT .</b> Without this flag the helper automatically starts the session after the first request.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The <b>ext_session_acl</b> helper is a concurrent helper; therefore, the concurrency= option <b>must</b> be specified in the configuration.</p>
<p>Passive session configuration example using the default automatic mode</p>
<p><b>external_acl_type session ttl=300 negative_ttl=0 children=1 concurrency=200 %LOGIN /usr/local/squid/libexec/ext_session_acl</b>
<br/>
<b>acl session external session</b>
<br/>
<b>http_access deny !session</b>
<br/>
<b>deny_info http://your.server.example.com/bannerpage?url=%s session</b></p>
<p>Then set up <b>http://your.server.example.com/bannerpage</b> to display a session startup page and then redirect the user back to the requested URL given in the url query parameter.</p> <h2>AUTHOR</h2>
<p>This program and documentation was written by <i>Henrik Nordstrom &lt;henrik@henriknordstrom.net&gt;</i> <i>Andrew Beverley &lt;andy@andybev.com&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

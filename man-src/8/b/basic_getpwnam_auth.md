---
title: "basic_getpwnam_auth(8)"
name: "basic_getpwnam_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_getpwnam_auth/"
description: "basic_getpwnam_auth – Local Users auth helper for Squid"
---

<p>basic_getpwnam_auth – Local Users auth helper for Squid</p> <h2>SYNOPSIS</h2>
<pre><code>basic_getpwnam_auth</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_getpwnam_auth</b> allows Squid to authenticate any local user accounts to validate the user name and password of Basic HTTP authentication.</p>
<p>It uses <b>getpwnam()</b> and <b>getspnam()</b> routines for authentication.</p>
<p>This has the following advantages over the NCSA module:</p>
<dl> 
<dt>- Allows authentication of all known local users</dt> 
 
<dt>- Allows authentication through nsswitch.conf</dt> 
 
<dt>- Can handle NIS(+) requests</dt> 
 
<dt>- Can handle LDAP requests</dt> 
 
<dt>- Can handle PAM requests</dt> 

</dl> <h2>CONFIGURATION</h2>
<p><b>auth_param basic program /path/to/basic_getpwnam_auth</b>
<br/>
<b>auth_param basic children concurrency=1</b></p>
<p>When used for authenticating to local UNIX shadow password databases the program must be running as root or else it won't have sufficient permissions to access the user password database. Such use of this program is not recommended, but if you absolutely need to then make the program <b>setuid</b> <b>root</b></p>
<p><b>chown root basic_getpwnam_auth</b>
<br/>
<b>chmod u+s basic_getpwnam_auth</b></p>
<p>Please note that in such configurations it is also strongly recommended that the program is moved into a directory where normal users cannot access it, as this mode of operation will allow any local user to brute-force other users passwords. Also note the program has not been fully audited and the author cannot be held responsible for any security issues due to such installations.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Erik Hofman &lt;erik.hofman@a1.nl&gt;</i> <i>Robin Elfrink &lt;robin@a1.nl&gt;</i> <i>Giancarlo Razzolini &lt;linux-fan@onda.com.br&gt;</i></p>
<p>Based on original code by <i>Jon Thackray &lt;jrmt@uk.gdscorp.com&gt;.</i></p>
<p>This manual was written by <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/8-basic_pam_auth/">basic_pam_auth</a></b>(8), <b><a href="/docs/linux/man/8-basic_ncsa_auth/">basic_ncsa_auth</a></b>(8), <b><a href="/docs/linux/man/8-basic_ldap_auth/">basic_ldap_auth</a></b>(8), <b>basic_nis_auth</b>(8), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-getspnam/">getspnam</a></b>(3), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

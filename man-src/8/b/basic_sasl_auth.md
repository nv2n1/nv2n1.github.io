---
title: "basic_sasl_auth(8)"
name: "basic_sasl_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_sasl_auth/"
description: "basic_sasl_auth – Basic Authentication using SASL (specifically the cyrus-sasl authentication method)"
---

<p>basic_sasl_auth – Basic Authentication using SASL (specifically the cyrus-sasl authentication method)</p>
<p>Version 1.0</p> <h2>SYNOPSIS</h2>
<pre><code>basic_sasl_auth</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_sasl_auth</b> is an installed binary helper for Squid. SASL is configurable (somewhat like PAM). Each service authenticating against SASL identifies itself with an application name. Each application can be configured independently by the SASL administrator.</p> <h2>CONFIGURATION</h2>
<p>To configure the authentication method used the file <b>basic_sasl_auth.conf</b> can be placed in the appropriate location, usually <b>/usr/lib/sasl.</b></p>
<p>The authentication database is defined by the <b>pwcheck_method</b> parameter. Only the <b>PLAIN</b> authentication mechanism is used.</p>
<p>Examples: <b>pwcheck_method:sasldb</b> use sasldb - the default if no conf file is installed. <b>pwcheck_method:pam</b> <br/> - use PAM authentication database <b>pwcheck_method:passwd</b> <br/> - use traditional <b>/etc/passwd</b> <b>pwcheck_method:shadow</b> <br/> - use slightly less traditional /etc/shadow</p>
<p>Others methods may be supported by your cyrus-sasl implementation - consult your cyrus-sasl documentation for information.</p>
<p>Typically the authentication database ( <b>/etc/sasldb</b> , <b>/etc/shadow</b> , <b>PAM</b> ) can not be accessed by a normal user. You should use setuid/setgid and an appropriate user/group on the executable to allow the authenticator to access the appropriate password database. If the access to the database is not permitted then the authenticator will typically fail with &quot;-1, generic error&quot;.</p>
 <p><b>chown root.mail basic_sasl_auth</b> <br/> <b>chmod ug+s basic_sasl_auth</b></p> <p>If the application name <b>basic_sasl_auth</b> will also be used for the PAM service name if <b>pwcheck_method:pam</b> is chosen. And example PAM configuration file <b>basic_sasl_auth.pam</b> is also included.</p> <h2>AUTHOR</h2>
<p>This program was written by <i>Ian Castle &lt;ian.castle@coldcomfortfarm.net&gt;</i></p>
<p>This manual was written by <i>Ian Castle &lt;ian.castle@coldcomfortfarm.net&gt;</i> <i>Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/3-sasl/">SASL</a></b>(3), <b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

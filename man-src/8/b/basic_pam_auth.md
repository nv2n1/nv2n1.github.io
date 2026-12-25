---
title: "basic_pam_auth(8)"
name: "basic_pam_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_pam_auth/"
description: "basic_pam_auth – PAM Basic authentication helper for Squid"
---

<p>basic_pam_auth – PAM Basic authentication helper for Squid</p> <h2>SYNOPSIS</h2>
<pre><code>basic_pam_auth [-n service name 
  TTL ] [-o] [-1]</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_pam_auth</b> allows Squid to connect to a mostly any available PAM database to validate the user name and password of Basic HTTP authentication.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s service-name</b></dt> 
<dd>Specifies the PAM service name Squid uses, defaults to <b>squid</b></dd> 
<dt><b>-t TTL</b></dt> 
<dd>Enables persistent PAM connections where the connection to the PAM database is kept open and reused for new logins. The TTL specifies how long the connection will be kept open (in seconds). Default is to not keep PAM connections open. Please note that the use of persistent PAM connections is slightly outside the PAM specification and may not work with all PAM configurations.</dd> 
<dt><b>-o</b></dt> 
<dd>Do not perform the PAM account management group (account expiration etc)</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The program needs a PAM service to be configured in <b>/etc/pam.conf</b> or <b>/etc/pam.d/squid</b></p>
<p>The default service name is <b>squid</b> , and the program makes use of the <b>auth</b> and <b>account</b> management groups to verify the password and the accounts validity.</p>
<p>For details on how to configure PAM services, see the PAM documentation for your system. This manual does not cover PAM configuration details.</p> <h2>NOTES</h2>
<p>When used for authenticating to local UNIX shadow password databases the program must be running as root or else it won't have sufficient permissions to access the user password database. Such use of this program is not recommended, but if you absolutely need to then make the program setuid root</p> <p><b>chown root basic_pam_auth</b> <br/> <b>chmod u+s basic_pam_auth</b></p> <p>Please note that in such configurations it is also strongly recommended that the program is moved into a directory where normal users cannot access it, as this mode of operation will allow any local user to brute-force other users passwords. Also note the program has not been fully audited and the author cannot be held responsible for any security issues due to such installations.</p> <h2>AUTHOR</h2>
<p>This program and documentation was written by <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>Squid <b>basic_pam_auth</b> and this manual is Copyright 1999,2002,2003 <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i> Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> PAM Systems Administrator Guide <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

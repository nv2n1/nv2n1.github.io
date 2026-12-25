---
title: "negotiate_kerberos_auth(8)"
name: "negotiate_kerberos_auth"
section: "8"
letter: "n"
url: "/docs/linux/man/8-negotiate_kerberos_auth/"
description: "negotiate_kerberos_auth – Squid kerberos based authentication helper"
---

<p>negotiate_kerberos_auth – Squid kerberos based authentication helper</p>
<p>Version 3.0.4sq</p> <h2>SYNOPSIS</h2>
<pre><code>negotiate_kerberos_auth [-h] [-d] [-i] [-r] [-s
    Service-Principal-Name] [-k Keytab-Name] [-c Replay-Cache-Directory] [-t
    Replay-Cache-Type]</code></pre><h2>DESCRIPTION</h2>
<p><b>negotiate_kerberos_auth</b> is an installed binary and allows Squid to authenticate users via the Negotiate protocol and Kerberos.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display the binary help and command line syntax info using stderr.</dd> 
<dt><b>-d</b></dt> 
<dd>Write debug messages to stderr.</dd> 
<dt><b>-i</b></dt> 
<dd>Write informational messages to stderr.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove realm from username before returning the username to squid.</dd> 
<dt><b>-s Service-Principal-name</b></dt> 
<dd>Provide Service Principal Name.</dd> 
<dt><b>-k Keytab-Name</b></dt> 
<dd>Provide Kerberos Keytab Name (Default: /etc/krb5.keytab)</dd> 
<dt><b>-c Replay-Cache-Directory</b></dt> 
<dd>Provide Replay Cache Directory (Default: /var/tmp)</dd> 
<dt><b>-t Replay-Cache-Type</b></dt> 
<dd>Provide Replay Cache Type (Default: dfl)</dd>
</dl> <h2>CONFIGURATION</h2>
<p>This helper is intended to be used as an <b>authentication</b> helper in <b>squid.conf.</b></p>

<pre>auth_param negotiate program /path/to/negotiate_kerberos_auth
auth_param negotiate children 10
auth_param negotiate keep_alive on</pre>
<p><b>NOTE:</b> The following squid startup file modification may be required:</p>
<p>Add the following lines to the squid startup script to point squid to a keytab file which contains the HTTP/fqdn service principal for the default Kerberos domain. The keytab name can also be provided by the -k &lt;keytab name&gt; option. The fqdn must be the proxy name set in IE <br/> or firefox. You can not use an IP address.</p>
<p>KRB5_KTNAME=/etc/squid/HTTP.keytab export KRB5_KTNAME</p>
<p>If you use a different Kerberos domain than the machine itself is in you can point squid to the separate Kerberos config file by setting the following environment variable in the startup script.</p>
<p>KRB5_CONFIG=/etc/krb5-squid.conf export KRB5_CONFIG</p>
<p>Kerberos can keep a replay cache to detect the reuse of Kerberos tickets (usually only possible in a 5 minute window) . If squid is under high load with Negotiate(Kerberos) proxy authentication requests the replay cache checks can create high CPU load. If the environment does not require high security the replay cache check can be disabled for MIT based Kerberos implementations by adding the below to the startup script or use the -t none option.</p>
<p>KRB5RCACHETYPE=none export KRB5RCACHETYPE</p>
<p>If negotiate_kerberos_auth doesn't determine for some reason the right service principal you can provide it with -s HTTP/fqdn.</p>
<p>If you serve multiple Kerberos realms add a HTTP/fqdn@REALM service principal per realm to the HTTP.keytab file and use the -s GSS_C_NO_NAME option with negotiate_kerberos_auth.</p>
 <h2>AUTHOR</h2>
<p>This program was written by <i>Markus Moeller &lt;markus_moeller@compuserve.com&gt;</i></p>
<p>This manual was written by <i>Markus Moeller &lt;markus_moeller@compuserve.com&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2014 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using http://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8) <b>ext_kerberos_ldap_group_acl</b>(8) <br/> <b>RFC4559</b> - SPNEGO-based Kerberos and NTLM HTTP Authentication in Microsoft Windows, <br/> <b>RFC2478</b> - The Simple and Protected GSS-API Negotiation Mechanism, <br/> <b>RFC1964</b> - The Kerberos Version 5 GSS-API Mechanism, <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/ https://wiki.squid-cache.org/ConfigExamples/Authenticate/Kerberos</p>

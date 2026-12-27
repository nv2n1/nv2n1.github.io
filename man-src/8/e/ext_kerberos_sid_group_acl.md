---
title: "ext_kerberos_sid_group_acl(8)"
name: "ext_kerberos_sid_group_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_kerberos_sid_group_acl/"
description: "ext_kerberos_sid_group_acl is an installed executable script."
---

<pre> ext_kerberos_sid_group_acl - external ACL helper for Squid to verify AD Domain group membership using sid.
</pre> <h2>SYNOPSIS</h2>
<pre><code> ext_kerberos_sid_group_acl [-d] [-h] -p Principal Name -D Domain Controller -b Base DN -G Group1:Group2</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_kerberos_sid_group_acl</b> is an installed executable script. It uses <b>ldapsearch</b> from Openldap to lookup the name of a AD group sid.</p>
<p>This helper must be used in with the negotiate_kerberos_auth helper in a Microsoft AD or Samba environment.</p>
<p>It reads from the standard input the domain username and a list of group sids and tries to match the group SIDs to the AD group sids.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Write debug info to stderr.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the help.</dd> 
<dt><b>-p principal name</b></dt> 
<dd>Principal name in squid keytab to use for ldap authentication to AD</dd> 
<dt><b>-D domain controller</b></dt> 
<dd>Domain controller to contact to lookup group SID</dd> 
<dt><b>-b base DN</b></dt> 
<dd>Base DN for ldap search</dd> 
<dt><b>-G AD group name</b></dt> 
<dd>AD group name to be used for SID lookup. List separated by a colon (:)</dd>
</dl> <h2>CONFIGURATION</h2>
<pre>  auth_param negotiate program /path/to/negotiate_wrapper_auth -d \
       --ntlm /path/to/ntlm_auth --helper-protocol=squid-2.5-ntlmssp --domain example.com \
       --kerberos /path/to/negotiate_kerberos_auth -d -s GSS_C_NO_NAME -k /path/to/squid.keytab -t none
  external_acl_type sid_check %LOGIN %note{group} /path/to/kerberos_sid_group_acl -p principal -D dc1.example.com -b &quot;DC=example,DC=com&quot; -G Group1:Group2
  acl squid_allow external sid_check
  acl allowed_group external sid_check
  http_access allow allowed_group
</pre>
<p>If the local perl interpreter is in a unusual location it may need to be added:</p>

<pre>  external_acl_type sid_check %LOGIN %note{group} /path/to/perl /path/to/kerberos_sid_group_acl -p principal -D dc1.example.com -b &quot;DC=example,DC=com&quot; -G Group1:Group2
</pre> <h2>AUTHOR</h2>
<p>This program was written by Markus Moeller &lt;markus_moeller@compuserve.com&gt;</p>
<p>This manual was written by Markus Moeller &lt;markus_moeller@compuserve.com&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
 This program is put in the public domain by Markus Moeller
 &lt;markus_moeller@compuserve.com&gt;. It is distributed in the hope that it will
 be useful, but WITHOUT ANY WARRANTY; without even the implied warranty
 of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-negotiate_kerberos_auth/">negotiate_kerberos_auth</a></b>(8)</p>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

---
title: "ext_ldap_group_acl(8)"
name: "ext_ldap_group_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_ldap_group_acl/"
description: "ext_ldap_group_acl – Squid LDAP external acl group helper"
---

<p>ext_ldap_group_acl – Squid LDAP external acl group helper</p>
<p>Version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>ext_ldap_group_acl -b base-DN -f filter
    [ options ] [ server [ ':'  port ] | URI ]
    ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ext_ldap_group_acl</b> allows Squid to connect to a LDAP directory to authorize users via LDAP groups. LDAP options are specified as parameters on the command line, while the username(s) and group(s) to be checked against the LDAP directory are specified on subsequent lines of input to the helper, one username/group pair per line separated by a space.</p>
<p>As expected by the <b>external_acl_type</b> construct of Squid, after specifying a username and group followed by a new line, this helper will produce either <b>OK</b> or <b>ERR</b> on the following line to show if the user is a member of the specified group.</p>
<p>The program operates by searching with a search filter based on the users user name and requested group, and if a match is found it is determined that the user belongs to the group.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>never|always|search|find</i></dt> 
<dd>When to dereference aliases. Defaults to 'never'</dd>
<dd><b>never</b> dereference aliases (default), <b>always</b> dereference aliases, only during a <b>search</b> or only to <b>find</b> the base object</dd></dl>
<dl> 
<dt><b>-b </b><i>basedn </i></dt> 
<dd><b>REQUIRED.</b> Specifies the base DN under which the groups are located.</dd> 
<dt><b>-B </b><i>basedn </i></dt> 
<dd>Specifies the base DN under which the users are located (if different)</dd> 
<dt><b>-c</b><i> connect_timeout</i></dt> 
<dd>Specify timeout used when connecting to LDAP servers (requires Netscape LDAP API libraries)</dd> 
<dt><b>-d</b></dt> 
<dd>Debug mode where each step taken will get reported in detail. Useful for understanding what goes wrong if the result is not what was expected.</dd> 
<dt><b>-D </b><i>binddn </i><b>-w </b><i>password</i></dt> 
<dd>The DN and password to bind as while performing searches. Required if the LDAP directory does not allow anonymous searches.</dd>
<dd>As the password needs to be printed in plain text in your Squid configuration and will be sent on the command line to the helper it is strongly recommended to use a account with minimal associated privileges. This to limit the damage in case someone could get hold of a copy of your Squid configuration file or extracts the password used from a process listing.</dd></dl>
<dl> 
<dt><b>-D </b><i>binddn </i><b>-W </b><i>secretfile </i></dt> 
<dd>The DN and the name of a file containing the password to bind as while performing searches.</dd>
<dd>Less insecure version of the former parameter pair with two advantages: The password does not occur in the process listing, and the password is not being compromised if someone gets the squid configuration file without getting the secretfile.</dd></dl>
<dl> 
<dt><b>-E </b><i>certpath</i></dt> 
<dd>Enable LDAP over SSL (requires Netscape LDAP API libraries)</dd> 
<dt><b>-f </b><i>filter</i></dt> 
<dd>LDAP search filter used to search the LDAP directory for any matching group memberships. In the filter <b>%u</b> will be replaced by the user name (or DN if the <b>-F</b> or <b>-u</b> options are used) and <b>%g</b> by the requested group name.</dd> 
<dt><b>-F </b><i>filter</i></dt> 
<dd>LDAP search filter used to search the LDAP directory for any matching users. In the filter <b>%s</b> will be replaced by the user name. If <b>%</b> is to be included literally in the filter then use <b>%%</b></dd> 
<dt><b>-g</b></dt> 
<dd>Specifies that the first query argument sent to the helper by Squid is a extension to the basedn and will be temporarily added in front of the global basedn for this query.</dd> 
<dt><b>-h</b><i> ldapserver</i></dt> 
<dd>Specify the LDAP server to connect to</dd> 
<dt><b>-H</b><i> ldapuri</i></dt> 
<dd>Specify the LDAP server to connect to by a LDAP URI (requires OpenLDAP libraries)</dd> 
<dt><b>-K</b></dt> 
<dd>Strip Kerberos Realm component from user names (@ separated)</dd> 
<dt><b>-p</b><i> ldapport</i></dt> 
<dd>Specify an alternate TCP port where the LDAP server is listening if other than the default LDAP port 389.</dd> 
<dt><b>-P</b></dt> 
<dd>Use a persistent LDAP connection. Normally the LDAP connection is only open while verifying a users group membership to preserve resources at the LDAP server. This option causes the LDAP connection to be kept open, allowing it to be reused for further user validations. Recommended for larger installations.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not follow referrals</dd> 
<dt><b>-s </b><i>base|one|sub</i></dt> 
<dd>search scope. Defaults to <b>sub</b></dd>
<dd><b>base</b> object only,</dd> 
 
<dd><b>one</b> level below the base object or</dd> 
 
<dd><b>sub</b>tree below the base object</dd></dl>
<dl> 
<dt><b>-S</b></dt> 
<dd>Strip NT domain name component from user names (/ or \ separated)</dd> 
<dt><b>-t</b><i> search_timeout</i></dt> 
<dd>Specify time limit on LDAP search operations</dd> 
<dt><b>-u </b><i>attr</i></dt> 
<dd>LDAP attribute used to construct the user DN from the user name and base dn without needing to search for the user. A maximum of 16 occurrences of <b>%s</b> are supported.</dd> 
<dt><b>-v</b><i> 2|3</i></dt> 
<dd>LDAP protocol version. Defaults to <b>3</b> if not specified.</dd> 
<dt><b>-Z</b></dt> 
<dd>Use TLS encryption</dd>
</dl> <h2>CONFIGURATION</h2>
<p>This helper is intended to be used as an <b>external_acl_type</b> helper in <b>squid.conf .</b></p>
<p><b>external_acl_type ldap_group %LOGIN /path/to/ext_ldap_group_acl ...</b>
<br/>
<b>acl group1 external ldap_group Group1</b>
<br/>
<b>acl group2 external ldap_group Group2</b></p>
<p><b>NOTE:</b> When constructing search filters it is recommended to first test the filter using <b>ldapsearch</b> to verify that the filter matches what you expect before you attempt to use <b>ext_ldap_group_acl</b></p> <h2>AUTHOR</h2>
<p>This program was written by <i>Flavio Pescuma &lt;flavio@marasystems.com&gt;</i> <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p>
<p>Based on prior work in <b>squid_ldap_auth</b> by <i>Glen Newton &lt;glen.newton@nrc.ca&gt;</i></p>
<p>This manual was written by <i>Henrik Nordstrom &lt;hno@marasystems.com&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p>
<p>Or contact your favorite LDAP list/friend if the question is more related to LDAP than Squid.</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/8-basic_ldap_auth/">basic_ldap_auth</a></b>(8), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> Your favorite LDAP documentation <br/> <b>RFC2254</b> - The String Representation of LDAP Search Filters, <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

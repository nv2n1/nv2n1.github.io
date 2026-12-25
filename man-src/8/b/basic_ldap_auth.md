---
title: "basic_ldap_auth(8)"
name: "basic_ldap_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_ldap_auth/"
description: "basic_ldap_auth – LDAP authentication helper for Squid"
---

<p>basic_ldap_auth – LDAP authentication helper for Squid</p> <h2>SYNOPSIS</h2>
<pre><code>basic_ldap_auth -b " base DN
    " [-u attribute ] [ options
    ] [ LDAP server name [: port ]| URI ]...
  
  basic_ldap_auth -b " base DN
    " -f " LDAP search filter
    " [ options ] [ LDAP server name [:
    port ]| URI ]...</code></pre><h2>DESCRIPTION</h2>
<p><b>basic_ldap_auth</b> allows Squid to connect to a LDAP directory to validate the user name and password of Basic HTTP authentication. LDAP options are specified as parameters on the command line, while the username(s) and password(s) to be checked against the LDAP directory are specified on subsequent lines of input to the helper, one username/password pair per line separated by a space.</p>
<p>As expected by the basic authentication construct of Squid, after specifying a username and password followed by a new line, this helper will produce either <b>OK</b> or <b>ERR</b> on the following line to show if the specified credentials are correct according to the LDAP directory.</p>
<p>The program has two major modes of operation. In the default mode of operation the users DN is constructed using the base DN and user attribute. In the other mode of operation a search filter is used to locate valid user DN's below the base DN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b basedn</b></dt> 
<dd><b>REQUIRED.</b> Specifies the base DN under which the users are located.</dd> 
<dt><b>-f filter</b></dt> 
<dd>LDAP search <b>filter</b> to locate the user DN. Required if the users are in a hierarchy below the base DN, or if the login name is not what builds the user specific part of the users DN. <br/> The search filter can contain up to 15 occurrences of <b>%s</b> which will be replaced by the username, as in <b>&quot;uid=%s&quot;</b> for RFC2037 directories. For a detailed description of LDAP search filter syntax see RFC2254. <br/> Will crash if other <b>%</b> values than <b>%s</b> are used, or if more than 15 <b>%s</b> are used.</dd> 
<dt><b>-u userattr</b></dt> 
<dd>Specifies the name of the DN attribute that contains the username/login. Combined with the base DN to construct the users DN when no search filter is specified ( <b>-f</b> option). Defaults to <b>uid</b> <br/> <b>Note:</b> This can only be done if all your users are located directly under the same position in the LDAP tree and the login name is used for naming each user object. If your LDAP tree does not match these criteria or if you want to filter who are valid users then you need to use a search filter to search for your users DN ( <b>-f</b> option).</dd> 
<dt><b>-U passwordattr</b></dt> 
<dd>Use <i>ldap_compare</i> instead of <i>ldap_simple_bind</i> to verify the users password. <b>passwordattr</b> is the LDAP attribute storing the users password.</dd> 
<dt><b>-s base|one|sub</b></dt> 
<dd>Search scope when performing user DN searches specified by the <b>-f</b> option. Defaults to <b>sub</b></dd>
<dd><b>base</b> object only,</dd> 
 
<dd><b>one</b> level below the base object or</dd> 
 
<dd><b>sub</b>tree below the base object</dd></dl>
<dl> 
<dt><b>-D binddn -w password</b></dt> 
<dd>The DN and password to bind as while performing searches. Required by the <b>-f</b> flag if the directory does not allow anonymous searches. <br/> As the password needs to be printed in plain text in your Squid configuration it is strongly recommended to use a account with minimal associated privileges. This to limit the damage in case someone could get hold of a copy of your Squid configuration file.</dd> 
<dt><b>-D binddn -W secretfile </b></dt> 
<dd>The DN and the name of a file containing the password to bind as while performing searches. <br/> Less insecure version of the former parameter pair with two advantages: The password does not occur in the process listing, and the password is not being compromised if someone gets the squid configuration file without getting the secretfile.</dd> 
<dt><b>-P</b></dt> 
<dd>Use a persistent LDAP connection. Normally the LDAP connection is only open while validating a username to preserve resources at the LDAP server. This option causes the LDAP connection to be kept open, allowing it to be reused for further user validations. Recommended for larger installations.</dd> 
<dt><b>-O</b></dt> 
<dd>Only bind once per LDAP connection. Some LDAP servers do not allow re-binding as another user after a successful <i>ldap_bind.</i> The use of this option always opens a new connection for each login attempt. If combined with the <b>-P</b> option for persistent LDAP connection then the connection used for searching for the user DN is kept persistent but a new connection is opened to verify each users password once the DN is found.</dd> 
<dt><b>-R</b></dt> 
<dd>Do not follow referrals</dd> 
<dt><b>-a never|always|search|find</b></dt> 
<dd>when to dereference aliases. Defaults to <b>never</b></dd>
<dd><b>never</b> dereference aliases (default), <b>always</b> dereference aliases, only during a <b>search</b> or only to <b>find</b> the base object.</dd></dl>
<dl> 
<dt><b>-H ldap_uri</b></dt> 
<dd>Specify the LDAP server to connect to by LDAP URI (requires OpenLDAP libraries). Servers can also be specified last on the command line.</dd> 
<dt><b>-h ldap_server</b></dt> 
<dd>Specify the LDAP server to connect to. Servers can also be specified last on the command line.</dd> 
<dt><b>-p ldap_port</b></dt> 
<dd>Specify an alternate TCP port where the LDAP server is listening if other than the default LDAP port 389. Can also be specified within the server specification by using servername:port syntax.</dd> 
<dt><b>-v 2|3</b></dt> 
<dd>LDAP protocol version. Defaults to <b>3</b> if not specified.</dd> 
<dt><b>-Z</b></dt> 
<dd>Use TLS encryption</dd> 
<dt><b>-S certpath</b></dt> 
<dd>Enable LDAP over SSL (requires Netscape LDAP API libraries)</dd> 
<dt><b>-c connect_timeout</b></dt> 
<dd>Specify <b>timeout</b> used when connecting to LDAP servers (requires Netscape LDAP API libraries)</dd> 
<dt><b>-t search_timeout</b></dt> 
<dd>Specify time limit on LDAP search operations</dd> 
<dt><b>-d</b></dt> 
<dd>Debug mode where each step taken will get reported in detail. Useful for understanding what goes wrong if the results is not what is expected.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>For directories using the RFC2307 layout with a single domain, all you need to specify is usually the base DN under where your users are located and the server name:</p>
<p><b>basic_ldap_auth -b ou=people,dc=your,dc=domain ldapserver</b></p>
<p>If you have sub-domains then you need to use a search filter approach to locate your user DNs as these can no longer be constructed directly from the base DN and login name alone:</p>
<p><b>basic_ldap_auth -b dc=your,dc=domain -f uid=%s ldapserver</b></p>
<p>And similarly if you only want to allow access to users having a specific attribute</p>
<p><b>basic_ldap_auth -b dc=your,dc=domain -f (&amp;(uid=%s)(specialattribute=value)) ldapserver</b></p>
<p>Or if the user attribute of the user DN is <b>cn</b> instead of <b>uid</b> and you do not want to have to search for the users then you could use something like the following example for Active Directory:</p>
<p><b>basic_ldap_auth -u cn -b cn=Users,dc=your,dc=domain ldapserver</b></p>
<p>If you want to search for the user DN and your directory does not allow anonymous searches then you must also use the <b>-D</b> and <b>-w</b> flags to specify a user DN and password to log in as to perform the searches, as in the following complex Active Directory example</p>
<p><b>basic_ldap_auth -P -R -b dc=your,dc=domain -D cn=squid,cn=users,dc=your,dc=domain -w secretsquidpassword -f (&amp;(userPrincipalName=%s)(objectClass=Person)) activedirectoryserver</b></p>
<p><b>NOTE:</b> When constructing search filters it is strongly recommended to test the filter using <b>ldapsearch</b> before you attempt to use <b>basic_ldap_auth.</b> This to verify that the filter matches what you expect.</p> <h2>AUTHOR</h2>
<p>This program is written by <i>Glenn Newton &lt;gnewton@wapiti.cisti.nrc.ca&gt;</i> <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i> This manual is written by <i>Henrik Nordstrom &lt;hno@squid-cache.org&gt;</i></p> <h2>COPYRIGHT</h2><p> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors <br/> * <br/> * Squid software is distributed under GPLv2+ license and includes <br/> * contributions from numerous individuals and organizations. <br/> * Please see the COPYING and CONTRIBUTORS files for details.</p>
<p>This program and documentation is copyright to the authors named above.</p>
<p>Distributed under the GNU General Public License (GNU GPL) version 2 or later (GPLv2+).</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list</i> &lt;squid-users@lists.squid-cache.org&gt;</p>
<p>Or to your favorite LDAP list/friend if the question is more related to LDAP than Squid.</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org&gt;</i></p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list</i> &lt;squid-dev@lists.squid-cache.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-squid/">squid</a></b>(8), <b><a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a></b>(1), <b><a href="/docs/linux/man/7-gpl/">GPL</a></b>(7), <br/> Your favorite LDAP documentation. <br/> <b>RFC2254</b> - The String Representation of LDAP Search Filters, <br/> The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq <br/> The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>

---
title: "shishi_realm_for_server_dns(3)"
name: "shishi_realm_for_server_dns"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_realm_for_server_dns/"
description: "shishi_realm_for_server_dns – API function"
---

<p>shishi_realm_for_server_dns – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
char * shishi_realm_for_server_dns(Shishi * handle, char * server);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>char * server</dt> 
<dd>Hostname to find realm for.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Finds the realm for a host <i>server</i> using DNS lookup, as is prescribed in &quot;draft-ietf-krb-wg-krb-dns-locate-03.txt&quot;.</p>
<p>Since DNS lookup can be spoofed, relying on the realm information may result in a redirection attack. In a single-realm scenario, this only achieves a denial of service, but with trust across multiple realms the attack may redirect you to a compromised realm. For this reason, Shishi prints a warning, suggesting that the user should instead add a proper 'server-realm' configuration token.</p>
<p>To illustrate the DNS information used, here is an extract from a zone file for the domain ASDF.COM:</p>
<p>_kerberos.asdf.com. IN TXT &quot;ASDF.COM&quot; _kerberos.mrkserver.asdf.com. IN TXT &quot;MARKETING.ASDF.COM&quot; _kerberos.salesserver.asdf.com. IN TXT &quot;SALES.ASDF.COM&quot;</p>
<p>Let us suppose that in this case, a client wishes to use a service on the host &quot;foo.asdf.com&quot;. It would first query for</p>
<p>_kerberos.foo.asdf.com. IN TXT</p>
<p>Finding no match, it would then query for</p>
<p>_kerberos.asdf.com. IN TXT</p>
<p>With the resource records stated above, the latter query returns a positive answer.</p> <h2>RETURN VALUE</h2>
<p>Returns realm for the indicated host, or <b>NULL</b> if no relevant TXT record could be found.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

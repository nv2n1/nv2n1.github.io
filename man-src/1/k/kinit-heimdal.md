---
title: "kinit.heimdal(1)"
name: "kinit-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kinit-heimdal/"
description: "kinit – acquire initial tickets"
---

<p><code>kinit</code> – acquire initial tickets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kinit</code></td> <td>[<code>--afslog</code>] [<code>-c</code> <var>cachename</var> | <code>--cache=</code><var>cachename</var>] [<code>-f</code> | <code>--forwardable</code>] [<code>-F</code> | <code>--no-forwardable</code>] [<code>-t</code> <var>keytabname</var> | <code>--keytab=</code><var>keytabname</var>] [<code>-l</code> <var>time</var> | <code>--lifetime=</code><var>time</var>] [<code>-p</code> | <code>--proxiable</code>] [<code>-R</code> | <code>--renew</code>] [<code>--renewable</code>] [<code>-r</code> <var>time</var> | <code>--renewable-life=</code><var>time</var>] [<code>-S</code> <var>principal</var> | <code>--server=</code><var>principal</var>] [<code>-s</code> <var>time</var> | <code>--start-time=</code><var>time</var>] [<code>-k</code> | <code>--use-keytab</code>] [<code>-v</code> | <code>--validate</code>] [<code>-e</code> <var>enctypes</var> | <code>--enctypes=</code><var>enctypes</var>] [<code>-a</code> <var>addresses</var> | <code>--extra-addresses=</code><var>addresses</var>] [<code>--password-file=</code><var>filename</var>] [<code>--fcache-version=</code><var>version-number</var>] [<code>-A</code> | <code>--no-addresses</code>] [<code>-n</code> | <code>--anonymous</code>] [<code>--enterprise</code>] [<code>--version</code>] [<code>--help</code>] [<var>principal</var> [<var>command</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kinit</code> is used to authenticate to the Kerberos server as <var>principal</var>, or if none is given, a system generated default (typically your login name at the default realm), and acquire a ticket granting ticket that can later be used to obtain tickets for other services.</p>
<p>Supported options:</p>
<dl> 
<dt><code>-c</code> <var>cachename</var> <code>--cache=</code><var>cachename</var></dt> 
<dd>The credentials cache to put the acquired ticket in, if other than default.</dd> 
<dt><code>-f</code> <code>--forwardable</code></dt> 
<dd>Obtain a ticket than can be forwarded to another host.</dd> 
<dt><code>-F</code> <code>--no-forwardable</code></dt> 
<dd>Do not obtain a forwardable ticket.</dd> 
<dt><code>-t</code> <var>keytabname</var>, <code>--keytab=</code><var>keytabname</var></dt> 
<dd>Don't ask for a password, but instead get the key from the specified keytab.</dd> 
<dt><code>-l</code> <var>time</var>, <code>--lifetime=</code><var>time</var></dt> 
<dd>Specifies the lifetime of the ticket. The argument can either be in seconds, or a more human readable string like ‘1h’.</dd> 
<dt><code>-p</code>, <code>--proxiable</code></dt> 
<dd>Request tickets with the proxiable flag set.</dd> 
<dt><code>-R</code>, <code>--renew</code></dt> 
<dd>Try to renew ticket. The ticket must have the ‘renewable’ flag set, and must not be expired.</dd> 
<dt><code>--renewable</code></dt> 
<dd>The same as <code>--renewable-life</code>, with an infinite time.</dd> 
<dt><code>-r</code> <var>time</var>, <code>--renewable-life=</code><var>time</var></dt> 
<dd>The max renewable ticket life.</dd> 
<dt><code>-S</code> <var>principal</var>, <code>--server=</code><var>principal</var></dt> 
<dd>Get a ticket for a service other than krbtgt/LOCAL.REALM.</dd> 
<dt><code>-s</code> <var>time</var>, <code>--start-time=</code><var>time</var></dt> 
<dd>Obtain a ticket that starts to be valid <var>time</var> (which can really be a generic time specification, like ‘1h’) seconds into the future.</dd> 
<dt><code>-k</code>, <code>--use-keytab</code></dt> 
<dd>The same as <code>--keytab</code>, but with the default keytab name (normally <var>FILE:/etc/krb5.keytab</var>).</dd> 
<dt><code>-v</code>, <code>--validate</code></dt> 
<dd>Try to validate an invalid ticket.</dd> 
<dt><code>-e</code>, <code>--enctypes=</code><var>enctypes</var></dt> 
<dd>Request tickets with this particular enctype.</dd> 
<dt><code>--password-file=</code><var>filename</var></dt> 
<dd>read the password from the first line of <var>filename</var>. If the <var>filename</var> is <var>STDIN</var>, the password will be read from the standard input.</dd> 
<dt><code>--fcache-version=</code><var>version-number</var></dt> 
<dd>Create a credentials cache of version <var>version-number</var>.</dd> 
<dt><code>-a</code>, <code>--extra-addresses=</code><var>enctypes</var></dt> 
<dd>Adds a set of addresses that will, in addition to the systems local addresses, be put in the ticket. This can be useful if all addresses a client can use can't be automatically figured out. One such example is if the client is behind a firewall. Also settable via <code>libdefaults/extra_addresses</code> in <a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a>(5).</dd> 
<dt><code>-A</code>, <code>--no-addresses</code></dt> 
<dd>Request a ticket with no addresses.</dd> 
<dt><code>-n</code>, <code>--anonymous</code></dt> 
<dd>Request an anonymous ticket. With the default (false) setting of the <var>historical_anon_pkinit</var> configuration parameter, if the principal is specified as @REALM, then anonymous PKINIT will be used to acquire an unauthenticated anonymous ticket and both the client name and (with fully RFC-comformant KDCs) realm in the returned ticket will be anonymized. Otherwise, authentication proceeds as normal and the anonymous ticket will have only the client name anonymized. With <var>historical_anon_pkinit</var> set to <code>true</code>, the principal is interpreted as a realm even without an at-sign prefix, and it is not possible to obtain authenticated anonymized tickets.</dd> 
<dt><code>--enterprise</code></dt> 
<dd>Parse principal as a enterprise (KRB5-NT-ENTERPRISE) name. Enterprise names are email like principals that are stored in the name part of the principal, and since there are two @ characters the parser needs to know that the first is not a realm. An example of an enterprise name is “lha@e.kth.se@KTH.SE”, and this option is usually used with canonicalize so that the principal returned from the KDC will typically be the real principal name.</dd> 
<dt><code>--afslog</code></dt> 
<dd>Gets AFS tickets, converts them to version 4 format, and stores them in the kernel. Only useful if you have AFS.</dd>
</dl>
<p>The <var>forwardable</var>, <var>proxiable</var>, <var>ticket_life</var>, and <var>renewable_life</var> options can be set to a default value from the <code>appdefaults</code> section in krb5.conf, see <a href="/docs/linux/man/3-krb5_appdefault/">krb5_appdefault</a>(3).</p>
<p>If a <var>command</var> is given, <code>kinit</code> will set up new credentials caches, and AFS PAG, and then run the given command. When it finishes the credentials will be removed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>KRB5CCNAME</code></dt> 
<dd>Specifies the default credentials cache.</dd> 
<dt><code>KRB5_CONFIG</code></dt> 
<dd>The file name of krb5.conf, the default being /etc/krb5.conf.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kdestroy/">kdestroy</a>(1), <a href="/docs/linux/man/1-klist/">klist</a>(1), <a href="/docs/linux/man/3-krb5_appdefault/">krb5_appdefault</a>(3), <a href="/docs/linux/man/5-krb5-conf/">krb5.conf</a>(5)</p>

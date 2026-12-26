---
title: "slapd-dnssrv(5)"
name: "slapd-dnssrv"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-dnssrv/"
description: "slapd-dnssrv – DNS SRV referral backend to slapd"
---

<p>slapd-dnssrv – DNS SRV referral backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The DNSSRV backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) serves up referrals based upon SRV resource records held in the Domain Name System.</p>
<p>This backend is experimental.</p> <h2>CONFIGURATION</h2>
<p>The DNSSRV backend has no backend nor database specific options. It is configured simply by &quot;database dnssrv&quot; followed a suffix directive, e.g. suffix &quot;&quot;.</p> <h2>ACCESS CONTROL</h2>
<p>The <b>dnssrv</b> backend does not honor all ACL semantics as described in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5). In fact, this backend only implements the <b>search</b> operation when the <b>manageDSAit</b> control (RFC 3296) is used, otherwise for every operation a referral, whenever appropriate, or an error is returned. Currently, there is no means to condition the returning of the referral by means of ACLs; no access control is implemented, except for <b>read (=r)</b> access to the returned entries, which is actually provided by the frontend. Note, however, that the information returned by this backend is collected through the DNS, so it is public by definition.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>&quot;OpenLDAP Root Service - An experimental LDAP referral</b> <b>service&quot;</b> [RFC 3088], <br/> <b>&quot;OpenLDAP LDAP Root Service&quot;</b> &lt;http://www.openldap.org/faq/?file=393)&gt;, <br/> <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8)</p>

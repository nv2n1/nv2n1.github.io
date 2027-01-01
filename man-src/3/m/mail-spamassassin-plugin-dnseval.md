---
title: "Mail::SpamAssassin::Plugin::DNSEval(3)"
name: "mail-spamassassin-plugin-dnseval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-dnseval/"
description: "DNSEVAL – look up URLs against DNS blocklists"
---

<p>DNSEVAL – look up URLs against DNS blocklists</p> <h2>SYNOPSIS</h2>
<pre><code> loadplugin Mail::SpamAssassin::Plugin::DNSEval
 rbl_headers EnvelopeFrom,Reply-To,Disposition-Notification-To
 header     RBL_IP    eval:check_rbl_headers('rbl', 'rbl.example.com.', '127.0.0.2')
 describe   RBL_IP    From address associated with spam domains
 tflags     RBL_IP    net
 reuse      RBL_IP
 Supported extra tflags from SpamAssassin 3.4.3:
  domains_only - only non-IP-address "host" components are queried
  ips_only - only IP addresses as the "host" component will be queried</code></pre><h2>DESCRIPTION</h2>
<p>The DNSEval plugin queries dns to see if a domain or an ip address present on one of email's headers is on a particular rbl.</p>
<p>Any host or its domain part matching uridnsbl_skip_domains is ignored by default.</p> <h2>USER PREFERENCES</h2>
<p>The following options can be used in both site-wide (&quot;local.cf&quot;) and user-specific (&quot;user_prefs&quot;) configuration files to customize how SpamAssassin handles incoming email messages.</p>
<dl> 
<dt>rbl_headers</dt> 
<dd> <pre> This option tells SpamAssassin in which headers to check for content
 used to query the specified rbl.
 If on the headers content there is an email address, an ip address
 or a domain name, it will be checked on the specified rbl.
 The configuration option can be overridden by passing an headers list as
 last parameter to check_rbl_headers.
 The default headers checked are:
    </pre> </dd>
</dl>
<ul> <li>EnvelopeFrom</li> <li>Reply-To</li> <li>Disposition-Notification-To</li> <li>X-WebmailclientIP</li> <li>X-Source-IP</li>
</ul>
<dl> 
<dt>check_rbl_from_domain</dt> 
<dd>This checks all the from addrs domain names as an alternate to check_rbl_from_host. As of v3.4.1, it has been improved to include a subtest for a specific octet.</dd> 
<dt>check_rbl_ns_from</dt> 
<dd>This checks the dns server of the from addrs domain name. It is possible to include a subtest for a specific octet.</dd> 
<dt>check_rbl_rcvd</dt> 
<dd>This checks all received headers domains or ip addresses against a specific rbl. It is possible to include a subtest for a specific octet.</dd>
</dl>

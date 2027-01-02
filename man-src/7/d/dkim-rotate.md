---
title: "dkim-rotate(7)"
name: "dkim-rotate"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dkim-rotate/"
description: "dkim-rotate – Principles of Operation"
---

<p>dkim-rotate – Principles of Operation</p> <h2>INTRODUCTION</h2>
<p>dkim-rotate is a tool for managing DKIM (email antispam) keys in a manner that avoids unnecessarily making emails nonrepudiable.</p> <h3>Problem statement</h3>
<p>Using a static or nearly-static DKIM signing key enables anyone who obtains a copy of an email to verify its authenticity.</p>
<p>This can be used to verify the authenticity of data from a data breach, for example. This is not a desirable property, from the point of view of an email system’s users, and wasn’t an intended consequence of DKIM’s antispam function.</p>
<p>For fuller discussion of the nonrepudiability problem with DKIM, see the blog post <i>Ok Google: please publish your DKIM secret keys</i>, referenced in the SEE ALSO section.</p> <h3>Solution - function of dkim-rotate</h3>
<p>We periodically generate a new key. We deadvertise old keys (removing them from the set advertised in the DNS), We publish the private halves of old keys.</p>
<p>The overall result is that because old emails are forgeable (by anyone, since the private key has been published), emails become no longer nonrepudiable.</p>
<p>We add appropriate warnings, and alter the DNS, to alert naive verifiers to the situation.</p> <h3>Output and state files</h3>
<p>dkim-rotate will maintain and update the following output files and directories:</p>
<dl> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/zone</dt> 
<dd>Zonefile in standard master file syntax. Created by taking the config file, editing the serial number before ;!SERIAL, and appending TXT RR definitions. The appended RRs have single-character alphabetic labels, the selectors. See dkim-rotate(5).</dd> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/priv/<i>keyname</i>.pem</dt> 
<dd>Private key for use by the MTA. See MTA CONFIGURATION.</dd> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/exim</dt> 
<dd>File in format suitable for Exim ${lsearch }. See MTA CONFIGURATION.</dd> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/pub/</dt> 
<dd>Directory where private keys are published (deliberately leaked). See KEY PUBLICATION.</dd> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/state</dt> 
<dd>Principal state file.</dd> 
<dt>/var/lib/dkim-rotate/<i>instance</i>/...</dt> 
<dd>Other state and temporary files are stored here.</dd>
</dl>
<p>(Each dkim-rotate <i>instance</i> is completely separate; they do not share state, or configuration.)</p> <h2>SELECTORS</h2>
<p>dkim-rotate maintains a collection of DKIM keys. The (currently advertised) keys each have a “selector”, dkim-rotate uses a small fixed set of selectors, in rotation. Each selector is an (ASCII lowercase) letter, so dkim-rotate supports use of up to 26 selectors. The default is 12.</p> <h3>Current keys - selectors</h3>
<p>A DKIM signature found in an email indicates where to find the key. It includes a “selector”, which is a set of DNS labels to be prepended to the base DKIM domain for the mail domain which originated the email and by whose authority the message is being signed.</p>
<p>A selector can be reused as soon as the key which was previously using that selector should longer be advertised. When creating keys, dkim-rotate will automatically choose a suitable available selector.</p>
<p>The selector in DKIM terms is (usually) the dkim-rotate selector plus a fixed label indicating the signing authority (ie, the dkim-rotate instance). dkim-rotate itself does not know the actual DKIM selectors; the suffix is added in the MTA and DNS configurations.</p> <h3>DNS selector advertisement</h3>
<p>dkim-rotate outputs a DNS zonefile, complete with serial number, as /var/lib/dkim-rotate/<i>instance</i>/zone.</p>
<p>Usually, this will be published directly by a nameserver, as a dedicated DNS zone, not used for other purposes. This allows the management of the mail domains’ zones to be separated from the DKIM system.</p>
<p>Let us imagine that the dkim-rotate output zone is dkim-rotate.example.net. Within that zone, dkim-rotate will create DKIM TXT records, which look like this in the output zone file:</p>
<dl> 
 
<dd> <pre>k IN TXT &quot;v=DKIM1; h=sha256; s=email; n=...; p=...&quot;
    </pre> </dd>
</dl>
<p>This implies the following RRset:</p>
<dl> 
 
<dd> <pre>k.dkim-rotate.example.net. IN TXT &quot;v=DKIM1; ...&quot;
    </pre> </dd>
</dl>
<p>A mail domain (let us imagine, example.com), which wishes to indicate that this system is authorised to make DKIM signatures, will use a set of CNAMEs to delegate that authority:</p>
<dl> 
 
<dd> <pre>$ORIGIN example.com.
a.example-net._domainkey     CNAME   a.dkim-rotate.example.net.
b.example-net._domainkey     CNAME   b.dkim-rotate.example.net.
c.example-net._domainkey     CNAME   c.dkim-rotate.example.net.
d.example-net._domainkey     CNAME   d.dkim-rotate.example.net.
e.example-net._domainkey     CNAME   e.dkim-rotate.example.net.
f.example-net._domainkey     CNAME   f.dkim-rotate.example.net.
g.example-net._domainkey     CNAME   g.dkim-rotate.example.net.
h.example-net._domainkey     CNAME   h.dkim-rotate.example.net.
i.example-net._domainkey     CNAME   i.dkim-rotate.example.net.
j.example-net._domainkey     CNAME   j.dkim-rotate.example.net.
k.example-net._domainkey     CNAME   k.dkim-rotate.example.net.
l.example-net._domainkey     CNAME   l.dkim-rotate.example.net.
    </pre> </dd>
</dl>
<p>So, overall, we have something like this:</p>
<dl> 
 
<dd> <pre>example.com.                           MX      mx0.example.com.
k.example-net._domainkey.example.com.  CNAME   k.dkim-rotate.example.net.
k.dkim-rotate.example.net.             TXT     &quot;v=DKIM1; ...&quot;
    </pre> </dd>
</dl> <h3>DNS output file and nameserver configuration</h3>
<p>The zonefile is written to /var/lib/dkim-rotate/<i>instance</i>/zone.</p>
<p>After it has been updated, dkim-rotate runs rndc reload (or the configured dns_reload command).</p>
<p>If this all occurs successfully, dkim-rotate assumes that dns_lag later, the new DNS records (and any deletions) are available everywhere.</p>
<p>dkim-rotate does not use DNS Dynamic Update.</p> <h2>MTA CONFIGURATION</h2>
<p>dkim-rotate provides the selector, and the private key, to the MTA.</p>
<p>This is done by writing /var/lib/dkim-rotate/<i>instance</i>/exim. This is in a key-colon-value format, which is convenient for use by Exim’s lsearch lookup facility.</p>
<p>After this file is updated, dkim-rotate runs the configured mta_reload command. This is just true (a no-op) by default (and Exim doesn’t need it).</p> <h3>MTA configuration output format</h3>
<p>The output file is lines of the form:</p>
<dl> 
 
<dd> <pre>key: value
    </pre> </dd>
</dl>
<p>It may also contain #-comment lines. The values are literal text, without any quotes (and therefore cannot contain newlines).</p>
<p>The keys are;</p>
<dl> 
<dt>privkey</dt> 
<dd>The filename of the private key to use. This will be in the form /var/lib/dkim-rotate/<i>instance</i>/priv/<i>hex</i>.pem.</dd> 
<dt>selector</dt> 
<dd>The selector under which the corresponding public key is advertised.</dd> 
<dt>header_note</dt> 
<dd>Some text which it would be useful to put into the email headers. It starts NOTE REGARDING DKIM KEY COMPROMISE.</dd>
</dl> <p>This could be put into a note= or warning= tag in the actual DKIM-Signature header.</p>
<p>If that is not possible (e.g. Exim doesn’t support it) it could be put into DKIM-Signature-Warning, say. It is probably a good idea to arrange that it is itself <i>covered</i> <i>by</i> the signature, to make it more complicated for an adversary to strip it out.</p> <dl> 
<dt>url, readme_url</dt> 
<dd>URLs for the instance’s public WWW directory, the README.txt file, corresponding to this instance.</dd> 
<dt>key_reveal_url</dt> 
<dd>The URL at which the private key will be revealed to the world, after the key has been retired. (Obviously, when this URL appears in the /exim file, the URL is not yet valid.)</dd>
</dl> <h3>Example Exim configuration</h3>
<p>DKIM signing is done with additional options on the smtp transport. The mailserver ought not to be a signing oracle for arbitrary incoming emails which are being relayed (eg via forward files) — only for emails generated locally, or from appropriately authorised places. And we should choose, for the signing domain, the domain which appears in the From: header, and sign only if DKIM is enabled for that domain.</p>
<p>The required config looks something like this:</p>
<dl> 
 
<dd> <pre>smtp:
  driver = smtp
  # ... other options ...
  # lookup fd caching ensures coherence of all of these, see exim 4.94 spec 9.8
  dkim_domain = ${if  and{                                  \
    { match_domain {${domain:$h_from:}} {+dkim_domains} }   \
    { !def:h_dkim-signature: }                              \
    { !def:h_list-id: }                                     \
    { or{                                                   \
         { def:authenticated_id }                           \
         { match_ip {$sender_host_address} {+relay_hosts} } \
 }}                                                         \
 } {${domain:$h_from:}} {} }
  dkim_selector = ${lookup {selector} lsearch {/var/lib/dkim-rotate/example-net/exim} }.example-net
  dkim_private_key = ${lookup {privkey} lsearch {/var/lib/dkim-rotate/example-net/exim} }
  dkim_sign_headers = _DKIM_SIGN_HEADERS : DKIM-Signature-Warning
  headers_add = ${if  and{                                  \
    { match_domain {${domain:$h_from:}} {+dkim_domains} }   \
    { !def:h_dkim-signature: }                              \
    { !def:h_list-id: }                                     \
    { or{                                                   \
         { def:authenticated_id }                           \
         { match_ip {$sender_host_address} {+relay_hosts} } \
 }}                                                         \
 } {DKIM-Signature-Warning: ${lookup {header_note} lsearch {/var/lib/dkim-rotate/example-net/exim} }} }
    </pre> </dd>
</dl> <h3>Example Exim configuration (perl version)</h3>
<p>It is a shame that Exim doesn’t seem to have better and more cooked facilities for controlling dkim signing. The required configuration is quite annoying repetitive.</p>
<p>The following Perl can generate something like the config above:</p>
<dl> 
 
<dd> <pre>sub dkim_lookup { &quot;\${lookup {$_[0]} lsearch {/var/lib/dkim-rotate/example-net/exim} }&quot; }
my $dkim_domain_expr = &quot;\${domain:\$h_from:}&quot;;
my $dkim_condition = &lt;&lt;END;
 and{                                                          \\
    { match_domain {$dkim_domain_expr} {+dkim_domains} }       \\
    { !def:h_dkim-signature: }                                 \\
    { !def:h_list-id: }                                        \\
    { or{                                                      \\
         { def:authenticated_id }                              \\
         { match_ip {\$sender_host_address} {+relay_hosts} }   \\
 }}                                                            \\
END
my $dkim_smtp_options = &lt;&lt;END;
  # lookup fd caching ensures coherence of all of these, see exim 4.94 spec 9.8
  dkim_domain = \${if $dkim_condition } {$dkim_domain_expr} {} }
  dkim_selector = ${\ dkim_lookup('selector')}.example-net
  dkim_private_key = ${\ dkim_lookup('privkey')}
  dkim_sign_headers = _DKIM_SIGN_HEADERS : DKIM-Signature-Warning
  headers_add = \${if $dkim_condition } {DKIM-Signature-Warning: ${\ dkim_lookup('header_note')}} }
END
$dkim_smtp_options =~ s{^(.*\S)\s*\\$}{ sprintf &quot;%-70s\t\\&quot;, $1 }mge;
    </pre> </dd>
</dl> <h2>KEY PUBLICATION</h2>
<p>dkim-rotate publishes secret keys by writing them to a directory /var/lib/dkim-rotate/<i>instance</i>/pub/. This is an ever-growing archive. Nothing ahould be deleted from it.</p>
<p>This directory should be made available via webserver, and the corresponding URL configured via the pub_url config directive.</p>
<p>dkim-rotate will make subdirectories 00 to ff here. These are radix prefix directories which exist both to avoid the creation of a very large single directory of key files, and to make it harder to enumerate the private keys.</p>
<p>In particular, these subdirectories are not globally-readable, although they are globally-executable. The webserver should run without privilege, so that the individual keys can be read, but the directories cannot be listed (and won’t be archived by any crawlers).</p> <h3>README</h3>
<p>dkim-rotate will make a README.txt file in the pub/ directory.</p>
<p>(Currently there is no way to configure the contents of this file.)</p> <h2>KEY LIFECYCLE</h2> <h3>Key statuses and lifecycle</h3>
<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">abbrev</td> <td>meaning</td> <td>time_t (in statefile)</td> <td>selector</td> <td>how many</td> </tr> <tr> <td style="text-align: center;">-1</td> <td>advertised; not yet used</td> <td>first advertised</td> <td>advertised (DNS)</td> <td>0/1</td> </tr> <tr> <td style="text-align: center;">+0</td> <td>signing</td> <td>(first used; not relevant)</td> <td>advertised (DNS)</td> <td>0/1; usually 1</td> </tr> <tr> <td style="text-align: center;">+N..</td> <td>emails percolating</td> <td>last used for signing</td> <td>advertised (DNS)</td> <td>[0 .. sel_limit]</td> </tr> <tr> <td style="text-align: center;">+X..</td> <td>deadvertisment propagating</td> <td>last advertised</td> <td>archival only</td> <td>[0 ..]; usually 0/1</td> </tr> <tr> <td style="text-align: center;">R</td> <td>revealed</td> <td>(not longer in statefile)</td> <td>archival only</td> <td>many</td> </tr>
</table> <h3>Example key lifecycle</h3>
<table> <tr> <td></td> <td>-0200 [0][1]</td> <td>generate and advertise</td> <td></td> </tr> <tr> <td></td> <td></td> <td></td> <td>dns_lag (4h) + 2h slop</td> </tr> <tr> <td></td> <td>+0400</td> <td>start signing</td> <td></td> </tr> <tr> <td></td> <td></td> <td></td> <td>1d key rollover interval</td> </tr> <tr> <td></td> <td>+0400 +1d</td> <td>stop signing</td> <td></td> </tr> <tr> <td></td> <td></td> <td></td> <td>email_lag (3.5d timeout + 4h retry) + 2h slop</td> </tr> <tr> <td></td> <td>-0200 +5d</td> <td>deadvertise</td> <td></td> </tr> <tr> <td></td> <td></td> <td></td> <td>dns_lag (4h) + 2h slop</td> </tr> <tr> <td></td> <td>+0400 +5d</td> <td>reveal</td> <td></td> </tr>
</table>
<p>[0] -0200 means “2200 the previous day”</p>
<p>[1] If a free selector is already available, this might be generated and advertised at +0400 -1d.</p> <h3>Example cron configuration</h3>
<dl> 
 
<dd> <pre>  #mins hrs dom mon dow command
  26 22 * * *       dkim-rotate --minor
  26 4  * * *       dkim-rotate --major
    </pre> </dd>
</dl>
<p>These jobs should be scheduled in a suitable local time (in the timezone of the mail server’s users), because it is good for all mails sent on a particular calendar day to become un-nonrepudiable (and un-deliverable) at once.</p>
<p>To cope nicely with timezone changes the interval between --minor and the main run should be at least dns_lag + 1h + an allowance for processing time etc. The suggested configuration has a 6h interval, which suits the default dns_lag of 4h.</p> <h2>AUTHOR</h2>
<p>Copyright 2022 Ian Jackson and contributors to dkim-rotate.</p>
<p>There is NO WARRANTY.</p>
<p>SPDX-License-Identifier: GPL-3.0-or-later</p> <h2>SEE ALSO</h2>
<dl> 
<dt>dkim-rotate(5)</dt> 
<dd>Configuration file</dd> 
<dt>dkim-rotate(1)</dt> 
<dd>Command line reference</dd> 
<dt>RFC6376</dt> 
<dd>DKIM Signatures</dd> 
<dt><i>Ok Google: please publish your DKIM secret keys</i></dt> 
<dd>article by Matthew Green</dd>
</dl> <p>https://blog.cryptographyengineering.com/2020/11/16/ok-google-please-publish-your-dkim-secret-keys/</p>

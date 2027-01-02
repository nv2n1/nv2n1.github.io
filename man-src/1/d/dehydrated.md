---
title: "dehydrated(1)"
name: "dehydrated"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dehydrated/"
description: "dehydrated – ACME client implemented as a shell-script"
---

<p>dehydrated – ACME client implemented as a shell-script</p> <h2>SYNOPSIS</h2>
<pre><code>dehydrated [command [argument]] [argument [argument]] ...</code></pre><h2>DESCRIPTION</h2>
<p>A client for ACME-based Certificate Authorities, such as LetsEncrypt. It can be used to request and obtain TLS certificates from an ACME-based certificate authority.</p>
<p>Before any certificates can be requested, Dehydrated needs to acquire an account with the Certificate Authorities. Optionally, an email address can be provided. It will be used to e.g. notify about expiring certificates. You will usually need to accept the Terms of Service of the CA. Dehydrated will notify if no account is configured. Run with <b>--register</b> <b>--accept-terms</b> to create a new account.</p>
<p>Next, all domain names must be provided in domains.txt. The format is line based: If the file contains two lines &quot;example.com&quot; and &quot;example.net&quot;, dehydrated will request two certificate, one for &quot;example.com&quot; and the other for &quot;example.net&quot;. A single line containing &quot;example.com example.net&quot; will request a single certificate valid for both &quot;example.net&quot; and &quot;example.com&quot; through the <i>Subject</i> <i>Alternative Name</i> (SAN) field.</p>
<p>For the next step, one way of verifying domain name ownership needs to be configured. Dehydrated implements <i>http-01</i> and <i>dns-01</i> verification.</p>
<p>The <i>http-01</i> verification provides proof of ownership by providing a challenge token. In order to do that, the directory referenced in the <i>WELLKNOWN</i> config variable needs to be exposed at <i>http://{domain}/.well-known/acme-challenge/</i>, where {domain} is every domain name specified in <i>domains.txt</i>. Dehydrated does not provide its own challenge responder, but relies on an existing web server to provide the challenge response. See <i>wellknown.md</i> for configuration examples of popular web servers.</p>
<p>The <i>dns-01</i> verification works by providing a challenge token through DNS. This is especially interesting for hosts that cannot be exposed to the public Internet. Because adding records to DNS zones is oftentimes highly specific to the software or the DNS provider at hand, there are many third party hooks available for dehydrated. See <i>dns-verification.md</i> for hooks for popular DNS servers and DNS hosters.</p>
<p>Finally, the certificates need to be requested and updated on a regular basis. This can happen through a cron job or a timer. Initially, you may enforce this by invoking <i>dehydrated -c</i> manually.</p>
<p>After a successful run, certificates are stored in <i>/etc/dehydrated/certs/{domain}</i>, where {domain} is the domain name in the first column of <i>domains.txt</i>.</p>
 <h2>OPTIONS</h2>
<p><b>Commands</b></p>
<dl> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Print version information</dd> 
<dt><b>--register</b></dt> 
<dd>Register account key</dd> 
<dt><b>--account</b></dt> 
<dd>Update account contact information</dd> 
<dt><b>--cron</b>, <b>-c</b></dt> 
<dd>Sign/renew non-existent/changed/expiring certificates.</dd> 
<dt><b>--signcsr</b>, <b>-s</b> <b><i>path/to/csr.pem</i></b></dt> 
<dd>Sign a given CSR, output CRT on stdout (advanced usage)</dd> 
<dt><b>--revoke</b>, <b>-r</b> <b><i>path/to/cert.pem</i></b></dt> 
<dd>Revoke specified certificate</dd> 
<dt><b>--cleanup</b>, <b>-gc</b></dt> 
<dd>Move unused certificate files to archive directory</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show help text</dd> 
<dt><b>--env</b>, <b>-e</b></dt> 
<dd>Output configuration variables for use in other scripts  </dd>
</dl>
<p><b>Parameters</b></p>
<dl> 
<dt><b>--accept-terms</b></dt> 
<dd>Accept CAs terms of service</dd> 
<dt><b>--full-chain</b>, <b>-fc</b></dt> 
<dd>Print full chain when using <b>--signcsr</b></dd> 
<dt><b>--ipv4</b>, <b>-4</b></dt> 
<dd>Resolve names to IPv4 addresses only</dd> 
<dt><b>--ipv6</b>, <b>-6</b></dt> 
<dd>Resolve names to IPv6 addresses only</dd> 
<dt><b>--domain</b>, <b>-d</b> <b><i>domain.tld</i></b></dt> 
<dd>Use specified domain name(s) instead of domains.txt entry (one certificate!)</dd> 
<dt><b>--keep-going</b>, <b>-g</b></dt> 
<dd>Keep going after encountering an error while creating/renewing multiple certificates in cron mode</dd> 
<dt><b>--force</b>, <b>-x</b></dt> 
<dd>Force certificate renewal even if it is not due to expire within RENEW_DAYS</dd> 
<dt><b>--no-lock</b>, <b>-n</b></dt> 
<dd>Don't use lockfile (potentially dangerous!)</dd> 
<dt><b>--lock-suffix</b> <b><i>example.com</i></b></dt> 
<dd>Suffix lockfile name with a string (useful for use with -d)</dd> 
<dt><b>--ocsp</b></dt> 
<dd>Sets option in CSR indicating OCSP stapling to be mandatory</dd> 
<dt><b>--privkey</b>, <b>-p</b> <b><i>path/to/key.pem</i></b></dt> 
<dd>Use specified private key instead of account key (useful for revocation)</dd> 
<dt><b>--config</b>, <b>-f</b> <b><i>path/to/config</i></b></dt> 
<dd>Use specified config file</dd> 
<dt><b>--hook</b>, <b>-k</b> <b><i>path/to/hook.sh</i></b></dt> 
<dd>Use specified script for hooks</dd> 
<dt><b>--out</b>, <b>-o</b> <b><i>certs/directory</i></b></dt> 
<dd>Output certificates into the specified directory</dd> 
<dt><b>--challenge</b>, <b>-t</b> <b><i>[http-01|dns-01]</i></b></dt> 
<dd>Which challenge should be used? Currently http-01 and dns-01 are supported</dd> 
<dt><b>--algo</b>, <b>-a</b> <b><i>[rsa|prime256v1|secp384r1]</i></b></dt> 
<dd>Which public key algorithm should be used? Supported: rsa, prime256v1 and secp384r1</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The program exits 0 if everything was fine, 1 if an error occurred.</p> <h2>BUGS</h2>
<p>Please report any bugs that you may encounter at the project web site <a href="https://github.com/dehydrated-io/dehydrated/issues">https://github.com/dehydrated-io/dehydrated/issues</a>.</p> <h2>AUTHOR</h2>
<p>Dehydrated was written by Lukas Schauer. This man page was contributed by Daniel Molkentin.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2015-2018 by Lukas Schauer and the respective contributors. Provided under the MIT License. See the LICENSE file that accompanies the distribution for licensing information.</p> <h2>SEE ALSO</h2>
<p>Full documentation along with configuration examples are provided in the <i>docs</i> directory of the distribution, or at <a href="https://github.com/dehydrated-io/dehydrated/tree/master/docs">https://github.com/dehydrated-io/dehydrated/tree/master/docs</a>.</p>

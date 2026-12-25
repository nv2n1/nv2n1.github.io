---
title: "ipsec-showhostkey(8)"
name: "ipsec-showhostkey"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-showhostkey/"
description: "ipsec-showhostkey – show host's authentication key"
---

<p>ipsec-showhostkey – show host's authentication key</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec showhostkey [--verbose]
    {--version | --list | --dump | --left | --right | --ipseckey | --pem}
  
  [--ckaid ckaid | --rsaid rsaid]
  
  [--gateway gateway] [--precedence precedence]
  
  [--nssdir nssdir] [--password password]</code></pre><h2>DESCRIPTION</h2>
<p><i>Showhostkey</i> outputs (on standard output) a public key suitable for this host, in the format specified, using the host key information stored in the NSS database.</p>
<p>In general, since only the super-user can access the NSS database, only the super-user can display the public key information.</p> <h3>Common Options</h3>
<p><b>--version</b></p>
<p>Print the libreswan version, then exit.</p>
<p><b>--verbose</b></p>
<p>Increase the verbosity.</p>
<p><b>--nssdir </b><b></b><i>nssdir</i></p>
<p>Specify the libreswan directory that contains the NSS database (default /var/lib/ipsec/nss).</p>
<p><b>--password </b><b></b><i>password</i></p>
<p>Specify the password to use when accessing the NSS database (default contained in /etc/ipsec.d/nsspassword).</p> <h3>List Options</h3>
<p><b>--list</b></p>
<p>List the private keys.</p>
<p><b>--dump</b></p>
<p>List, with more details, the private keys.</p> <h3>Public Key Options</h3>
<p><b>--ckaid </b><b></b><i>ckaid</i></p>
<p>Select the public key to display using the NSS ckaid.</p>
<p><b>--rsaid </b><b></b><i>rsaid</i></p>
<p>Select the public key to display using the RSA key ID.</p>
<p><b>--pem</b></p>
<p>Print the selected public key in PEM encoded ASN.1 format.</p>
<p><b>--left</b>, <b>--right</b></p>
<p>Print the selected public key in <b>ipsec.conf</b>(5) format, as a <i>leftrsasigkey</i> or <i>rightrsasigkey</i> parameter respectively. For example, <b>--left</b> might give (with the key data trimmed down for clarity):</p>
<p>leftrsasigkey=0sAQOF8tZ2...+buFuFn/</p> <p><b>--ipseckey</b></p>
<p>Print the selected public key in a format suitable for use as opportunistic-encryption DNS IPSECKEY record format (RFC 4025). A gateway can be specified with the <b>--gateway</b>, which currently supports IPv4 and IPv6 addresses. For the host name, the value returned by <i>gethostname</i> is used, with a <i>.</i> appended.</p><p>For example, <b>--ipseckey --gateway 10.11.12.13</b> might give (with the key data trimmed for clarity):</p>

<p>IN IPSECKEY 10 1 2 10.11.12.13 AQOF8tZ2...+buFuFn/&quot;</p> <p><b>--gateway </b><b></b><i>gateway</i></p>
<p>For <b>--ipseckey</b>, specify the <i>gateway</i> to display with the DNS IPSECKEY record.</p>
<p><b>--precedence </b><b></b><i>precedence</i></p>
<p>For <b>--ipseckey</b>, specify the <i>precedence</i> to display with the DNS IPSECKEY record.</p> <h2>DIAGNOSTICS</h2>
<p>A complaint about “no pubkey line found” indicates that the host has a key but it was generated with an old version of FreeS/WAN and does not contain the information that <i>showhostkey</i> needs.</p> <h2>FILES</h2>
<p>/var/lib/ipsec/nss, /etc/ipsec.d/nsspassword</p> <h2>SEE ALSO</h2>
<p><b>ipsec.conf</b>(5), <b>ipsec-rsasigkey</b>(8), <b><a href="/docs/linux/man/8-ipsec-newhostkey/">ipsec-newhostkey</a></b>(8)</p> <h2>HISTORY</h2>
<p>Written for the Linux FreeS/WAN project &lt;<b>https://www.freeswan.org</b>&gt; by Henry Spencer. Updated by Paul Wouters for the IPSECKEY format.</p> <h2>BUGS</h2>
<p>Arguably, rather than just reporting the no-IN-KEY-line-found problem, <b>showhostkey</b> should be smart enough to run the existing key through <i>rsasigkey</i> with the <b>--oldkey</b> option, to generate a suitable output line.</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>

---
title: "unbound-anchor(8)"
name: "unbound-anchor"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unbound-anchor/"
description: "unbound-anchor – Unbound 1.25.1 anchor utility."
---

<p>unbound-anchor – Unbound 1.25.1 anchor utility.</p> <h2>SYNOPSIS</h2>
<pre><code>unbound-anchor [opts]</code></pre><h2>DESCRIPTION</h2>
<p><b>unbound-anchor</b> performs setup or update of the root trust anchor for DNSSEC validation. The program fetches the trust anchor with the method from <i>RFC 7958</i> when regular <i>RFC 5011</i> update fails to bring it up to date. It can be run from the commandline, or run as part of startup scripts before you start the <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i> DNS server.</p>
<p>Note that if you want to use <i>RFC 5011</i> with Unbound (i.e., the <i>auto-trust-anchor-file</i> option) so that trust anchor information is automatically tracked by Unbound during operation, the user that Unbound runs under (by default 'unbound') must have write permissions to the file and the directory the file lives in (for creating temporary files). In this case you would probably want to run this program as the designated Unbound user.</p>
<p>Suggested usage:</p> 
<pre># in the init scripts.
# provide or update the root anchor (if necessary)
unbound-anchor -a &quot;/usr/share/dns/root.key&quot;
# Please note usage of this root anchor is at your own risk
# and under the terms of our LICENSE (see source).
#
# start validating resolver
# the unbound.conf contains:
# auto-trust-anchor-file: &quot;/usr/share/dns/root.key&quot;
unbound -c unbound.conf
</pre>
<p>This tool provides builtin default contents for the root anchor and root update certificate files.</p>
<p>It tests if the root anchor file works, and if not, and an update is possible, attempts to update the root anchor using the root update certificate. It performs a https fetch of <i>root-anchors.xml</i> and checks the results (<i>RFC 7958</i>); if all checks are successful, it updates the root anchor file. Otherwise the root anchor file is unchanged. It performs <i>RFC 5011</i> tracking if the DNSSEC information available via the DNS makes that possible.</p>
<p>It does not perform an update if the certificate is expired, if the network is down or other errors occur.</p>
<p>The available options are:</p> <dl> 
<dt><b>-a &lt;file&gt;</b></dt> 
<dd>The root anchor key file, that is read in and written out. Default is <b>/usr/share/dns/root.key</b>. If the file does not exist, or is empty, a builtin root key is written to it.</dd>
</dl><dl> 
<dt><b>-c &lt;file&gt;</b></dt> 
<dd>The root update certificate file, that is read in. Default is <b>/etc/unbound/icannbundle.pem</b>. If the file does not exist, or is empty, a builtin certificate is used.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>List the builtin root key and builtin root update certificate on stdout.</dd>
</dl><dl> 
<dt><b>-u &lt;name&gt;</b></dt> 
<dd>The server name, it connects to <b>https://name</b>. Specify without <b>https://</b> prefix. The default is <b>&quot;data.iana.org&quot;</b>. It connects to the port specified with <i>-P</i>. You can pass an IPv4 address or IPv6 address (no brackets) if you want.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Do not use SNI for the HTTPS connection. Default is to use SNI.</dd>
</dl><dl> 
<dt><b>-b &lt;address&gt;</b></dt> 
<dd>The source address to bind to for domain resolution and contacting the server on https. May be either an IPv4 address or IPv6 address (no brackets).</dd>
</dl><dl> 
<dt><b>-x &lt;path&gt;</b></dt> 
<dd>The pathname to the root-anchors.xml file on the server. (forms URL with <i>-u</i>). The default is <b>/root-anchors/root-anchors.xml</b>.</dd>
</dl><dl> 
<dt><b>-s &lt;path&gt;</b></dt> 
<dd>The pathname to the root-anchors.p7s file on the server. (forms URL with <i>-u</i>). The default is <b>/root-anchors/root-anchors.p7s</b>. This file has to be a PKCS7 signature over the xml file, using the pem file (<i>-c</i>) as trust anchor.</dd>
</dl><dl> 
<dt><b>-n &lt;name&gt;</b></dt> 
<dd>The emailAddress for the Subject of the signer's certificate from the p7s signature file. Only signatures from this name are allowed. The default is <b>dnssec@iana.org</b>. If you pass <b>&quot;&quot;</b> then the emailAddress is not checked.</dd>
</dl><dl> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 for domain resolution and contacting the server on https. Default is to use IPv4 and IPv6 where appropriate.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 for domain resolution and contacting the server on https. Default is to use IPv4 and IPv6 where appropriate.</dd>
</dl><dl> 
<dt><b>-f &lt;resolv.conf&gt;</b></dt> 
<dd>Use the given resolv.conf file. Not enabled by default, but you could try to pass <b>/etc/resolv.conf</b> on some systems. It contains the IP addresses of the recursive nameservers to use. However, since this tool could be used to bootstrap that very recursive nameserver, it would not be useful (since that server is not up yet, since we are bootstrapping it). It could be useful in a situation where you know an upstream cache is deployed (and running) and in captive portal situations.</dd>
</dl><dl> 
<dt><b>-r &lt;root.hints&gt;</b></dt> 
<dd>Use the given root.hints file (same syntax as the BIND and Unbound root hints file) to bootstrap domain resolution. By default a list of builtin root hints is used. unbound-anchor goes to the network itself for these roots, to resolve the server (<i>-u</i> option) and to check the root DNSKEY records. It does so, because the tool when used for bootstrapping the recursive resolver, cannot use that recursive resolver itself because it is bootstrapping that server.</dd>
</dl><dl> 
<dt><b>-R</b></dt> 
<dd>Allow fallback from <i>-f</i> <b>&lt;resolv.conf&gt;</b> file to direct root servers query. It allows you to prefer local resolvers, but fallback automatically to direct root query if they do not respond or do not support DNSSEC.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>More verbose. Once prints informational messages, multiple times may enable large debug amounts (such as full certificates or byte-dumps of downloaded files). By default it prints almost nothing. It also prints nothing on errors by default; in that case the original root anchor file is simply left undisturbed, so that a recursive server can start right after it.</dd>
</dl><dl> 
<dt><b>-C &lt;unbound.conf&gt;</b></dt> 
<dd>Debug option to read <b>&lt;unbound.conf&gt;</b> into the resolver process used.</dd>
</dl><dl> 
<dt><b>-P &lt;port&gt;</b></dt> 
<dd>Set the port number to use for the https connection. The default is 443.</dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>Debug option to force update of the root anchor through downloading the xml file and verifying it with the certificate. By default it first tries to update by contacting the DNS, which uses much less bandwidth, is much faster (200 msec not 2 sec), and is nicer to the deployed infrastructure. With this option, it still attempts to do so (and may verbosely tell you), but then ignores the result and goes on to use the xml fallback method.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>Show the version and commandline option help.</dd>
</dl><h2>EXIT CODE</h2>
<p>This tool exits with value 1 if the root anchor was updated using the certificate or if the builtin root-anchor was used. It exits with code 0 if no update was necessary, if the update was possible with <i>RFC 5011</i> tracking, or if an error occurred.</p>
<p>You can check the exit value in this manner:</p> 
<pre>unbound-anchor -a &quot;root.key&quot; || logger &quot;Please check root.key&quot;
</pre>
<p>Or something more suitable for your operational environment.</p> <h2>TRUST</h2>
<p>The root keys and update certificate included in this tool are provided for convenience and under the terms of our license (see the LICENSE file in the source distribution or <i>https://github.com/NLnetLabs/unbound/blob/master/LICENSE</i> and might be stale or not suitable to your purpose.</p>
<p>By running <i>unbound-anchor -l</i> the keys and certificate that are configured in the code are printed for your convenience.</p>
<p>The built-in configuration can be overridden by providing a root-cert file and a rootkey file.</p> <h2>FILES</h2> <dl> 
<dt><b>/usr/share/dns/root.key</b></dt> 
<dd>The root anchor file, updated with 5011 tracking, and read and written to. The file is created if it does not exist.</dd> 
<dt><b>/etc/unbound/icannbundle.pem</b></dt> 
<dd>The trusted self-signed certificate that is used to verify the downloaded DNSSEC root trust anchor. You can update it by fetching it from <i>https://data.iana.org/root-anchors/icannbundle.pem</i> (and validate it). If the file does not exist or is empty, a builtin version is used.</dd> 
<dt><b><i>https://data.iana.org/root-anchors/root-anchors.xml</i></b></dt> 
<dd>Source for the root key information.</dd> 
<dt><b><i>https://data.iana.org/root-anchors/root-anchors.p7s</i></b></dt> 
<dd>Signature on the root key information.</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-unbound-conf/">unbound.conf</a>(5)</i>, <i><a href="/docs/linux/man/8-unbound/">unbound</a>(8)</i>.</p> <h2>AUTHOR</h2>
<p>Unbound developers are mentioned in the CREDITS file in the distribution.</p> <h2>COPYRIGHT</h2>
<p>1999-2026, NLnet Labs</p>

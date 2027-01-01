---
title: "tcllib_dns(3)"
name: "tcllib_dns"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_dns/"
description: "dns – Tcl Domain Name Service Client"
---

<p>dns – Tcl Domain Name Service Client</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require dns ?1.6.1?</p><p>::dns::resolve query ?options?</p><p>::dns::configure ?options?</p><p>::dns::name token</p><p>::dns::address token</p><p>::dns::cname token</p><p>::dns::result token</p><p>::dns::status token</p><p>::dns::error token</p><p>::dns::reset token</p><p>::dns::wait token</p><p>::dns::cleanup token</p><p>::dns::nameservers</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The dns package provides a Tcl only Domain Name Service client. You should refer to (1) and (2) for information about the DNS protocol or read <a href="/docs/linux/man/3-resolver/">resolver</a>(3) to find out how the C library resolves domain names. The intention of this package is to insulate Tcl scripts from problems with using the system library resolver for slow name servers. It may or may not be of practical use. Internet name resolution is a complex business and DNS is only one part of the resolver. You may find you are supposed to be using hosts files, NIS or WINS to name a few other systems. This package is not a substitute for the C library resolver - it does however implement name resolution over DNS. The package also extends the package <b>uri</b> to support DNS URIs (4) of the form <i>dns:what.host.com</i> or <i>dns://my.nameserver/what.host.com</i>. The <b>dns::resolve</b> command can handle DNS URIs or simple domain names as a query.</p>
<p><i>Note:</i> The package defaults to using DNS over TCP connections. If you wish to use UDP you will need to have the <b>tcludp</b> package installed and have a version that correctly handles binary data (&gt; 1.0.4). This is available at <i>http://tcludp.sourceforge.net/</i>. If the <b>udp</b> package is present then UDP will be used by default.</p>
<p><i>Note:</i> The package supports DNS over TLS (RFC 7858) for enhanced privacy of DNS queries. Using this feature requires the TLS package.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::dns::resolve</b> <i>query</i> ?<i>options</i>?</dt> 
<dd>Resolve a domain name using the <i>DNS</i> protocol. <i>query</i> is the domain name to be lookup up. This should be either a fully qualified domain name or a DNS URI.</dd>
</dl> <dl> 
<dt><b>-nameserver</b> <i>hostname</i> or <b>-server</b> <i>hostname</i></dt> 
<dd>Specify an alternative name server for this request.</dd> 
<dt><b>-protocol</b> <i>tcp|udp</i></dt> 
<dd>Specify the network protocol to use for this request. Can be one of <i>tcp</i> or <i>udp</i>.</dd> 
<dt><b>-port</b> <i>portnum</i></dt> 
<dd>Specify an alternative port.</dd> 
<dt><b>-search</b> <i>domainlist</i></dt> 
 
<dt><b>-timeout</b> <i>milliseconds</i></dt> 
<dd>Override the default timeout.</dd> 
<dt><b>-type</b> <i>TYPE</i></dt> 
<dd>Specify the type of DNS record you are interested in. Valid values are A, NS, MD, MF, CNAME, SOA, MB, MG, MR, NULL, WKS, PTR, HINFO, MINFO, MX, TXT, SPF, SRV, AAAA, AXFR, MAILB, MAILA and *. See RFC1035 for details about the return values. See <i>http://spf.pobox.com/</i> about SPF. See (3) about AAAA records and RFC2782 for details of SRV records.</dd> 
<dt><b>-class</b> <i>CLASS</i></dt> 
<dd>Specify the class of domain name. This is usually IN but may be one of IN for internet domain names, CS, CH, HS or * for any class.</dd> 
<dt><b>-recurse</b> <i>boolean</i></dt> 
<dd>Set to <i>false</i> if you do not want the name server to recursively act upon your request. Normally set to <i>true</i>.</dd> 
<dt><b>-command</b> <i>procname</i></dt> 
<dd>Set a procedure to be called upon request completion. The procedure will be passed the token as its only argument.</dd> 
<dt><b>-usetls</b> <i>boolean</i></dt> 
<dd>Set the <i>true</i> to use DNS over TLS. This will force the use of TCP and change the default port to 853. Certificate validation is required so a source of trusted certificate authority certificates must be provided using <i>-cafile</i> or <i>-cadir</i>.</dd> 
<dt><b>-cafile</b> <i>filepath</i></dt> 
<dd>Specify a file containing a collection of trusted certificate authority certficates. See the <b>update-ca-certificates</b> command manual page for details or the <b>-CAfile</b> option help from <b>openssl</b>.</dd> 
<dt><b>-cadir</b> <i>dirpath</i></dt> 
<dd>Specify a directory containing trusted certificate authority certificates. This must be provided if <b>-cafile</b> is not specified for certificate validation to work when <b>-usetls</b> is enabled. See the <b>openssl</b> documentation for the required structure of this directory.</dd>
</dl> 
<dl> 
<dt><b>::dns::configure</b> ?<i>options</i>?</dt> 
<dd>The <b>::dns::configure</b> command is used to setup the dns package. The server to query, the protocol and domain search path are all set via this command. If no arguments are provided then a list of all the current settings is returned. If only one argument then it must the the name of an option and the value for that option is returned.</dd>
</dl> <dl> 
<dt><b>-nameserver</b> <i>hostname</i></dt> 
<dd>Set the default name server to be used by all queries. The default is <i>localhost</i>.</dd> 
<dt><b>-protocol</b> <i>tcp|udp</i></dt> 
<dd>Set the default network protocol to be used. Default is <i>tcp</i>.</dd> 
<dt><b>-port</b> <i>portnum</i></dt> 
<dd>Set the default port to use on the name server. The default is 53.</dd> 
<dt><b>-search</b> <i>domainlist</i></dt> 
<dd>Set the domain search list. This is currently not used.</dd> 
<dt><b>-timeout</b> <i>milliseconds</i></dt> 
<dd>Set the default timeout value for DNS lookups. Default is 30 seconds.</dd> 
<dt><b>-loglevel</b> <i>level</i></dt> 
<dd>Set the log level used for emitting diagnostic messages from this package. The default is <i>warn</i>. See the <b>log</b> package for details of the available levels.</dd> 
<dt><b>-cafile</b> <i>filepath</i></dt> 
<dd>Set the default file path to be used for the <b>-cafile</b> option to <b>dns::resolve</b>.</dd> 
<dt><b>-cadir</b> <i>dirpath</i></dt> 
<dd>Set the default directory path to be used for the <b>-cadir</b> option to <b>dns::resolve</b>.</dd>
</dl> 
<dl> 
<dt><b>::dns::name</b> <i>token</i></dt> 
<dd>Returns a list of all domain names returned as an answer to your query.  </dd> 
<dt><b>::dns::address</b> <i>token</i></dt> 
<dd>Returns a list of the address records that match your query.  </dd> 
<dt><b>::dns::cname</b> <i>token</i></dt> 
<dd>Returns a list of canonical names (usually just one) matching your query.  </dd> 
<dt><b>::dns::result</b> <i>token</i></dt> 
<dd>Returns a list of all the decoded answer records provided for your query. This permits you to extract the result for more unusual query types.  </dd> 
<dt><b>::dns::status</b> <i>token</i></dt> 
<dd>Returns the status flag. For a successfully completed query this will be <i>ok</i>. May be <i>error</i> or <i>timeout</i> or <i>eof</i>. See also <b>::dns::error</b>  </dd> 
<dt><b>::dns::error</b> <i>token</i></dt> 
<dd>Returns the error message provided for requests whose status is <i>error</i>. If there is no error message then an empty string is returned.  </dd> 
<dt><b>::dns::reset</b> <i>token</i></dt> 
<dd>Reset or cancel a DNS query.  </dd> 
<dt><b>::dns::wait</b> <i>token</i></dt> 
<dd>Wait for a DNS query to complete and return the status upon completion.  </dd> 
<dt><b>::dns::cleanup</b> <i>token</i></dt> 
<dd>Remove all state variables associated with the request.  </dd> 
<dt><b>::dns::nameservers</b></dt> 
<dd>Attempts to return a list of the nameservers currently configured for the users system. On a unix machine this parses the /etc/resolv.conf file for nameservers (if it exists) and on Windows systems we examine certain parts of the registry. If no nameserver can be found then the loopback address (127.0.0.1) is used as a default.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% set tok [dns::resolve www.tcl.tk]
::dns::1
% dns::status $tok
ok
% dns::address $tok
199.175.6.239
% dns::name $tok
www.tcl.tk
% dns::cleanup $tok
</pre> <p>Using DNS URIs as queries:</p> <pre>% set tok [dns::resolve &quot;dns:tcl.tk;type=MX&quot;]
% set tok [dns::resolve &quot;dns://l.root-servers.net/www.tcl.tk&quot;]
</pre> <p>Reverse address lookup:</p> <pre>% set tok [dns::resolve 127.0.0.1]
::dns::1
% dns::name $tok
localhost
% dns::cleanup $tok
</pre> <p>Using DNS over TLS (RFC 7858):</p> <pre>% set tok [dns::resolve www.tcl.tk -nameserver dns-tls.bitwiseshift.net  -usetls 1 -cafile /etc/ssl/certs/ca-certificates.crt]
::dns::12
% dns::wait $tok
ok
% dns::address $tok
104.25.119.118 104.25.120.118
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Mockapetris, P., &quot;Domain Names - Concepts and Facilities&quot;, RFC 1034, November 1987. (<i>http://www.ietf.org/rfc/rfc1034.txt</i>)</dd> 
<dt>[2]</dt> 
<dd>Mockapetris, P., &quot;Domain Names - Implementation and Specification&quot;, RFC 1035, November 1087. (<i>http://www.ietf.org/rfc/rfc1035.txt</i>)</dd> 
<dt>[3]</dt> 
<dd>Thompson, S. and Huitema, C., &quot;DNS Extensions to support IP version 6&quot;, RFC 1886, December 1995. (<i>http://www.ietf.org/rfc/rfc1886.txt</i>)</dd> 
<dt>[4]</dt> 
<dd>Josefsson, S., &quot;Domain Name System Uniform Resource Identifiers&quot;, Internet-Draft, October 2003, (<i>http://www.ietf.org/internet-drafts/draft-josefsson-dns-url-09.txt</i>)</dd> 
<dt>[5]</dt> 
<dd>Gulbrandsen, A., Vixie, P. and Esibov, L., &quot;A DNS RR for specifying the location of services (DNS SRV)&quot;, RFC 2782, February 2000, (<i>http://www.ietf.org/rfc/rfc2782.txt</i>)</dd> 
<dt>[6]</dt> 
<dd>Ohta, M. &quot;Incremental Zone Transfer in DNS&quot;, RFC 1995, August 1996, (<i>http://www.ietf.org/rfc/rfc1995.txt</i>)</dd> 
<dt>[7]</dt> 
<dd>Hu, Z., etc al. &quot;Specification for DNS over Transport Layer Security (TLS)&quot;, RFC 7858, May 2016, (<i>http://www.ietf.org/rfc/rfc7858.txt</i>)</dd>
</dl> <h2>AUTHORS</h2>
<p>Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>dns</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-resolver/">resolver</a>(5)</p> <h2>KEYWORDS</h2>
<p>DNS, domain name service, resolver, rfc 1034, rfc 1035, rfc 1886, rfc 7858</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2002, Pat Thoyts
</pre>

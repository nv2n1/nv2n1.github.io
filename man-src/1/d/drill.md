---

title: "drill(1)"
name: "drill"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drill/"
description: "drill – get (debug) information out of DNS(SEC)"
---

<p>drill – get (debug) information out of DNS(SEC)</p> <h2>SYNOPSIS</h2>
<pre><code>drill [ OPTIONS ] name [ @server ] [ type ] [ class ]</code></pre><h2>DESCRIPTION</h2>
<p><b>drill</b> is a tool designed to get all sorts of information out of the DNS. It is specifically designed to be used with DNSSEC.</p>
<p>The name <b>drill</b> is a pun on <b>dig</b>. With <b>drill</b> you should be able get even more information than with <b>dig</b>.</p>
<p>If no arguments are given class defaults to 'IN' and type to 'A'. The server(s) specified in /etc/resolv.conf are used to query against.</p>

<p><i>name</i> Ask for this name.</p>

<p><i>@server</i> Send to query to this server. If not specified use the nameservers from <i>/etc/resolv.conf</i>.</p>

<p><i>type</i> Ask for this RR type. If type is not given on the command line it defaults to 'A'. Except when doing a reverse lookup when it defaults to 'PTR'.</p>

<p><i>class</i> Use this class when querying.</p>
 <h2>SAMPLE USAGE</h2>
<p><b>drill mx miek.nl</b> Show the MX records of the domain miek.nl</p>

<dl> 
<dt><b>drill -S jelte.nlnetlabs.nl</b></dt> 
<dd>Chase any signatures in the jelte.nlnetlab.nl domain. This option is only available when ldns has been compiled with openssl-support.  </dd> 
<dt><b>drill -TD www.example.com</b></dt> 
<dd>Do a DNSSEC (-D) trace (-T) from the rootservers down to www.example.com. This option only works when ldns has been compiled with openssl support.  </dd> 
<dt><b>drill -s dnskey jelte.nlnetlabs.nl</b></dt> 
<dd>Show the DNSKEY record(s) for jelte.nlnetlabs.nl. For each found DNSKEY record also print the DS record.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Enable DNSSEC in the query. When querying for DNSSEC types (DNSKEY, RRSIG, DS and NSEC) this is <i>not</i> automatically enabled.  </dd> 
<dt><b>-T</b></dt> 
<dd>Trace <i>name</i> from the root down. When using this option the @server arguments is not used.  </dd> 
<dt><b>-S</b></dt> 
<dd>Chase the signature(s) of 'name' to a known key or as high up in the tree as possible.  </dd> 
<dt><b>-I </b><i>IPv4 or IPv6 address</i></dt> 
<dd>Source address to query from. The source address has to be present on an interface of the host running drill.  </dd> 
<dt><b>-V </b><i>level</i></dt> 
<dd>Be more verbose. Set level to 5 to see the actual query that is sent.  </dd> 
<dt><b>-Q</b></dt> 
<dd>Quiet mode, this overrules -V.  </dd> 
<dt><b>-f </b><i>file</i></dt> 
<dd>Read the query from a file. The query must be dumped with -w.  </dd> 
<dt><b>-i </b><i>file</i></dt> 
<dd>read the answer from the file instead from the network. This aids in debugging and can be used to check if a query on disk is valid. If the file contains binary data it is assumed to be a query in network order.  </dd> 
<dt><b>-w </b><i>file</i></dt> 
<dd>Write an answer packet to file.  </dd> 
<dt><b>-q </b><i>file</i></dt> 
<dd>Write the query packet to file.  </dd> 
<dt><b>-v</b></dt> 
<dd>Show drill's version.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show a short help message.  </dd>
</dl> <h3>QUERY OPTIONS</h3>
<dl> 
<dt><b>-4</b></dt> 
<dd>Stay on ip4. Only send queries to ip4 enabled nameservers.  </dd> 
<dt><b>-6</b></dt> 
<dd>Stay on ip6. Only send queries to ip6 enabled nameservers.  </dd> 
<dt><b>-a</b></dt> 
<dd>Use the resolver structure's fallback mechanism if the answer is truncated (TC=1). If a truncated packet is received and this option is set, drill will first send a new query with EDNS0 buffer size 4096. <p>If the EDNS0 buffer size was already set to 512+ bytes, or the above retry also results in a truncated answer, the resolver structure will fall back to TCP.</p>  </dd> 
<dt><b>-b </b><i>size</i></dt> 
<dd>Use size as the buffer size in the EDNS0 pseudo RR.  </dd> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Use file instead of /etc/resolv.conf for nameserver configuration.  </dd> 
<dt><b>-d </b><i>domain</i></dt> 
<dd>When tracing (-T), start from this domain instead of the root.  </dd> 
<dt><b>-t</b></dt> 
<dd>Use TCP/IP when querying a server  </dd> 
<dt><b>-k </b><i>keyfile</i></dt> 
<dd>Use this file to read a (trusted) key from. When this options is given <b>drill</b> tries to validate the current answer with this key. No chasing is done. When <b>drill</b> is doing a secure trace, this key will be used as trust anchor. Can contain a DNSKEY or a DS record. <p>Alternatively, when DNSSEC enabled tracing (<b>-TD</b>) or signature chasing (<b>-S</b>), if <b>-k</b> is not specified, and a default trust anchor (/usr/share/dns/root.key) exists and contains a valid DNSKEY or DS record, it will be used as the trust anchor.</p>  </dd> 
<dt><b>-o </b><i>mnemonic</i></dt> 
<dd>Use this option to set or unset specific header bits. A bit is set by using the bit mnemonic in CAPITAL letters. A bit is unset when the mnemonic is given in lowercase. The following mnemonics are understood by <b>drill</b>: <p> <br/> QR, qr: set, unset QueRy (default: on) <br/> AA, aa: set, unset Authoritative Answer (default: off) <br/> TC, tc: set, unset TrunCated (default: off) <br/> RD, rd: set, unset Recursion Desired (default: on) <br/> CD, cd: set, unset Checking Disabled (default: off) <br/> RA, ra: set, unset Recursion Available (default: off) <br/> AD, ad: set, unset Authenticated Data (default: off)</p> <p>Thus: <b>-o CD</b>, will enable Checking Disabled, which instructs the cache to not validate the answers it gives out.</p>  </dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Use this port instead of the default of 53.  </dd> 
<dt><b>-r </b><i>file</i></dt> 
<dd>When tracing (-T), use file as a root servers hint file.  </dd> 
<dt><b>-s</b></dt> 
<dd>When encountering a DNSKEY print the equivalent DS also.  </dd> 
<dt><b>-u</b></dt> 
<dd>Use UDP when querying a server. This is the default.  </dd> 
<dt><b>-w </b><i>file</i></dt> 
<dd>write the answer to a file. The file will contain a hexadecimal dump of the query. This can be used in conjunction with -f.  </dd> 
<dt><b>-x</b></dt> 
<dd>Do a reverse lookup. The type argument is not used, it is preset to PTR.  </dd> 
<dt><b>-y </b><i>&lt;name:key[:algo]&gt;</i></dt> 
<dd>specify named base64 tsig key, and optional an algorithm (defaults to hmac-md5.sig-alg.reg.int)  </dd> 
<dt><b>-z </b></dt> 
<dd>don't randomize the nameserver list before sending queries.   </dd>
</dl> <h3>EDNS QUERY OPTIONS</h3>
<dl> 
<dt><b>+nsid </b></dt> 
<dd>When set, this EDNS option includes an EDNS name server ID request in the query.    </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if the looked up answer is secure and trusted, or insecure. The exit status is not 0 if the looked up answer is untrusted or bogus, or an error occurred while performing the lookup.</p>
 <h2>FILES</h2>
<dl> 
<dt>/usr/share/dns/root.key</dt> 
<dd>The file from which trusted keys are loaded when no <b>-k</b> option is given.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-unbound-anchor/">unbound-anchor</a>(8)</p>
 <h2>AUTHOR</h2>
<p>Jelte Jansen and Miek Gieben. Both of NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
  <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2008 NLnet Labs. Licensed under the revised BSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dig/">dig</a></b>(1), <i>RFC403{3,4,5}</i>.</p>

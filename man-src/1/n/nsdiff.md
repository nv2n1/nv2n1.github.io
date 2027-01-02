---
title: "nsdiff(1)"
name: "nsdiff"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsdiff/"
description: "nsdiff – create \"nsupdate\" script from DNS zone file differences"
---

<p>nsdiff – create &quot;nsupdate&quot; script from DNS zone file differences</p> <h2>SYNOPSIS</h2>
<pre><code>nsdiff [-hV] [-b address] [-k keyfile] [-y [hmac:]name:key]
[-0|-1] [-q|-v [q][r]] [-cCdD] [-i regex] [-S mode|num]
[-u] [-s server] [-m server] &lt;zone&gt; [old] [new]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nsdiff</b> program examines the <i>old</i> and <i>new</i> versions of a DNS zone, and outputs the differences as a script for use by BIND's <b>nsupdate</b> program. It ignores DNSSEC-related differences, assuming that the name server has sole control over zone keys and signatures.</p>
<p>The input files are typically in standard DNS zone file format. They are passed through BIND's <b>named-compilezone</b> program to convert them to canonical form, so they may also be in BIND's &quot;raw&quot; format and may have <i>.jnl</i> update journals.</p>
<p>If the <i>old</i> file is not specified, <b>nsdiff</b> will use <b>dig</b> to transfer the zone from the server given by the <b>-s</b> option, or if the <b>-s</b> option is missing it will get the server from the zone's SOA MNAME field. If both <i>old</i> and <i>new</i> files are not specified, <b>nsdiff</b> will transfer the new version of the zone from the server given by the <b>-m</b> option.</p>
<p>The SOA serial number has special handling: any difference between the <i>old</i> and <i>new</i> serial numbers is ignored (except in <b>-S file</b> mode), because background DNSSEC signing activity can increment the serial number unpredictably. When the zones differ, <b>nsdiff</b> sets the serial number according to the <b>-S</b> option, and it uses the <i>old</i> serial number to protect against conflicting updates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display this documentation.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-0</b></dt> 
<dd>Allow very large updates affecting one domain name to be split across multiple requests.</dd> 
<dt><b>-1</b></dt> 
<dd>Abort if update does not fit in one request packet.</dd> 
<dt><b>-C</b></dt> 
<dd>Do not ignore CDS or CDNSKEY records. They are normally managed by <b>dnssec-settime</b> with the &quot;-P sync&quot; and &quot;-D sync&quot; options, but you can use this option if you are managing them some other way. In that case, your un-signed zone file should include the complete CDS and/or CDNSKEY RRset(s); if not, <b>nsdiff</b> will delete the records.</dd> 
<dt><b>-c</b></dt> 
<dd>Compare records case-insensitively. Can be helpful if the <b>nsupdate</b> target server does not preserve the case of domain names. However with this option, <b>nsdiff</b> does not correctly handle records that only differ in case.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not ignore DNSKEY records. It is sometimes necessary to take manual control over a zone's DNSKEY RRset, for instance to include a foreign DNSKEY records during migration to or from another hosting provider. If you use this option your un-signed zone file should include the complete DNSKEY RRset; if not, nsdiff will try to delete the DNSKEY records. Normally <b>named</b> will reject the update, unless the zone is configured with the <i>dnssec-secure-to-insecure</i> option.</dd> 
<dt><b>-d</b></dt> 
<dd>Ignore DS records. This option is useful if you are managing secure delegations on the signing server (via nsupdate) rather than in the source zone.</dd> 
<dt><b>-i</b> <i>regex</i></dt> 
<dd>Ignore more DNS records. By default, <b>nsdiff</b> strips out DNSSEC RRs (except for DS) before comparing zones. You can exclude irrelevant changes from the diff by supplying a <i>regex</i> that matches the unwanted RRs.</dd> 
<dt><b>-m</b> <i>server</i>[#<i>port</i>]</dt> 
<dd>Transfer the new version of the zone from the server given in this option, for example, a back-end hidden primary server. You can specify the server host name or IP address, optionally followed by a &quot;#&quot; and the port number.</dd> 
<dt><b>-s</b> <i>server</i>[#<i>port</i>]</dt> 
<dd>Transfer the old version of the zone from the server given in this option, using the same syntax as the <b>-m</b> option.</dd> 
<dt><b>-S</b> <b>date</b>|<b>file</b>|<b>serial</b>|<b>unix</b>|<i>num</i></dt> 
<dd>Choose the SOA serial number update mode: the default <i>file</i> takes the serial number from the <i>new</i> input zone; <i>date</i> uses a number of the form YYYYMMDDnn and allows for up to 100 updates per day; <i>serial</i> just increments the serial number in the <i>old</i> input zone; <i>unix</i> uses the UNIX &quot;seconds since the epoch&quot; value. You can also specify an explicit serial number value. In all cases, if the <i>old</i> input zone serial number is larger than the target value it is just incremented. Serial number wrap-around is not supported.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet / quick check. Output is suppressed unless the zones differ, in which case a short note is printed instead of an <b>nsupdate</b> script.</dd> 
<dt><b>-u</b></dt> 
<dd>Tell <b>nsupdate</b> to send the update message to the server specified in the <b>-s</b> option.</dd> 
<dt><b>-v</b> [q][r]</dt> 
<dd>Control verbosity. The <b>q</b> flag causes queries to be printed. The <b>r</b> flag causes responses to be printed. To make <b>nsdiff</b> quiet, use <b>-v ''</b>.</dd>
</dl>
<p>The following options are passed to <b>dig</b> to modify its SOA and AXFR queries:</p>
<dl> 
<dt><b>-b</b> <i>address</i></dt> 
<dd>Source address for <b>dig</b> queries</dd> 
<dt><b>-k</b> <i>keyfile</i></dt> 
<dd>TSIG key file for <b>dig</b> queries.</dd> 
<dt><b>-y</b> [<i>hmac</i>:]<i>name</i>:<i>key</i></dt> 
<dd>Literal TSIG key for <b>dig</b> queries.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>nsdiff</b> utility returns 0 if the zones are the same, 1 if they differ, and 2 if there was an error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;usage: ...&quot;</dt> 
 
<dt>&quot;not a domain name: <i>&lt;zone&gt;</i>&quot;</dt> 
<dd>Errors in the command line.</dd> 
<dt>&quot;could not get SOA record for <i>&lt;zone&gt;</i>&quot;</dt> 
<dd>Failed to retreive the zone's SOA using <b>dig</b> when trying to obtain the server MNAME from which to AXFR the zone.</dd> 
<dt>&quot;missing SOA record&quot;</dt> 
<dd>The output of <b>named-compilezone</b> is incomplete, usually because the input file is erroneous.</dd> 
<dt>&quot;<i>&lt;zone&gt;</i> has changes&quot;</dt> 
<dd>Printed instead of an <b>nsupdate</b> script when the <b>-q</b> option is used.</dd> 
<dt>&quot;update does not fit in packet&quot;</dt> 
<dd>The changes for one domain name did not fit in 64 KiB, or the <b>-1</b> option was specified and all the changes did not fit in 64 KiB.</dd> 
<dt>&quot;ignoring dig options when loading zones from files&quot;</dt> 
<dd>Warning emitted when the command line includes options for <b>dig</b> as well as zone source files.</dd> 
<dt>&quot;ignoring -m option when loading new zone from file&quot;</dt> 
 
<dt>&quot;need -m option when there are no input files&quot;</dt> 
<dd>The <b>-m</b> <i>server</i> option is required when there are no file arguments, and ignored otherwise.</dd> 
<dt>&quot;loading zone <i>&lt;zone&gt;</i> via AXFR from <i>server</i>&quot;</dt> 
 
<dt>&quot;loading zone <i>&lt;zone&gt;</i> from file <i>file</i>&quot;</dt> 
<dd>Normal progress messages emitted before <b>nsdiff</b> invokes <b>named-compilezone</b>, to explain the latter's diagnostics.</dd>
</dl> <h2>EXAMPLE - DNSSEC</h2>
<p>It is easiest to deploy DNSSEC if you allow <b>named</b> to manage zone keys and signatures automatically, and feed in changes to zones using DNS update requests. However this is very different from the traditional way of manually maintaining zones in standard DNS zone file format. The <b>nsdiff</b> program bridges the gap between the two operational styles.</p>
<p>To support this workflow you need BIND-9.7 or newer. You will continue maintaining your zone file $sourcefile as before, but it is no longer the same as the $workingfile used by <b>named</b>. After you make a change, instead of using &quot;rndc reload $zone&quot;, run &quot;nsdiff $zone $sourcefile | nsupdate -l&quot;.</p>
<p>Configure your zone as follows, to support DNSSEC and local dynamic updates:</p>

<pre>  zone $zone {
    type primary;
    file &quot;$workingfile&quot;;
    auto-dnssec maintain;
    update-policy local;
  };
</pre>
<p>To create DNSSEC keys for your zone, change to named's working directory and run these commands:</p>

<pre>  dnssec-keygen -f KSK $zone
  dnssec-keygen $zone
</pre> <h2>EXAMPLE - bump-in-the-wire signing</h2>
<p>A common arrangement for DNSSEC is to have a primary server that is oblivious to DNSSEC, a signing server which transfers the zone from the primary and adds the DNSSEC records, and a number of secondary servers which transfer the zone from the signer and which are the public authoritative servers.</p>
<p>You can implement this with <b>nsdiff</b>, which handles the transfer of the zone from the primary to the signer. No modifications to the primary are necessary. You set up the signer as in the previous section. To transfer changes from the primary to the signer, run the following on the signer:</p>

<pre>  nsdiff -m $primary -s $signer $zone | nsupdate -l
</pre> <h2>EXAMPLE - dynamic reverse DNS</h2>
<p>You have a reverse zone such as &quot;2.0.192.in-addr.arpa&quot; which is mostly managed dynamically by a DHCP server, but which also has some static records (for network equipment, say). You can maintain the static part in a DNS zone file and feed any changes into the live dynamic zone by telling <b>nsdiff</b> to ignore the dynamic entries. Say all the static equipment has IP addresses between 192.0.2.250 and 192.0.2.255, then you can run the command pipeline:</p>

<pre>  nsdiff -i '^(?!25\d\.)' 2.0.192.in-addr.arpa 2.0.192.static |
    nsupdate -l
</pre> <h2>CAVEATS</h2>
<p>By default <b>nsdiff</b> does not maintain the transactional semantics of native DNS update requests when the diff is big: it applies large changes in multiple update requests. To minimise the problems this may cause, <b>nsdiff</b> ensures each domain name's changes are all in the same update request. There is still a small risk of clients not seeing a change applied atomically when that matters (e.g. altering an MX and creating the new target in the same transaction). You can avoid the risk by using the <b>-1</b> option to prevent multi-packet updates, or by being careful about changes that depend on multiple domain names.</p>
<p>The update requests emitted by <b>nsdiff</b> include SOA serial number prerequisite checks to ensure that the zone has not changed while it is running. This can happen even in simple setups if <b>named</b> happens to be re-signing the zone at the time you make an update. Unfortunately the DNS update protocol does not allow for good error reporting when a prerequisite check fails. You can use <b>nspatch</b> to cope with this problem.</p> <h2>BUGS</h2>
<p>When updating a name's DNS records, <b>nsdiff</b> first deletes the old ones then adds the new ones. This ensures that CNAME replacements and TTL changes work correctly. However, this update strategy prevents you from replacing every record in a zone's apex NS RRset in one update, because it isn't possible to delete all a zone's name servers.</p> <h2>VERSION</h2>
<pre>  This is nsdiff-1.85 &lt;https://dotat.at/prog/nsdiff/&gt;
  Written by Tony Finch &lt;fanf2@cam.ac.uk&gt; &lt;dot@dotat.at&gt;
  at Cambridge University Information Services.
  You may do anything with this. It has no warranty.
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Athanasius, Mike Bristow, Piete Brooks (University of Cambridge Computer Laboratory), Terry Burton (University of Leicester), Owen Dunn (University of Cambridge Faculty of Mathematics), Martin Hartl (Barracuda), JP Mens, Mohamad Shidiq Purnama (PANDI), and Jordan Rieger (webnames.ca) for providing useful feedback.</p> <h2>SEE ALSO</h2>
<p><b>nspatch</b>(1), <b><a href="/docs/linux/man/1-nsupdate/">nsupdate</a></b>(1), <b>nsvi</b>(1), <b><a href="/docs/linux/man/1-dig/">dig</a></b>(1), <b><a href="/docs/linux/man/8-named/">named</a></b>(8), <b>named-compilezone</b>(8), <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)</p>

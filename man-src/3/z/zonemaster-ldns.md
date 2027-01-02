---
title: "Zonemaster::LDNS(3)"
name: "zonemaster-ldns"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns/"
description: "Zonemaster::LDNS – Perl wrapper for the ldns DNS library."
---

<p>Zonemaster::LDNS – Perl wrapper for the ldns DNS library.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $resolver = Zonemaster::LDNS-&gt;new('8.8.8.8');
    my $packet   = $resolver-&gt;query('www.iis.se');
    say $packet-&gt;string;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Zonemaster::LDNS&quot; represents a resolver, which is the part of the system responsible for sending queries and receiving answers to them.</p> <h2>EXPORTABLE FUNCTIONS</h2>
<dl> 
<dt><b>lib_version()</b></dt> 
<dd>Returns the ldns version string.</dd> 
<dt>to_idn($name, ...)</dt> 
<dd>Takes a number of domain names (in string format) and returns them with all labels converted to A-labels unless they are already in ASCII. <p>Assumes that the strings have been converted to Perl's internal encoding before it's called. Can be exported, but is not by default.</p> <p>This function requires that GNU libidn2 was present when Zonemaster::LDNS was compiled. If not, calling &quot;to_idn&quot; will result in an exception getting thrown.</p> </dd> 
<dt><b>has_idn()</b></dt> 
<dd>Takes no arguments. Returns true if libidn2 was present at compilation, false if not.</dd> 
<dt><b>has_gost()</b></dt> 
<dd>Takes no arguments. Returns true if GOST support was present at compilation, false if not.</dd> 
<dt>load_zonefile($filename)</dt> 
<dd>Load all resource records in a zone file, returning them as a list.</dd>
</dl> <h2>CLASS METHOD</h2>
<dl> 
<dt>new($addr,...)</dt> 
<dd>Creates a new resolver object. If given no arguments, if will pick up nameserver addresses from the system configuration (<i>/etc/resolv.conf</i> or equivalent). If given a single argument that is &quot;undef&quot;, it will not know of any nameservers and all attempts to send queries will throw exceptions. If given one or more arguments that are not &quot;undef&quot;, attempts to parse them as IPv4 and IPv6 addresses will be made, and if successful make up a list of servers to send queries to. If an argument cannot be parsed as an IP address, an exception will be thrown.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>query($name, $type, $class)</dt> 
<dd>Send a query for the given triple. If type or class are not provided they default to A and IN, respectively. Returns a Zonemaster::LDNS::Packet or undef.</dd> 
<dt>query_with_pkt($packet)</dt> 
<dd>Send a Zonemaster::LDNS::Packet. Returns a Zonemaster::LDNS::Packet or undef.</dd> 
<dt>name2addr($name)</dt> 
<dd>Asks this resolver to look up A and AAAA records for the given name, and return a list of the IP addresses (as strings). In scalar context, returns the number of addresses found.</dd> 
<dt>addr2name($addr)</dt> 
<dd>Takes an IP address, asks the resolver to do PTR lookups and returns the names found. In scalar context, returns the number of names found.</dd> 
<dt>recurse($flag)</dt> 
<dd>Returns the setting of the recursion flag. If given an argument, it will be treated as a boolean and the flag set accordingly.</dd> 
<dt>debug($flag)</dt> 
<dd>Gets and optionally sets the debug flag.</dd> 
<dt>dnssec($flag)</dt> 
<dd>Get and optionally sets the DNSSEC flag.</dd> 
<dt>cd($flag)</dt> 
<dd>Get and optionally sets the CD flag.</dd> 
<dt>igntc($flag)</dt> 
<dd>Get and optionally sets the igntc flag.</dd> 
<dt>fallback($flag)</dt> 
<dd>Get and optionally sets the fallback flag.</dd> 
<dt>usevc($flag)</dt> 
<dd>Get and optionally sets the usevc flag.</dd> 
<dt>retry($count)</dt> 
<dd>Get and optionally set the number of retries.</dd> 
<dt>retrans($seconds)</dt> 
<dd>Get and optionally set the number of seconds between retries.</dd> 
<dt>port($port)</dt> 
<dd>Get and optionally set the destination port for requests.</dd> 
<dt>edns_size($size)</dt> 
<dd>Get and optionally set the EDNS0 UDP maximum size.</dd> 
<dt>axfr( $domain, $callback, $class )</dt> 
<dd>Perform an AXFR operation. $callback must be a code reference, which will be called once for every received resource record with the RR object as its one and only argument. After every such call, the return value of the callback will be examined, and if the value is false the AXFR process will be aborted. The return value of the axfr() method itself will be true if the transfer completed normally, and false if it was aborted because the callback returned a false value. <p>If anything goes wrong during the process, an exception will be thrown.</p> <p>As an example, saving all the RRs received from an AXFR can be done like this:</p>  <pre>    my @rrs;
    $resolver-&gt;axfr( $domain, sub { my ($rr) = @_; push @rrs, $rr; return 1;} );
    </pre> </dd> 
<dt>axfr_start($domain,$class)</dt> 
<dd>Deprecated. Use <b>axfr()</b> instead. <p>Set this resolver object up for a zone transfer of the specified domain. If $class is not given, it defaults to IN.</p> </dd> 
<dt><b>axfr_next()</b></dt> 
<dd>Deprecated. Use <b>axfr()</b> instead. <p>Get the next RR in the zone transfer. <b>axfr_start()</b> must have been done before this is called, and after this is called <b>axfr_complete()</b> should be used to check if there are more records to get. If there's any problem, an exception will be thrown. Basically, the sequence should be something like:</p>  <pre>    $res-&gt;axfr_start('example.org');
    do {
        push @rrlist, $res-&gt;axfr_next;
    } until $res-&gt;axfr_complete;
    </pre> </dd> 
<dt><b>axfr_complete()</b></dt> 
<dd>Deprecated. Use <b>axfr()</b> instead. <p>Returns false if there is a started zone transfer with more records to get, and true if the started transfer has completed.</p> </dd> 
<dt><b>axfr_last_packet()</b></dt> 
<dd>Deprecated. Use <b>axfr()</b> instead. <p>If <b>axfr_next()</b> threw an exception, this method returns the Zonemaster::LDNS::Packet that made it do so. The packet's RCODE is likely to say what the problem was (for example, NOTAUTH or NXDOMAIN).</p> </dd> 
<dt>timeout($time)</dt> 
<dd>Get and/or set the socket timeout for the resolver.</dd> 
<dt>source($addr)</dt> 
<dd>Get and/or set the IP address the resolver should try to send its queries from.</dd>
</dl> <h2>AUTHORS</h2>
<p>Mattias P &lt;mattias.paivarinta@iis.se&gt; - Current maintainer</p>
<p>Calle Dybedahl &lt;calle@init.se&gt; - Original author</p> <h2>LICENSE</h2>
<p>This is free software under a 2-clause BSD license. The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

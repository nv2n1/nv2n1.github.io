---

title: "host(1)"
name: "host"
section: "1"
letter: "h"
url: "/docs/linux/man/1-host/"
description: "host – DNS lookup utility"
---

<p>host – DNS lookup utility</p> <h2>SYNOPSIS</h2>
<pre><code>host [-aACdlnrsTUwv] [-c class] [-N
    ndots] [-p port] [-R number] [-t type] [-W wait]
    [-m flag] [ [-4] | [-6] ] [-v] [-V]
    {name} [server]</code></pre><h2>DESCRIPTION</h2>
<p><b>host</b> is a simple utility for performing DNS lookups. It is normally used to convert names to IP addresses and vice versa. When no arguments or options are given, <b>host</b> prints a short summary of its command-line arguments and options.</p>
<p><b>name</b> is the domain name that is to be looked up. It can also be a dotted-decimal IPv4 address or a colon-delimited IPv6 address, in which case <b>host</b> by default performs a reverse lookup for that address. <b>server</b> is an optional argument which is either the name or IP address of the name server that <b>host</b> should query instead of the server or servers listed in <b>/etc/resolv.conf</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-4</b></dt> 
<dd>This option specifies that only IPv4 should be used for query transport. See also the <b>-6</b> option.</dd>
</dl><dl> 
<dt><b>-6</b></dt> 
<dd>This option specifies that only IPv6 should be used for query transport. See also the <b>-4</b> option.</dd>
</dl><dl> 
<dt><b>-a</b></dt> 
<dd>The <b>-a</b> (&quot;all&quot;) option is normally equivalent to <b>-v</b> <b>-t ANY</b>. It also affects the behavior of the <b>-l</b> list zone option.</dd>
</dl><dl> 
<dt><b>-A</b></dt> 
<dd>The <b>-A</b> (&quot;almost all&quot;) option is equivalent to <b>-a</b>, except that RRSIG, NSEC, and NSEC3 records are omitted from the output.</dd>
</dl><dl> 
<dt><b>-c class</b></dt> 
<dd>This option specifies the query class, which can be used to lookup HS (Hesiod) or CH (Chaosnet) class resource records. The default class is IN (Internet).</dd>
</dl><dl> 
<dt><b>-C</b></dt> 
<dd>This option indicates that <b>named</b> &lt;#std-iscman-named&gt; should check consistency, meaning that <b>host</b> queries the SOA records for zone <b>name</b> from all the listed authoritative name servers for that zone. The list of name servers is defined by the NS records that are found for the zone.</dd>
</dl><dl> 
<dt><b>-d</b></dt> 
<dd>This option prints debugging traces, and is equivalent to the <b>-v</b> verbose option.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>This option tells <b>named</b> &lt;#std-iscman-named&gt; to list the zone, meaning the <b>host</b> command performs a zone transfer of zone <b>name</b> and prints out the NS, PTR, and address records (A/AAAA). <p>Together, the <b>-l</b> <b>-a</b> options print all records in the zone.</p> </dd>
</dl><dl> 
<dt><b>-N ndots</b></dt> 
<dd>This option specifies the number of dots (<b>ndots</b>) that have to be in <b>name</b> for it to be considered absolute. The default value is that defined using the <b>ndots</b> statement in <b>/etc/resolv.conf</b>, or 1 if no <b>ndots</b> statement is present. Names with fewer dots are interpreted as relative names, and are searched for in the domains listed in the <b>search</b> or <b>domain</b> directive in <b>/etc/resolv.conf</b>.</dd>
</dl><dl> 
<dt><b>-p port</b></dt> 
<dd>This option specifies the port to query on the server. The default is 53.</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>This option specifies a non-recursive query; setting this option clears the RD (recursion desired) bit in the query. This means that the name server receiving the query does not attempt to resolve <b>name</b>. The <b>-r</b> option enables <b>host</b> to mimic the behavior of a name server by making non-recursive queries, and expecting to receive answers to those queries that can be referrals to other name servers.</dd>
</dl><dl> 
<dt><b>-R number</b></dt> 
<dd>This option specifies the number of retries for UDP queries. If <b>number</b> is negative or zero, the number of retries is silently set to 1. The default value is 1, or the value of the <b>attempts</b> option in <b>/etc/resolv.conf</b>, if set.</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>This option tells <b>named</b> &lt;#std-iscman-named&gt; <i>not</i> to send the query to the next nameserver if any server responds with a SERVFAIL response, which is the reverse of normal stub resolver behavior.</dd>
</dl><dl> 
<dt><b>-t type</b></dt> 
<dd>This option specifies the query type. The <b>type</b> argument can be any recognized query type: CNAME, NS, SOA, TXT, DNSKEY, AXFR, etc. <p>When no query type is specified, <b>host</b> automatically selects an appropriate query type. By default, it looks for A, AAAA, MX, and HTTPS records. If the <b>-C</b> option is given, queries are made for SOA records. If <b>name</b> is a dotted-decimal IPv4 address or colon-delimited IPv6 address, <b>host</b> queries for PTR records.</p> <p>If a query type of IXFR is chosen, the starting serial number can be specified by appending an equals sign (=), followed by the starting serial number, e.g., <b>-t IXFR=12345678</b>.</p> </dd>
</dl><dl> 
<dt><b>-T, -U</b></dt> 
<dd>This option specifies TCP or UDP. By default, <b>host</b> uses UDP when making queries; the <b>-T</b> option makes it use a TCP connection when querying the name server. TCP is automatically selected for queries that require it, such as zone transfer (AXFR) requests. Type <b>ANY</b> queries default to TCP, but can be forced to use UDP initially via <b>-U</b>.</dd>
</dl><dl> 
<dt><b>-m flag</b></dt> 
<dd>This option sets memory usage debugging: the flag can be <b>record</b>, <b>usage</b>, or <b>trace</b>. The <b>-m</b> option can be specified more than once to set multiple flags.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option sets verbose output, and is equivalent to the <b>-d</b> debug option. Verbose output can also be enabled by setting the <b>debug</b> option in <b>/etc/resolv.conf</b>.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>This option prints the version number and exits.</dd>
</dl><dl> 
<dt><b>-w</b></dt> 
<dd>This option sets &quot;wait forever&quot;: the query timeout is set to the maximum possible. See also the <b>-W</b> option.</dd>
</dl><dl> 
<dt><b>-W wait</b></dt> 
<dd>This options sets the length of the wait timeout, indicating that <b>named</b> &lt;#std-iscman-named&gt; should wait for up to <b>wait</b> seconds for a reply. If <b>wait</b> is less than 1, the wait interval is set to 1 second. <p>By default, <b>host</b> waits for 5 seconds for UDP responses and 10 seconds for TCP connections. These defaults can be overridden by the <b>timeout</b> option in <b>/etc/resolv.conf</b>.</p> <p>See also the <b>-w</b> option.</p> </dd>
</dl><h2>IDN SUPPORT</h2>
<p>If <b>host</b> has been built with IDN (internationalized domain name) support, it can accept and display non-ASCII domain names. <b>host</b> appropriately converts character encoding of a domain name before sending a request to a DNS server or displaying a reply from the server. To turn off IDN support, define the <b>IDN_DISABLE</b> environment variable. IDN support is disabled if the variable is set when <b>host</b> runs.</p> <h2>FILES</h2>
<p><b>/etc/resolv.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> &lt;#std-iscman-dig&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>

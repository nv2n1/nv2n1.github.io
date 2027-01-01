---
title: "tinydns-data(8)"
name: "tinydns-data"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinydns-data/"
description: "tinydns-data – data tool for tinydns"
---

<p>tinydns-data – data tool for tinydns</p>
 <h2>DESCRIPTION</h2>
<p>This is a reference page. For tutorial information, see the instructions for <br/> <b>running a DNS server</b> (http://cr.yp.to/djbdns/run-server.html).</p>
<p><b>tinydns-data</b> reads local DNS information from a file named <i>data</i> in the current directory. It creates <i>data.cdb</i> in a binary format designed for fast access by <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8). It may also create some other files with names beginning with <i>data</i>.</p>
<p><b>tinydns-data</b> updates <i>data.cdb</i> atomically, so you can use it safely while <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) is running. If anything goes wrong with the creation of <i>data.cdb</i>, <b>tinydns-data</b> stops and leaves the old <i>data.cdb</i> in place.</p>
 <h2>Data format</h2>
<p>The DNS information in <i>data</i> is a series of lines. There are several types of lines, as shown below.</p>
<p>Each line starts with a special character and continues with a series of colon-separated fields. In some cases the fields may be omitted; however, all colons must be included except at the end of the line. Spaces and tabs at the end of a line are ignored. Blank lines are ignored.</p>
<p>Each line contains a <i>ttl</i> (``time to live'') specifying the number of seconds that the line's DNS records may be cached. Beware that cache times below 300 seconds will be treated as 300 by some clients, and NS cache times below 2 seconds can cause lookup failures. You may omit <i>ttl</i>; <b>tinydns-data</b> will use default cache times, carefully selected to work well in normal situations.</p>
<p>You may include a timestamp on each line. If <i>ttl</i> is nonzero (or omitted), the timestamp is a starting time for the information in the line; the line will be ignored before that time. If <i>ttl</i> is zero, the timestamp is an ending time (``time to die'') for the information in the line; <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) dynamically adjusts <i>ttl</i> so that the line's DNS records are not cached for more than a few seconds past the ending time. A timestamp is an external TAI64 timestamp, printed as 16 lowercase hexadecimal characters. For example, the lines</p>
<pre>+www.heaven.af.mil:1.2.3.4:0:4000000038af1379
+www.heaven.af.mil:1.2.3.7::4000000038af1379
</pre><p>specify that <i>www.heaven.af.mil</i> will have address <i>1.2.3.4</i> until time <i>4000000038af1379</i> (2000-02-19 22:04:31 UTC) and will then switch to IP address <i>1.2.3.7</i>.</p><p>For versions 1.04 and above: You may include a client location on each line. The line is ignored for clients outside that location. Client locations are specified by <b>%</b> lines:</p>
<p>%<i>lo</i>:<i>ipprefix</i></p>
<p>means that IP addresses starting with <i>ipprefix</i> are in location <i>lo</i>. <i>lo</i> is a sequence of one or two ASCII letters. A client is in only one location; longer prefixes override shorter prefixes. For example,</p>
<p> <br/> %in:192.168 <br/> %ex <br/> +jupiter.heaven.af.mil:192.168.1.2:::in <br/> +jupiter.heaven.af.mil:1.2.3.4:::ex</p>
<p>specifies that <i>jupiter.heaven.af.mil</i> has address <i>192.168.1.2</i> for clients in the <i>192.168.*</i> network and address <i>1.2.3.4</i> for everyone else.</p>
 <h2>Common data lines</h2>
<p>.<i>fqdn:<i>ip</i>:<i>x</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Name server for our domain <i>fqdn</i>.</p>
<p><b>tinydns-data</b> creates</p>
<dl> 
 
<dd>an NS (``name server'') record showing <i>x</i>.ns.<i>fqdn</i> as a name server for <i>fqdn</i>;</dd> 
 
<dd>an A (``address'') record showing <i>ip</i> as the IP address of <i>x.ns.<i>fqdn</i></i><i>;</i> <i>and</i></dd> 
 
<dd>an SOA (``start of authority'') record for <i>fqdn</i> listing <i>x.ns.<i>fqdn</i></i> <i>as the primary name server</i> <i>and hostmaster@</i><i>fqdn</i> as the contact address.</dd>
</dl>
<p>You may have several name servers for one domain, with a different <i>x</i> for each server.</p>
<p><b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) will return only one SOA record per domain.</p>
<p>If <i>x</i> contains a dot then <b>tinydns-data</b> will use <i>x</i> as the server name rather than <i>x.ns.<i>fqdn</i></i><i>.</i> <i>This feature is provided only for compatibility reasons;</i> <i>names not ending with</i> <i>fqdn</i> will force clients to contact parent servers much more often than they otherwise would, and will reduce the overall reliability of DNS. You should omit <i>ip</i> if <i>x</i> has IP addresses assigned elsewhere in <i>data</i>; in this case, <b>tinydns-data</b> will omit the A record.</p>
<p>Examples:</p>
<p> <br/> .panic.mil:1.8.7.55:a</p>
<p>creates an NS record showing <i>a.ns.panic.mil</i> as a name server for <i>panic.mil</i>, an A record showing <i>1.8.7.55</i> as the IP address of <i>a.ns.panic.mil</i>, and an SOA record for <i>panic.mil</i>.</p>
<p> <br/> .panic.mil:1.8.7.56:dns2.panic.mil</p>
<p>creates an NS record showing <i>dns2.panic.mil</i> as a name server for <i>panic.mil</i>, an A record showing <i>1.8.7.56</i> as the IP address of <i>dns2.panic.mil</i>, and an SOA record for <i>panic.mil</i>.</p>
<p> <br/> .panic.mil::a.ns.heaven.af.mil</p>
<p>creates an NS record showing <i>a.ns.heaven.af.mil</i> as a name server for <i>panic.mil</i>, and an SOA record for <i>panic.mil</i>.</p>
<p>&amp;<i>fqdn:<i>ip</i>:<i>x</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Name server for domain <i>fqdn</i>.</p>
<p><b>tinydns-data</b> creates</p>
<dl> 
 
<dd>an NS record showing <i>x.ns.<i>fqdn</i></i> <i>as a name server for</i> <i>fqdn</i> and</dd> 
 
<dd>an A record showing <i>ip</i> as the IP address of <i>x.ns.<i>fqdn</i></i><i>.</i></dd>
</dl>
<p>If <i>x</i> contains a dot then it is treated specially; see above.</p>
<p>You may have several name servers for one domain, with a different <i>x</i> for each server.</p>
<p>Normally <i>&amp;</i> is used for domains delegated by this server to child servers, while <i>.</i> is used for domains delegated to this server.</p>
<p>Examples:</p>
<p> <br/> &amp;serious.panic.mil:1.8.248.6:a</p>
<p>creates an NS record showing <i>a.ns.serious.panic.mil</i> as a name server for <i>serious.panic.mil</i>, and an A record showing <i>1.8.248.6</i> as the IP address of <i>a.ns.serious.panic.mil</i>.</p>
<p> <br/> &amp;serious.panic.mil:1.8.248.7:ns7.panic.mil</p>
<p>creates an NS record showing <i>ns7.panic.mil</i> as a name server for <i>serious.panic.mil</i>, and an A record showing <i>1.8.248.7</i> as the IP address of <i>ns7.panic.mil</i>.</p>
<p>=<i>fqdn:<i>ip</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Host <i>fqdn</i> with IP address <i>ip</i>.</p>
<p><b>tinydns-data</b> creates</p>
<dl> 
 
<dd>an A record showing <i>ip</i> as the IP address of <i>fqdn</i> and</dd> 
 
<dd>a PTR (``pointer'') record showing <i>fqdn</i> as the name of <i>d.c.b.a</i>.in-addr.arpa if <i>ip</i> is <i>a.b.c.d</i>.</dd>
</dl>
<p>Remember to specify name servers for some suffix of <i>fqdn</i>; otherwise <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) will not respond to queries about <i>fqdn</i>. The same comment applies to other records described below. Similarly, remember to specify name servers for some suffix of <i>d.c.b.a</i>.in-addr.arpa, if that domain has been delegated to you.</p>
<p>Example:</p>
<p> <br/> =button.panic.mil:1.8.7.108</p>
<p>creates an A record showing <i>1.8.7.108</i> as the IP address of <i>button.panic.mil</i>, and a PTR record showing <i>button.panic.mil</i> as the name of <i>108.7.8.1.in-addr.arpa</i>.</p>
<p>+<i>fqdn:<i>ip</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Alias <i>fqdn</i> with IP address <i>ip</i>. This is just like =<i>fqdn:<i>ip</i>:<i>ttl</i></i> except that <b>tinydns-data</b> does not create the PTR record.</p>
<p>For versions 1.04 and above: <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) returns addresses (from <i>+</i> or <i>=</i> or <i>@</i> or <i>.</i> or <i>&amp;</i> lines) in a random order in the answer section. If there are more than 8 records, it returns a random set of 8.</p>
<p>Example:</p>
<p> <br/> +button.panic.mil:1.8.7.109</p>
<p>creates an A record showing <i>1.8.7.109</i> as another IP address for <i>button.panic.mil</i>.</p>
<p>@<i>fqdn:<i>ip</i>:<i>x</i>:<i>dist</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Mail exchanger for <i>fqdn</i>.</p>
<p><b>tinydns-data</b> creates</p>
<dl> 
 
<dd>an MX (``mail exchanger'') record showing <i>x.mx.<i>fqdn</i></i> <i>as a mail exchanger for</i> <i>fqdn</i> at distance <i>dist</i> and</dd> 
 
<dd>an A record showing <i>ip</i> as the IP address of <i>x.mx.<i>fqdn</i></i><i>.</i></dd>
</dl>
<p>You may omit <i>dist</i>; the default distance is 0.</p>
<p>If <i>x</i> contains a dot then it is treated specially; see above.</p>
<p>You may create several MX records for <i>fqdn</i>, with a different <i>x</i> for each server. Make sure to arrange for the SMTP server on each IP address to accept mail for <i>fqdn</i>.</p>
<p>Example:</p>
<p> <br/> @panic.mil:1.8.7.88:mail.panic.mil</p>
<p>creates an MX record showing <i>mail.panic.mil</i> as a mail exchanger for <i>panic.mil</i> at distance 0, and an A record showing <i>1.8.7.88</i> as the IP address of <i>mail.panic.mil</i>.</p>
<p>#<i>comment</i></p>
<p>Comment line. The line is ignored.</p>
 <h2>Uncommon data lines</h2>
<p>-<i>fqdn:<i>s</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>For versions 1.04 and above: This type of line is used by programs that automatically edit <b>+</b> lines in <i>data</i> to temporarily exclude addresses of overloaded or dead machines. The line is ignored.</p>
<p>'<i>fqdn:<i>s</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>TXT (``text'') record for <i>fqdn</i>. <b>tinydns-data</b> creates a TXT record for <i>fqdn</i> containing the string <i>s</i>. You may use octal  nnn codes to include arbitrary bytes inside <i>s</i>; for example,  072 is a colon.</p>
<p>^<i>fqdn:<i>p</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>PTR record for <i>fqdn</i>. <b>tinydns-data</b> creates a PTR record for <i>fqdn</i> pointing to the domain name <i>p</i>.</p>
<p>C<i>fqdn:<i>p</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>CNAME (``canonical name'') record for <i>fqdn</i>. <b>tinydns-data</b> creates a CNAME record for <i>fqdn</i> pointing to the domain name <i>p</i>.</p>
<p>Don't use C<i>fqdn</i> if there are any other records for <i>fqdn</i> Don't use C<i>fqdn</i> for common aliases; use +<i>fqdn</i> instead. Remember the wise words of Inigo Montoya: ``You keep using CNAME records. I do not think they mean what you think they mean.''</p>
<p>Z<i>fqdn:<i>mname</i>:<i>rname</i>:<i>ser</i>:<i>ref</i>:<i>ret</i>:<i>exp</i>:<i>min</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>SOA record for <i>fqdn</i> showing <i>mname</i> as the primary name server, <i>rname</i> (with the first <i>.</i> converted to <i>@</i>) as the contact address, <i>ser</i> as the serial number, <i>ref</i> as the refresh time, <i>ret</i> as the retry time, <i>exp</i> as the expire time, and <i>min</i> as the minimum time. <i>ser</i>, <i>ref</i>, <i>ret</i>, <i>exp</i>, and <i>min</i> may be omitted; they default to, respectively, the modification time of the <i>data</i> file, 16384 seconds, 2048 seconds, 1048576 seconds, and 2560 seconds.</p>
<p>:<i>fqdn:<i>n</i>:<i>rdata</i>:<i>ttl</i>:<i>timestamp</i>:<i>lo</i></i></p>
<p>Generic record for <i>fqdn</i>. <b>tinydns-data</b> creates a record of type <i>n</i> for <i>fqdn</i> showing <i>rdata</i>. <i>n</i> must be an integer between 1 and 65535; it must not be 2 (NS), 5 (CNAME), 6 (SOA), 12 (PTR), 15 (MX), or 252 (AXFR). The proper format of <i>rdata</i> depends on <i>n</i>. You may use octal  nnn codes to include arbitrary bytes inside <i>rdata</i>.</p>
 <h2>Wildcards</h2>
<p><i>tinydns</i> supports wildcards of the form <i>*.fqdn</i>. Information for <i>*.fqdn</i> is provided for every name ending with <i>.fqdn</i>, <i>except</i> names that have their own records and names that are covered by more specific wildcards.</p>
<p>For example, the lines</p>
<p> <br/> +pink.floyd.u.heaven.af.mil:1.2.3.4 <br/> +*.u.heaven.af.mil:1.2.3.200</p>
<p>have the same effect as</p>
<p> <br/> +pink.floyd.u.heaven.af.mil:1.2.3.4 <br/> +joe.u.heaven.af.mil:1.2.3.200 <br/> +bill.u.heaven.af.mil:1.2.3.200 <br/> +floyd.u.heaven.af.mil:1.2.3.200 <br/> +ishtar.u.heaven.af.mil:1.2.3.200 <br/> +joe.bob.u.heaven.af.mil:1.2.3.200 <br/> +sally.floyd.u.heaven.af.mil:1.2.3.200 <br/> +post.pink.floyd.u.heaven.af.mil:1.2.3.200</p>
<p>and so on.</p>
<p>As another example, the lines</p>
<p> <br/> +pink.floyd.u.heaven.af.mil:1.2.3.4 <br/> @*.u.heaven.af.mil::mail.heaven.af.mil</p>
<p>have the same effect as</p>
<p> <br/> +pink.floyd.u.heaven.af.mil:1.2.3.4 <br/> @joe.u.heaven.af.mil::mail.heaven.af.mil <br/> @bill.u.heaven.af.mil::mail.heaven.af.mil <br/> @floyd.u.heaven.af.mil::mail.heaven.af.mil <br/> @ishtar.u.heaven.af.mil::mail.heaven.af.mil <br/> @joe.bob.u.heaven.af.mil::mail.heaven.af.mil <br/> @sally.floyd.u.heaven.af.mil::mail.heaven.af.mil <br/> @post.pink.floyd.u.heaven.af.mil::mail.heaven.af.mil</p>
<p>and so on. Notice that the wildcard does not apply to <i>pink.floyd.u.heaven.af.mil</i>, because that name has its own records.</p>
 <h2>A typical data file:</h2><p> =lion.heaven.af.mil:1.2.3.4 <br/> @heaven.af.mil:1.2.3.4 <br/> @3.2.1.in-addr.arpa:1.2.3.4</p>
<p> <br/> =tiger.heaven.af.mil:1.2.3.5 <br/> .heaven.af.mil:1.2.3.5:a <br/> .3.2.1.in-addr.arpa:1.2.3.5:a</p>
<p> <br/> =bear.heaven.af.mil:1.2.3.6 <br/> .heaven.af.mil:1.2.3.6:b <br/> .3.2.1.in-addr.arpa:1.2.3.6:b</p>
<p> <br/> =cheetah.heaven.af.mil:1.2.3.248 <br/> =panther.heaven.af.mil:1.2.3.249</p>
<p>Here is the same information in BIND zone-file format with the two zones merged:</p>
<p> <br/> heaven.af.mil. 2560 IN SOA a.ns.heaven.af.mil. hostmaster.heaven.af.mil. ... <br/> heaven.af.mil. 259200 IN NS a.ns.heaven.af.mil. <br/> heaven.af.mil. 259200 IN NS b.ns.heaven.af.mil. <br/> heaven.af.mil. 86400 IN MX mx.heaven.af.mil.</p>
<p> <br/> 3.2.1.in-addr.arpa. 2560 IN SOA a.ns.3.2.1.in-addr.arpa. hostmaster.3.2.1.in-addr.arpa. ... <br/> 3.2.1.in-addr.arpa. 259200 IN NS a.ns.3.2.1.in-addr.arpa. <br/> 3.2.1.in-addr.arpa. 259200 IN NS b.ns.3.2.1.in-addr.arpa. <br/> 3.2.1.in-addr.arpa. 86400 IN MX mx.3.2.1.in-addr.arpa.</p>
<p> <br/> 4.3.2.1.in-addr.arpa. 86400 IN PTR lion.heaven.af.mil. <br/> lion.heaven.af.mil. 86400 IN A 1.2.3.4 <br/> mx.heaven.af.mil. 86400 IN A 1.2.3.4 <br/> mx.3.2.1.in-addr.arpa. 86400 IN A 1.2.3.4</p>
<p> <br/> 5.3.2.1.in-addr.arpa. 86400 IN PTR tiger.heaven.af.mil. <br/> tiger.heaven.af.mil. 86400 IN A 1.2.3.5 <br/> a.ns.heaven.af.mil. 259200 IN A 1.2.3.5 <br/> a.ns.3.2.1.in-addr.arpa. 259200 IN A 1.2.3.5</p>
<p> <br/> 6.3.2.1.in-addr.arpa. 86400 IN PTR bear.heaven.af.mil. <br/> bear.heaven.af.mil. 86400 IN A 1.2.3.6 <br/> b.ns.heaven.af.mil. 259200 IN A 1.2.3.6 <br/> b.ns.3.2.1.in-addr.arpa. 259200 IN A 1.2.3.6</p>
<p> <br/> 248.3.2.1.in-addr.arpa. 86400 IN PTR cheetah.heaven.af.mil. <br/> cheetah.heaven.af.mil. 86400 IN A 1.2.3.248</p>
<p> <br/> 249.3.2.1.in-addr.arpa. 86400 IN PTR panther.heaven.af.mil. <br/> panther.heaven.af.mil. 86400 IN A 1.2.3.249</p>
 <h2>Design notes</h2>
<p>The <i>data</i> format is very easy for programs to edit, and reasonably easy for humans to edit, unlike the traditional zone-file format.</p>
<p><b>tinydns-data</b> could support a name wherever an IP address is required; it would look up the name in DNS and use the resulting address. This would reliably track changes in offsite IP addresses if the database were rebuilt periodically.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-tinydns/">tinydns</a>(8)</p>
<p>http://cr.yp.to/djbdns.html</p>

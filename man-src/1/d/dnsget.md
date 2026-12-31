---

title: "dnsget(1)"
name: "dnsget"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsget/"
description: "dnsget – DNS lookup utility"
---

<p>dnsget – DNS lookup utility</p>
 <h2>SYNOPSYS</h2>
<p><b>dnsget</b> [<b>-v</b>|<b>-q</b>] [<b>-c</b> <i>class</i>] [<b>-t</b> <i>type</i>] [<b>-o</b> <i>opt</i>,<i>opt</i>,...] <i>name</i>...</p>
 <h2>DESCRIPTION</h2>
<p><b>dnsget</b> is a simple command-line to perform DNS lookups, similar to <b><a href="/docs/linux/man/1-host/">host</a></b>(1) and <b><a href="/docs/linux/man/1-dig/">dig</a></b>(1). It is useable for both interactive/debugging scenarious and in scripts. The program is implemented using <b><a href="/docs/linux/man/3-udns/">udns</a></b>(3) library.</p>

<p>By default, <b>dnsget</b> produces a human-readable output, similar to</p> <pre>alias.example.com. CNAME www.example.com.
www.example.com. A 192.168.1.1
www.example.com. MX 10 mx.example.com.</pre><p>which is just sufficient to see how a given name resolves. Output format is controllable with <b>-v</b> and <b>-q</b> options -- the former increases verbosity level up to printing the whole DNS contents of all packets sent and received, which is suitable for debugging DNS problems, while the latter reduces the level, making output more quiet, up to bare result with no error messages, which is good for scripts.</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>dnsget</b>:</p>

<dl> 
<dt><b>-v</b></dt> 
<dd>produce more detailed output. More <b>-v</b>'s means more details will be produced. With single <b>-v</b>,<b>dnsget</b> will print contents of all received DNS packets (in a readable format), while with <b>-vv</b>, it will output all outgoing DNS packets too.  </dd> 
<dt><b>-q</b></dt> 
<dd>the opposite for <b>-v</b> -- produce less detailed output. With single <b>-q</b>,<b>dnsget</b> will only show (decoded) data from final DNS resource records (RR), while <b>-qq</b> also suppresses error messages.  </dd> 
<dt><b>-t </b><i>type</i></dt> 
<dd>request record(s) of the given type <i>type</i>. By default, <b>dnsget</b> will ask for IPv4 address (A) record, or for PTR record if the argument in question is an IPv4 or IPv6 address. Recognized types include A, AAAA, MX, TXT, CNAME, PTR, NS, SOA, ANY and others.  </dd> 
<dt><b>-c </b><i>class</i></dt> 
<dd>request DNS record(s) of the given class <i>class</i>. By default <b>dnsget</b> uses IN class. Valid classes include IN, CH, HS, ANY.  </dd> 
<dt><b>-a</b></dt> 
<dd>(compatibility option). Equivalent to setting query type to <b>ANY</b> and increasing verbosity level (<b>-v</b>).  </dd> 
<dt><b>-C</b></dt> 
<dd>(planned)  </dd> 
<dt><b>-x</b></dt> 
<dd>(planned)  </dd> 
<dt><b>-o </b><i>opt</i>,<i>opt</i>,...</dt> 
<dd>(may be specified several times). Set resolver options (in a form <i>option</i>:<i>value</i>) as if they were set in $<b>RES_OPTIONS</b> environment variable, or set query flags:</dd>
</dl> <dl> 
<dt><b>timeout</b>:<i>sec</i></dt> 
<dd>Set initial query timeout to <i>sec</i>.</dd> 
<dt><b>attempts</b>:<i>num</i></dt> 
<dd>(re)try every query <i>num</i> times before failing.</dd> 
<dt><b>udpbuf</b>:<i>bytes</i></dt> 
<dd>set DNS UDP buffer size to <i>bytes</i> bytes. Valid values are from 512 to 65535. If <i>bytes</i> is greather than 512, EDNS0 (RFC 2671) extensions will be used.</dd> 
<dt><b>port</b>:<i>num</i></dt> 
<dd>Use given UDP port number <i>num</i> instead of the default port 53 (domain).</dd> 
<dt><b>aa</b></dt> 
<dd>set AA (auth only) query bit.</dd> 
<dt><b>nord</b></dt> 
<dd>do not set RD (recursion desired) query bit (set by default).</dd> 
<dt><b>dnssec</b> or <b>do</b></dt> 
<dd>set DNSSEC OK (DO) query flag (<b>dnsget</b> does not verify DNSSEC signatures, only displays them; this is set in EDNS RR).</dd> 
<dt><b>cd</b></dt> 
<dd>set CD (checking disabled) query bit.</dd>
</dl> 
<dl> 
<dt><b>-n </b><i>nameserver</i></dt> 
<dd>Use the given nameserver(s) (may be specified more than once) instead of the default. Using this option has the same same effect as $<b>NSCACHEIP</b> or $<b>NAMESERVERS</b> environment variables, with the only difference that only IPv4 addresses are recognized for now, and it is possible to specify names (which will be resolved using default settings) instead of IP addresses.  </dd> 
<dt><b>-h</b></dt> 
<dd>print short help and exit.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>When all names where resovled successefully, <b>dnsget</b> exits with zero exit status. If at least one name was not found, <b>dnsget</b> will exit with return code 100. If some other error occurred during name resolution, it will exit with code 99. In case of usage or initialization error, <b>dnsget</b> will return 1.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-host/">host</a></b>(1) <b><a href="/docs/linux/man/1-dig/">dig</a></b>(1) <b><a href="/docs/linux/man/5-resolv-conf/">resolv.conf</a></b>(5) <b><a href="/docs/linux/man/3-udns/">udns</a></b>(3).</p>

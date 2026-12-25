---

title: "nslookup(1)"
name: "nslookup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nslookup/"
description: "nslookup – query Internet name servers interactively"
---

<p>nslookup – query Internet name servers interactively</p> <h2>SYNOPSIS</h2>
<pre><code>nslookup [-option] [name | -] [server]</code></pre><h2>DESCRIPTION</h2>
<p><b>nslookup</b> is a program to query Internet domain name servers. <b>nslookup</b> has two modes: interactive and non-interactive. Interactive mode allows the user to query name servers for information about various hosts and domains or to print a list of hosts in a domain. Non-interactive mode prints just the name and requested information for a host or domain.</p> <h2>ARGUMENTS</h2>
<p>Interactive mode is entered in the following cases:</p> <dl> 
<dt>a.</dt> 
<dd>when no arguments are given (the default name server is used);</dd> 
<dt>b.</dt> 
<dd>when the first argument is a hyphen (-) and the second argument is the host name or Internet address of a name server.</dd>
</dl><p>Non-interactive mode is used when the name or Internet address of the host to be looked up is given as the first argument. The optional second argument specifies the host name or address of a name server.</p>
<p>Options can also be specified on the command line if they precede the arguments and are prefixed with a hyphen. For example, to change the default query type to host information, with an initial timeout of 10 seconds, type:</p> 
<pre>nslookup -query=hinfo  -timeout=10
</pre>
<p>The <b>-version</b> option causes <b>nslookup</b> to print the version number and immediately exit.</p> <h2>INTERACTIVE COMMANDS</h2> <dl> 
<dt><b><b>host [server]</b></b></dt> 
<dd>This command looks up information for <b>host</b> &lt;#std-iscman-host&gt; using the current default server or using <b>server</b>, if specified. If <b>host</b> &lt;#std-iscman-host&gt; is an Internet address and the query type is A or PTR, the name of the host is returned. If <b>host</b> &lt;#std-iscman-host&gt; is a name and does not have a trailing period (<b>.</b>), the search list is used to qualify the name. <p>To look up a host not in the current domain, append a period to the name.</p> </dd> 
<dt><b><b>server domain</b> | <b>lserver domain</b></b></dt> 
<dd>These commands change the default server to <b>domain</b>; <b>lserver</b> uses the initial server to look up information about <b>domain</b>, while <b>server</b> uses the current default server. If an authoritative answer cannot be found, the names of servers that might have the answer are returned.</dd> 
<dt><b><b>root</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>finger</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>ls</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>view</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>help</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>?</b></b></dt> 
<dd>This command is not implemented.</dd> 
<dt><b><b>exit</b></b></dt> 
<dd>This command exits the program.</dd> 
<dt><b><b>set keyword[=value]</b></b></dt> 
<dd>This command is used to change state information that affects the lookups. Valid keywords are:</dd>
</dl> <dl> 
<dt><b><b>all</b></b></dt> 
<dd>This keyword prints the current values of the frequently used options to <b>set</b>. Information about the current default server and host is also printed.</dd> 
<dt><b><b>class=value</b></b></dt> 
<dd>This keyword changes the query class to one of:</dd>
</dl> <dl> 
<dt><b><b>IN</b></b></dt> 
<dd>the Internet class</dd> 
<dt><b><b>CH</b></b></dt> 
<dd>the Chaos class</dd> 
<dt><b><b>HS</b></b></dt> 
<dd>the Hesiod class</dd> 
<dt><b><b>ANY</b></b></dt> 
<dd>wildcard</dd>
</dl>
<p>The class specifies the protocol group of the information. The default is <b>IN</b>; the abbreviation for this keyword is <b>cl</b>.</p>
<dl> 
<dt><b><b>nodebug</b></b></dt> 
<dd>This keyword turns on or off the display of the full response packet, and any intermediate response packets, when searching. The default for this keyword is <b>nodebug</b>; the abbreviation for this keyword is <b>[no]deb</b>.</dd> 
<dt><b><b>nod2</b></b></dt> 
<dd>This keyword turns debugging mode on or off. This displays more about what nslookup is doing. The default is <b>nod2</b>.</dd> 
<dt><b><b>domain=name</b></b></dt> 
<dd>This keyword sets the search list to <b>name</b>.</dd> 
<dt><b><b>nosearch</b></b></dt> 
<dd>If the lookup request contains at least one period, but does not end with a trailing period, this keyword appends the domain names in the domain search list to the request until an answer is received. The default is <b>search</b>.</dd> 
<dt><b><b>port=value</b></b></dt> 
<dd>This keyword changes the default TCP/UDP name server port to <b>value</b> from its default, port 53. The abbreviation for this keyword is <b>po</b>.</dd> 
<dt><b><b>querytype=value</b> | <b>type=value</b></b></dt> 
<dd>This keyword changes the type of the information query to <b>value</b>. The defaults are A and then AAAA; the abbreviations for these keywords are <b>q</b> and <b>ty</b>. <p>Please note that it is only possible to specify one query type. Only the default behavior looks up both when an alternative is not specified.</p> </dd> 
<dt><b><b>norecurse</b></b></dt> 
<dd>This keyword tells the name server to query other servers if it does not have the information. The default is <b>recurse</b>; the abbreviation for this keyword is <b>[no]rec</b>.</dd> 
<dt><b><b>ndots=number</b></b></dt> 
<dd>This keyword sets the number of dots (label separators) in a domain that disables searching. Absolute names always stop searching.</dd> 
<dt><b><b>retry=number</b></b></dt> 
<dd>This keyword sets the number of retries to <b>number</b>.</dd> 
<dt><b><b>timeout=number</b></b></dt> 
<dd>This keyword changes the initial timeout interval to wait for a reply to <b>number</b>, in seconds.</dd> 
<dt><b><b>novc</b></b></dt> 
<dd>This keyword indicates that a virtual circuit should always be used when sending requests to the server. <b>novc</b> is the default.</dd> 
<dt><b><b>nofail</b></b></dt> 
<dd>This keyword tries the next nameserver if a nameserver responds with SERVFAIL or a referral (nofail), or terminates the query (fail) on such a response. The default is <b>nofail</b>.</dd>
</dl>
<h2>RETURN VALUES</h2>
<p><b>nslookup</b> returns with an exit status of 1 if any query failed, and 0 otherwise.</p> <h2>IDN SUPPORT</h2>
<p>If <b>nslookup</b> has been built with IDN (internationalized domain name) support, it can accept and display non-ASCII domain names. <b>nslookup</b> appropriately converts character encoding of a domain name before sending a request to a DNS server or displaying a reply from the server. To turn off IDN support, define the <b>IDN_DISABLE</b> environment variable. IDN support is disabled if the variable is set when <b>nslookup</b> runs, or when the standard output is not a tty.</p> <h2>FILES</h2>
<p><b>/etc/resolv.conf</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> &lt;#std-iscman-dig&gt;, <b><a href="/docs/linux/man/1-host/">host</a>(1)</b> &lt;#std-iscman-host&gt;, <b><a href="/docs/linux/man/8-named/">named</a>(8)</b> &lt;#std-iscman-named&gt;.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>

---
title: "dnstop(8)"
name: "dnstop"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnstop/"
description: "dnstop – displays various tables of DNS traffic on your network"
---

<p><code>dnstop</code> – displays various tables of DNS traffic on your network</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dnstop</code></td> <td>[<code>-46apsQR</code>] [<code>-b</code> <var>expression</var>] [<code>-i</code> <var>address</var>] [<code>-f</code> <var>filter</var>] [<code>-r</code> <var>interval</var>] [<var>device</var>] [<var>savefile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dnstop</code> is a small tool to listen on <var>device</var> or to parse the file <var>savefile</var> and collect and print statistics on the local network's DNS traffic. You must have read access to /dev/bpf*.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt><code>-4</code></dt> 
<dd>count only messages with IPv4 addresses</dd> 
<dt><code>-6</code></dt> 
<dd>count only messages with IPv6 addresses</dd> 
<dt><code>-Q</code></dt> 
<dd>count only DNS query messages</dd> 
<dt><code>-R</code></dt> 
<dd>count only DNS reply messages</dd> 
<dt><code>-a</code></dt> 
<dd>anonymize addresses</dd> 
<dt><code>-b</code> <var>expression</var></dt> 
<dd>BPF filter expression <br/> (default: udp port 53)</dd> 
<dt><code>-i</code> <var>address</var></dt> 
<dd>ignore select addresses</dd> 
<dt><code>-p</code></dt> 
<dd>Do not put the interface into promiscuous mode.</dd> 
<dt><code>-r</code></dt> 
<dd>Redraw interval (seconds).</dd> 
<dt><code>-l</code> <var>level</var></dt> 
<dd>keep counts on names up to level domain name levels. <p>For example, with -l 2 (the default), <code>dnstop</code> will keep two tables: one with top-level domain names, and another with second-level domain names. Increasing the level provides more details, but also requires more memory and CPU.</p> </dd> 
<dt><code>-f</code></dt> 
<dd>input filter name <p>The &quot;unknown-tlds&quot; filter includes only queries for TLDs that are bogus. Useful for identifying hosts/servers that leak queries for things like &quot;localhost&quot; or &quot;workgroup.&quot;</p> <p>The &quot;new-gtlds&quot; filter includes only queries for the new gTLD program of 2013/2014. Useful for identifying hosts/servers that use names which may result in future collisions and problems when new gTLDs become active.</p> <p>The &quot;A-for-A&quot; filter includes only A queries for names that are already IP addresses. Certain Microsoft Windows DNS servers have a known bug that forward these queries.</p> <p>The &quot;rfc1918-ptr&quot; filter includes only PTR queries for addresses in RFC1918 space. These should never leak from inside an organization.</p> <p>The &quot;refused&quot; filter, when used with the <code>-R</code> option, tells <code>dnstop</code> to count only replies with rcode REFUSED.</p> <p>The &quot;servfail&quot; filter, when used with the <code>-R</code> option, tells <code>dnstop</code> to count only replies with rcode SERVFAIL.</p> <p>The &quot;nxdomain&quot; filter, when used with the <code>-R</code> option, tells <code>dnstop</code> to count only replies with rcode NXDOMAIN.</p> <p>The &quot;qtype-any&quot; filter tells <code>dnstop</code> to count only message of type ANY.</p> </dd> 
<dt><code>-n</code> <var>name</var></dt> 
<dd>Only count messages within the domain <var>name</var></dd> 
<dt><code>-P</code></dt> 
<dd>Print &quot;progress&quot; messages on stderr when in non-interactive mode.</dd> 
<dt><code>-B</code> <var>buckets</var></dt> 
<dd>Use buckets hash table buckets.</dd> 
<dt><code>-X</code></dt> 
<dd>Do not tabulate the sources + query name counters. This can significantly reduce memory usage on busy servers and large savefiles.</dd> 
<dt><var>savefile</var></dt> 
<dd>a captured network trace in <code>pcap</code> format</dd> 
<dt><var>device</var></dt> 
<dd>ethernet device (ie fxp0)</dd>
</dl> <h2>RUN TIME OPTIONS</h2>
<p>While running, the following options are available to alter the display:</p>
<dl> 
<dt>s</dt> 
<dd>display the source address table</dd> 
<dt>d</dt> 
<dd>display the destination address table</dd> 
<dt>t</dt> 
<dd>display the breakdown of query types seen</dd> 
<dt>r</dt> 
<dd>display the breakdown of response codes seen</dd> 
<dt>o</dt> 
<dd>display the breakdown of opcodes seen</dd> 
<dt>1</dt> 
<dd>show 1st level query names</dd> 
<dt>2</dt> 
<dd>show 2nd level query names</dd> 
<dt>3</dt> 
<dd>show 3rd level query names</dd> 
<dt>4</dt> 
<dd>show 4th level query names</dd> 
<dt>5</dt> 
<dd>show 5th level query names</dd> 
<dt>6</dt> 
<dd>show 6th level query names</dd> 
<dt>7</dt> 
<dd>show 7th level query names</dd> 
<dt>8</dt> 
<dd>show 8th level query names</dd> 
<dt>9</dt> 
<dd>show 9th level query names</dd> 
<dt>!</dt> 
<dd>show sources + 1st level query names</dd> 
<dt>@</dt> 
<dd>show sources + 2nd level query names</dd> 
<dt>#</dt> 
<dd>show sources + 3rd level query names</dd> 
<dt>$</dt> 
<dd>show sources + 4th level query names</dd> 
<dt>%</dt> 
<dd>show sources + 5th level query names</dd> 
<dt>^</dt> 
<dd>show sources + 6th level query names</dd> 
<dt>&amp;</dt> 
<dd>show sources + 7th level query names</dd> 
<dt>*</dt> 
<dd>show sources + 8th level query names</dd> ( 
 
<dd>show sources + 9th level query names</dd> 
<dt>^R</dt> 
<dd>reset the counters</dd> 
<dt>^X</dt> 
<dd>exit the program</dd> 
<dt>space</dt> 
<dd>redraw</dd> 
<dt>?</dt> 
<dd>help</dd>
</dl> <h2>NON-INTERACTIVE MODE</h2>
<p>If stdout is not a tty, <code>dnstop</code> runs in non-interactive mode. In this case, you must supply a savefile for reading, instead of capturing live packets. After reading the entire savefile, <code>dnstop</code> prints the top 50 entries for each table.</p> <h2>HOW MESSAGES ARE COUNTED</h2>
<p>By default <code>dnstop</code> examines only query messages and ignores replies. In this case the response code table is meaningless and will likely show 100% &quot;Noerror.&quot;</p>
<p>If you supply (only) the <code>-R</code> command line option, <code>dnstop</code> examines replies and ignores queries. This allows you to see meaningful response code values, as well as all the other tables. In this case all the query attributes (such as type and name) are taken from the Question section of the reply.</p>
<p>Note, however, that it is common for a stream of DNS messages to contain more queries than replies. This could happen, for example, if the server is too busy to respond to every single query, or if the server is designed to ignore malformed query messages. Therefore, you might want to examine both queries and replies by giving both <code>-R</code> and <code>-Q</code> command line options. In this case, only the response code counts are taken from the replies and all other attributes are taken from the queries.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Duane Wessels (wessels@measurement-factory.com)</dt> <dd style="width: auto;"> </dd> 
<dt>Mark Foster (mark@foster.cc)</dt> <dd style="width: auto;"> </dd> 
<dt>Jose Nazario (jose@monkey.org)</dt> <dd style="width: auto;"> </dd> 
<dt>Sam Norris &lt;@ChangeIP.com&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Max Horn &lt;@quendi.de&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>John Morrissey &lt;jwm@horde.net&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Florian Forster &lt;octo@verplant.org&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>Dave Plonka &lt;plonka@cs.wisc.edu&gt;</dt> <dd style="width: auto;"> </dd> 
<dt>http://dnstop.measurement-factory.com/</dt> <dd style="width: auto;"> </dd>
</dl> <h2>BUGS</h2>
<p>Does not support TCP at this time.</p>

---

title: "ldns-testns(1)"
name: "ldns-testns"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-testns/"
description: "ldns-testns – simple fake nameserver tool"
---

<p>ldns-testns – simple fake nameserver tool</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-testns [ OPTION ] datafile</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-testns</b> can be used to provide answers to DNS queries for testing. The answers are premade, and can be tailored to testing needs. The answers can be wildly invalid or unparsable.</p>
<p>This program is a debugging aid. It is not efficient, especially with a long config file, but it can give any reply to any query. This can help the developer pre-script replies for queries.</p>
<p>It listens to IP4 UDP and TCP by default. You can specify a packet RR by RR with header flags to return.</p>
<p>ldns-testns is not meant for production use.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Listens to a random port. The port number is printed to stdout.  </dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>Listens to the specified port.  </dd> 
<dt><b>-f</b> <i>num</i></dt> 
<dd>Forks this number of additional instances that serve the same ports and same datafile. They do not exit; printed is 'forked pid: &lt;num&gt;' and you have to kill them yourself.  </dd> 
<dt><b>-v</b></dt> 
<dd>Outputs more debug information. It is possible to give this option multiple times to increase verbosity level.  </dd> 
<dt><b>-6</b></dt> 
<dd>Bind to IP6 address instead of IP4. Use together with -p.  </dd> 
<dt><b>-l</b> <i>IP address</i></dt> 
<dd>Bind to the specified IPv4 or IPv6 address.  </dd> 
<dt><b>-a</b> <i>IP address</i></dt> 
<dd>IPv4 or IPv6 address to answer from withthe ADJUST change_address directory (see below). This can only be used in combination with the <b>-l</b> option with an address of the same family.  </dd> 
<dt><b>datafile</b></dt> 
<dd>The data file is read on start up. It contains queries and the packets that should be sent in answer to those queries. The data file format is explained below.  </dd>
</dl> <h2>DATA FILE FORMAT</h2>
<p>The data file format has ';' to denote comment. A number of entries are processed first to last. The first matching entry is used to answer the query with. This is a line based format. DNS resource records are entered in zone-file format.</p>
<p>You can use $ORIGIN and $TTL directives. Zone file '(' and ')' to span multiple lines are not allowed.</p>
<p>$ORIGIN origin $TTL default_ttl</p>
<p>ENTRY_BEGIN</p>
<p>; first give MATCH lines, that say what queries are matched ; by this entry. ; 'opcode' makes the query match the opcode from the reply ; if you leave it out, any opcode matches this entry. ; 'qtype' makes the query match the qtype from the reply ; 'qname' makes the query match the qname from the reply ; 'serial=1023' makes the query match if ixfr serial is 1023.</p>
<p>MATCH [opcode] [qtype] [qname] [serial=&lt;value&gt;] MATCH [UDP|TCP] MATCH ...</p>
<p>; Then the REPLY header is specified.</p>
<p>REPLY opcode, rcode or flags. <br/> (opcode) QUERY IQUERY STATUS NOTIFY UPDATE <br/> (rcode) NOERROR FORMERR SERVFAIL NXDOMAIN NOTIMPL YXDOMAIN <br/> YXRRSET NXRRSET NOTAUTH NOTZONE <br/> (flags) QR AA TC RD CD RA AD</p>
<p>REPLY ...</p>
<p>; any additional actions to do.</p>
<p>ADJUST copy_id ; 'copy_id' copies the ID from the query to the answer.</p>
<p>ADJUST change_id ; answer with a different ID than the query had</p>
<p>ADJUST change_port ; answer from a different port than the query was <br/> ; sent to. UDP only (silently ignored on TCP)</p>
<p>ADJUST change_address ; answer from a different address than the query <br/> ; was sent to. UDP only (silently ignored on TCP)</p>
<p>ADJUST [sleep=&lt;num&gt;] ; sleep before giving any reply <br/> ; 'sleep=10' sleeps for 10 seconds before giving <br/> ; the answer (TCP is open)</p>
<p>ADJUST [packet_sleep=&lt;num&gt;] ; sleep before this packet in sequence</p>
<p>SECTION QUESTION &lt;RRs, one per line&gt; ; the RRcount is determined automatically.</p>
<p>SECTION ANSWER &lt;RRs, one per line&gt;</p>
<p>SECTION AUTHORITY &lt;RRs, one per line&gt;</p>
<p>SECTION ADDITIONAL &lt;RRs, one per line&gt;</p>
<p>HEX_EDNSDATA_BEGIN &lt;Hex data of an EDNS option&gt; HEX_EDNSDATA_END</p>
<p>EXTRA_PACKET ; follow with SECTION, REPLY for more packets. HEX_ANSWER_BEGIN ; follow with hex data <br/> ; this replaces any answer packet constructed <br/> ; with the SECTION keywords (only SECTION QUERY <br/> ; is used to match queries). If the data cannot <br/> ; be parsed, ADJUST rules for the answer packet <br/> ; are ignored</p>
<p>HEX_ANSWER_END</p>
<p>ENTRY_END</p>
 <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage, and for testing purposes.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

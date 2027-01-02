---
title: "dnsviz-query(1)"
name: "dnsviz-query"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsviz-query/"
description: "dnsviz-query – assess a DNS query"
---

<p>dnsviz-query – assess a DNS query</p> <h2>SYNOPSIS</h2>
<p>dnsviz query [ @server ] [ -b address ] [ -c class ] [ -q name ] [ -t type ] [ -x addr ] [ -4 ] [ -6 ] [ name ] [ type ] [ class ] [ queryopt... ]</p><p>dnsviz query [ -h ]</p><p>dnsviz query [ global-queryopt... ] [ query... ]</p><h2>DESCRIPTION</h2>
<p>Issue queries for the names and types specified on the command line to DNS servers, process the output, and present it to the user. <b>dnsviz-query</b> adopts a subset of the command-line options used by ISC's <b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> but uses <b>dnsviz-probe(1)</b> and <b>dnsviz-print(1)</b> to issue queries and assess the results. It is meant to be a shortcut for quickly assessing DNS queries and diagnosing problems by invoking <b>dnsviz-probe(1)</b> and <b>dnsviz-print(1)</b> with their most commonly used options and with a usage familiar similar to (but not equal to) <b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b>. For a more detailed analysis, revealing the nature of errors, the user should use <b>dnsviz-probe(1)</b>, <b>dnsviz-grok(1)</b>, <b>dnsviz-print(1)</b>, and <b>dnsviz-graph(1)</b> directly.</p>
<p>By default diagnostic queries are sent to recursive servers. If no servers are specified with &quot;@&quot;, then the first server in /etc/resolv.conf is selected. Note that unlike <b><a href="/docs/linux/man/1-dig/">dig</a>(1)</b> <b>dnsviz-query(1)</b> only tries one server.</p>
<p>If <b>+trace</b> is used, the behavior changes, and the root authoritative servers are first queried and referrals are followed downwards to the name(s) in question.</p>
<p>To simplify usage a default root trusted key if none is specified on the command line with <b>+trusted-key</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-x <i>address</i></b></dt> 
<dd>Specify and IPv4 or IPv6 address for a reverse DNS (i.e., PTR) lookup.</dd> 
<dt><b>-b <i>address</i></b></dt> 
<dd>Specify a source IPv4 or IPv6 address for queries, rather than detecting it. This option can be used more than once to supply both an IPv4 and an IPv6 address. <p>The use of this option is sometimes necessary when using a dual-homed machine, and it is desirable to use the non-default interface for queries.</p> </dd> 
<dt><b>-q <i>name</i></b></dt> 
<dd>Specify a query name.</dd> 
<dt><b>-t <i>type</i></b></dt> 
<dd>Specify a query type.</dd> 
<dt><b>-c <i>class</i></b></dt> 
<dd>Specify a query class (currently, only IN is supported; all other classes are ignored).</dd> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 only. If this is specified, then queries over IPv6 are not attempted, unless <b>-6</b> is also specified.</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 only. If this is specified, then queries over IPv4 are not attempted, unless <b>-4</b> is also specified.  </dd>
</dl> <h2>QUERY OPTIONS</h2>
<dl> 
<dt><b>+[no]trace</b></dt> 
<dd>Query authoritative servers, beginning at the DNS root, and follow referrals downwards. The default is to query a recursive server instead.</dd> 
<dt><b>+trusted-key=<i>filename</i><i></i></b></dt> 
<dd>Specify a file that contains trusted keys for processing diagnostic queries. <p>The format of this file is master zone file format and should contain DNSKEY records that correspond to one more trusted keys for one or more DNS zones.</p> </dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit codes are:</p>
<dl> 
<dt>0</dt> 
<dd>Program terminated normally.</dd> 
<dt>1</dt> 
<dd>Program execution was interrupted, or an unknown error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsviz(1),</b> <b>dnsviz-probe(1),</b> <b>dnsviz-grok(1),</b> <b>dnsviz-graph(1),</b> <b>dnsviz-print(1)</b></p>

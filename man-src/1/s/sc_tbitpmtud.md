---
title: "sc_tbitpmtud(1)"
name: "sc_tbitpmtud"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_tbitpmtud/"
description: "sc_tbitpmtud – scamper driver to test systems for responsiveness to ICMP packet too big messages"
---

<p><code>sc_tbitpmtud</code> – scamper driver to test systems for responsiveness to ICMP packet too big messages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_tbitpmtud</code></td> <td>[<code>-r</code>] [<code>-a</code> <var>address-file</var>] [<code>-c</code> <var>completed-file</var>] [<code>-l</code> <var>limit-per-file</var>] [<code>-m</code> <var>maximum-transmission-unit</var>] [<code>-o</code> <var>output-file</var>] [<code>-p</code> <var>scamper-port</var>] [<code>-t</code> <var>log-file</var>] [<code>-w</code> <var>window</var>]</td> </tr>
</table><table> <tr> <td><code>sc_tbitpmtud</code></td> <td>[<code>-d</code> <var>dump-id</var>] [<code>-A</code> <var>ip2as-file</var>] [<code>-m</code> <var>maximum-transmission-unit</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_tbitpmtud</code> utility provides the ability to connect to a running scamper(1) instance and use that instance to test end systems for their ability to perform Path MTU Discovery, with the output written to a file in warts format. <code>sc_tbitpmtud</code> first tests a given system for responsiveness to ICMP echo packets, and then tests the given system's TCP stack response to ICMP packet too big messages.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-a</code> <var>address-file</var></dt> 
<dd>specifies the name of the input file which consists of a sequence of systems to test, one system per line.</dd> 
<dt><code>-A</code> <var>ip2as-file</var></dt> 
<dd>specifies the name of a file which consists of a mapping of prefixes to ASes, one prefix per line.</dd> 
<dt><code>-c</code> <var>completed-file</var></dt> 
<dd>specifies the name of a file to record IP addresses that have been tested.</dd> 
<dt><code>-d</code> <var>dump-id</var></dt> 
<dd>specifies the dump ID to use to analyze the collected data. Currently, ID values 1 (mssresults) and 2 (asnresults) are valid, which report PMTUD behaviour according to the server's MSS or the server's origin ASN.</dd> 
<dt><code>-l</code> <var>limit-per-file</var></dt> 
<dd>specifies the number of tbit objects to record per warts file, before opening a new file and placing new objects.</dd> 
<dt><code>-m</code> <var>maximum transmission unit</var></dt> 
<dd>specifies the pseudo maximum transmission unit to use. The available choices are 0, 256, 576, 1280, 1480. If 0 is chosen, <code>sc_tbitpmtud</code> will test each website with all available MTU choices in decreasing size. The default MTU value tested is 1280.</dd> 
<dt><code>-o</code> <var>output-file</var></dt> 
<dd>specifies the name of the file to be written. The output file will use the warts format.</dd> 
<dt><code>-p</code> <var>scamper-port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-r</code></dt> 
<dd>shuffle the order in which websites are tested.</dd> 
<dt><code>-t</code> <var>log-file</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_tbitpmtud</code> generated at run time.</dd> 
<dt><code>-w</code> <var>window-size</var></dt> 
<dd>specifies the maximum number of tests to conduct in parallel. The window size value depends on the value of the -F parameter passed to the scamper(1) instance.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Use of this driver requires a scamper(1) instance listening on a port for commands with a configured firewall. The following invocation uses ipfw(8) firewall rules 1 to 100, with a corresponding window size of 100, and an unrestricted packets per second rate, as follows:</p>

<p><code>scamper -P 31337 -F ipfw:1-100 -w 100 -p 0</code></p>
<p>To test a set of web servers specified in a file named webservers.txt and formatted as follows:</p>

<pre>1,example.com 5063 192.0.2.1 http://www.example.com/
1,example.com 5063 2001:DB8::1 http://www.example.com/
1,example.com 5063 2001:DB8::2 https://www.example.com/</pre>
<p>the following command will test all servers for responsiveness to ICMP packet too big messages and record raw data into webservers_00.warts, webservers_01.warts, etc:</p>

<p><code>sc_tbitpmtud -a webservers.txt -p 31337 -o webservers</code></p>
<p>The webservers.txt file is required to be formatted as above. The format is: numeric ID to pass to tbit, a label for the webserver, the size of the object to be fetched, the IP address to contact, and the URL to use.</p>
<p>To characterize PMTUD behaviour according to the server's advertised MSS value:</p>

<p><code>sc_tbitpmtud -d mssresults webservers_*.warts</code></p>
<p>Given files with IPv4 prefixes in prefix2as4.txt and IPv6 prefixes in prefix2as6.txt formatted as follows:</p>

<pre>2001:DB8::     48     64496
2001:DB8:1::   48     64497
192.0.2.0      24     64498</pre>
<p>the following command will characterize PMTUD behaviour according to the origin ASN of the server:</p>

<p><code>sc_tbitpmtud -d asnresults -A prefix2as4.txt -A prefix2as6.txt webservers_*.warts</code></p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1), warts(5),</p>
<p><cite>M. Luckie and B. Stasiewicz, Measuring Path MTU Discovery Behaviour, Proc. ACM/SIGCOMM Internet Measurement Conference 2010.</cite></p>
<p><cite>A. Medina, M. Allman, and S. Floyd, Measuring Interactions between Transport Protocols and Middleboxes, Proc. ACM/SIGCOMM Internet Measurement Conference 2004.</cite></p> <h2>AUTHORS</h2>
<p><code>sc_tbitpmtud</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;. Ben Stasiewicz contributed an initial implementation of the Path MTU Discovery TBIT test to scamper, building on the work of Medina et al.</p>

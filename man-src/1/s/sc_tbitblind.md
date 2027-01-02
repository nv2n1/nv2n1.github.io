---
title: "sc_tbitblind(1)"
name: "sc_tbitblind"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_tbitblind/"
description: "sc_tbitblind – scamper driver to test systems for resilience to blind TCP attacks."
---

<p><code>sc_tbitblind</code> – scamper driver to test systems for resilience to blind TCP attacks.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_tbitblind</code></td> <td>[<code>-r</code>] [<code>-a</code> <var>addressfile</var>] [<code>-A</code> <var>application</var>] [<code>-c</code> <var>completed-file</var>] [<code>-l</code> <var>limit-per-file</var>] [<code>-o</code> <var>output-file</var>] [<code>-O</code> <var>options</var>] [<code>-p</code> <var>scamper-port</var>] [<code>-t</code> <var>log-file</var>] [<code>-T</code> <var>ttl</var>] [<code>-w</code> <var>wait-between</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_tbitblind</code> utility provides the ability to connect to a running scamper(1) instance and use that instance to test systems for resilience to blind TCP attacks, with the output written to a file in warts format. The utility tests a given system for regular TCP behavior, and then tests the system for response to reset, SYN, and data packets that could have come from a blind attacker because the sequence number is not the next sequence number value expected by the receiver (the reset and SYN cases) or the acknowledgment value covers data ahead or behind the receiver's point in their sequence number space (the data cases). The utility also tests the system's response to a connection that advertises support for window scaling, TCP timestamps, and Selective Acknowledgments (SACK).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-a</code> <var>addressfile</var></dt> 
<dd>specifies the name of the input file which constists of a sequence of systems to test, one system per line.</dd> 
<dt><code>-A</code> <var>application</var></dt> 
<dd>specifies the type of application to simulate while testing the system. Options are HTTP and BGP.</dd> 
<dt><code>-c</code> <var>completed-file</var></dt> 
<dd>specifies the name of a file to record IP addresses that have been tested.</dd> 
<dt><code>-l</code> <var>limit-per-file</var></dt> 
<dd>specifies the number of tbit objects to record per warts file, before opening a new file and placing new objects.</dd> 
<dt><code>-o</code> <var>output-file</var></dt> 
<dd>specifies the name of the file to be written. The output file will use the warts format.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_tbitblind</code> to be further tailored. The current choices for this option are: <ul> <li><b>noshuffle:</b> do not shuffle the order of the input list or the order of the tests.</li> </ul> </dd> 
<dt><code>-p</code> <var>scamper-port</var></dt> 
<dd>specifies the port on the local host where scamper(1) is accepting control socket connections.</dd> 
<dt><code>-r</code></dt> 
<dd>causes the random number generator used to shuffle tests be seeded.</dd> 
<dt><code>-t</code> <var>log-file</var></dt> 
<dd>specifies the name of a file to log progress output from <code>sc_tbitblind</code> generated at run time.</dd> 
<dt><code>-T</code> <var>ttl</var></dt> 
<dd>specifies the IP-TTL to use with the blind TCP tests.</dd> 
<dt><code>-w</code> <var>wait-between</var></dt> 
<dd>specifies the length of time to wait between any two TCP tests to one system.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Use of this driver requires a scamper instance listening on a port for commands, which has been configured to use the IPFW firewall rules 1 to 100, as follows:</p>

<p><code>scamper -P 31337 -F ipfw:1-100</code></p>
<p>To test a set of web servers specified in a file named webservers.txt and formatted as follows:</p>

<pre>1,example.com 1263 192.0.2.1 http://www.example.com/
1,example.com 1263 2001:DB8::1 http://www.example.com/
1,example.com 1263 2001:DB8::2 https://www.example.com/</pre>
<p>the following command will test all servers for resilience to blind TCP attacks and record raw data into webservers_00.warts, webservers_01.warts, etc:</p>

<p><code>sc_tbitblind -a webservers.txt -p 31337 -o webservers</code></p>
<p>The webservers.txt file is required to be formatted as above. The format is: numeric ID to pass to tbit, a label for the webserver, the size of the object to be fetched, the IP address to contact, and the URL to use.</p>
<p>To test a set of BGP routers specified in bgprouters.txt and formatted as follows:</p>

<pre>192.0.2.2 65000
192.0.2.2 65001</pre>
<p>the following command will test all BGP routers for resilience to blind TCP attacks, without shuffling the test order, waiting 180 seconds between tests, and record raw data into bgprouters_00.warts, bgprouters_01.warts, etc:</p>

<p><code>sc_tbitblind -a bgprouters.txt -p 31337 -o bgprouters -A bgp -O noshuffle -w 180</code></p>
<p>The bgprouters.txt file is required to be formatted as above. The format of that file is: IP address to establish a BGP session with, and the ASN to use.</p> <h2>SEE ALSO</h2>
<p><cite>M. Luckie, R. Beverly, T. Wu, M. Allman, and k. claffy, Resilience of Deployed TCP to Blind Attacks, Proc. ACM/SIGCOMM Internet Measurement Conference 2015.</cite> scamper(1), sc_wartsdump(1), sc_warts2json(1), warts(5)</p> <h2>AUTHORS</h2>
<p><code>sc_tbitblind</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;. Tiange Wu contributed an initial implementation of the blind in-window TBIT test to scamper, and Robert Beverly contributed support for testing BGP routers.</p>

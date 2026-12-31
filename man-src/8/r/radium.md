---
title: "radium(8)"
name: "radium"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radium/"
description: "radium – argus record multiplexor"
---

<p>radium – argus record multiplexor</p> <h2>SYNOPSIS</h2>
<pre><code>radium [ options ] [ raoptions ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Radium</b> is a real-time Argus Record multiplexor that processes Argus records and Netflow records and outputs them to any number of client programs and files. <b>Radium</b> is a combination of the features of ra.1 and argus.8, supporting access for upto 128 client programs to argus records originating from remote data sources and/or local managed argus data files. Using <b>radium</b> you can construct complex distribution networks for collecting and processing argus data, and providing a single point of access to archived argus data.</p>
<p>Designed to run as a daemon, <b>radium</b> generally reads argus records directly from a remote argus, and writes the transaction status information to a log file or open socket connected to an <b>argus</b> client (such as <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b>). <b>Radium</b> provides the same data access controls as argus.8, including remote filtering, source address based access control, indivual oriented strong authentication and confidentiality protection for the distributed data, using <b>SASL</b> and <b>tcp_wrapper</b> technology. Please refer to the INSTALL and README files for each distribution for a complete description.</p>
<p><b>Radium</b> is normally configured from a system <b>/etc/radium.conf</b> configuration file, or from a configuration file either in the <b>$RADIUMHOME</b> directory, or specified on the command line.</p> <h2>RADIUM SPECIFIC OPTIONS</h2>
<p>Radium, like all ra based clients, supports a number of <b>ra options</b> including remote data access, reading from multiple files and filtering of input argus records through a terminating filter expression. <b><a href="/docs/linux/man/8-radium/">radium</a>(8)</b> specific options are:</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-B &lt;addr&gt;</b></dt> 
<dd>Specify the bind interface address for remote access. Acceptable values are IP version 4 addresses. The default is to bind to INADDR_ANY address.</dd> 
<dt><b>-d</b></dt> 
<dd>Run radium as a daemon. This will cause radium to do the things that Unix daemons do and return, if there were no errors, with radium running as a detached process.</dd> 
<dt><b>-e &lt;value&gt;</b></dt> 
<dd>Specify the source identifier for this <b>radium</b>. Acceptable values are numbers, hostnames or ip address.</dd> 
<dt><b>-f &lt;radium.conf&gt;</b></dt> 
<dd>Use <i>radium.conf</i> as a source of configuration information. Options set in this file override any other specification, and so this is the last word on option values. This file is read after the system /etc/radium.conf file is processed. See <i>radium.conf.5</i> for the configuration file format.</dd> 
<dt><b>-O</b></dt> 
<dd>Turn off Berkeley Packet Filter optimizer. No reason to do this unless you think the optimizer generates bad code.</dd> 
<dt><b>-p</b></dt> 
<dd>Override the persistent connection facility. <b>Radium</b> provides a fault tolerant feature for its remote argus data access facility. If the remote argus data source closes, <b>radium</b> will maintain its client connections, and attempt to reestablish its connection with remote source. This option overrides this behavior, causing <b>radium</b> to terminate if any of its remote sources closes.</dd> 
<dt><b>-P &lt;portnum&gt;</b></dt> 
<dd>Specifies the <b>&lt;portnum&gt;</b> for remote client connection. The default is to not support remote access. Setting the value to zero (0) will forceably turn off the facility.</dd> 
<dt><b>-S</b></dt> 
<dd>&lt;host[:port][//full/path/to/argus.data.file]&gt; Attach to a specific remote <i>host</i> to receive argus records. Append an optional port specifier to attach to a port value other than the default 561. Without the optional full pathname, <b>radium</b> will continuously transmit a stream of real-time flow records as they are received. With the optional filename, <b>radium</b> will open the argus datafile specified, and stream the contents, closing the connection with the file EOF.  </dd> 
<dt><b>-T threshold[smh] (secs)</b></dt> 
<dd>Indicate that <i>radium</i> should correct the timestamps of received <i>argus</i> records, if they are out of sync by threshold secconds. Threshold can be specified with the extensions s, m, or h for seconds, minutes or hours. <b>-X</b> Clear existing radium configuration. This removes any initialization done prior to encountering this flag. Allows you to eliminate the effects of the <i>/etc/radium.conf</i> file, or any radium.conf files that may have been loaded.  </dd>
</dl> <h2>SIGNALS</h2>
<p><b>Radium</b> catches a number of <b><a href="/docs/linux/man/3-signal/">signal</a>(3)</b> events. The three signals <b>SIGHUP</b>, <b>SIGINT</b>, and <b>SIGTERM</b> cause <b>radium</b> to exit, writing TIMEDOUT status records for all currently active transactions. The signal <b>SIGUSR1</b> will turn on <b>debug</b> reporting, and subsequent <b>SIGUSR1</b> signals, will increment the <b>debug-level</b>. The signal <b>SIGUSR2</b> will cause <b>radium</b> to turn off all <b>debug</b> reporting.</p>
 <h2>ENVIRONMENT</h2>
<pre>$RADIUMHOME - Radium Root directory
$RADIUMPATH - Radium.conf search path (/etc:$RADIUMHOME:$HOME)</pre>
 <h2>FILES</h2>
<pre>/etc/radium.conf         - radium daemon configuration file 
/var/run/radium.#.#.pid  - PID file </pre>
 <h2>EXAMPLES</h2>
<p>Run <b>radium</b> as a daemon, reading records from a remote host, using port 561, and writing all its transaction status reports to <i>output-file</i>. This is a typical mode.</p> <pre><b>radium -S remotehost:561 -d -e `hostname` -w </b><i>output-file</i><b></b></pre> <p>Collect records from multiple argi, using port 561 on one and port 430 on the other, and make all of these records available to other programs on port 562.</p> <pre><b>radium -S host1:561 -S host2:430 -de `hostname` -P 562</b></pre> <p>Collect records from multiple Cisco Netflow sources, using the default port, and make the resulting argus records available on port 562.</p> <pre><b>radium -C -S host1 -S host2 -de `hostname` -P 562</b></pre> <p>Radium supports both input filtering and output filtering, and radium supports multiple output streams, each with their own independant filters.</p>
<p>If you are interested in distributing IP traffic only (input filter) and want to separate traffic into differing files based on traffic type, this simple example separates ICMP traffic from other traffic.</p> <pre><b>radium -w </b><i>file1</i><b> &quot;icmp&quot; -w </b><i>file2</i><b> &quot;not icmp&quot; - ip</b></pre> <p>Audit the network activity that is flowing between the two gateway routers, whose ethernet addresses are 00:08:03:2D:42:01 and 00:00:0C:18:29:F1. Make records available to other programs through port 430/tcp.</p> <pre><b>radium -S source -P 430 - ether host (0:8:3:2d:42:1 and 0:0:c:18:29:f1)</b> &amp;</pre> <p>Process argus records from a remote source only between 9am and 5pm every day and provide access to this stream on port 562.</p> <pre><b>radium -S remotehost -t 9-17 -P 562</b></pre>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient, LLC All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com)</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-radium-conf/">radium.conf</a></b>(5), <b><a href="/docs/linux/man/8-argus/">argus</a></b>(8), <b><a href="/docs/linux/man/5-hosts_access/">hosts_access</a></b>(5), <b><a href="/docs/linux/man/5-hosts_options/">hosts_options</a></b>(5), <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8), <b>tcpdump</b>(1)</p>

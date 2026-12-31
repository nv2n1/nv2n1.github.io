---
title: "atmtcp(8)"
name: "atmtcp"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmtcp/"
description: "atmtcp – set up ATM over TCP connections"
---

<p>atmtcp – set up ATM over TCP connections</p> <h2>SYNOPSIS</h2>
<pre><code>atmtcp [-d] [-v] command ...
atmtcp -V</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of <b>atmtcp</b> is to establish TCP connections and to configure them as virtual ATM devices. Such pairs of &quot;ATM over TCP&quot; devices are connected as if they were real ATM adapters linked by a cable or fiber, i.e. SDUs sent on a given VPI/VCI are received at the other end on the same VPI/VCI.</p>
<p>Virtual interfaces and ATM over TCP connections are called <i>links</i>. Other link types supported by <b>atmtcp</b> are real interfaces, files for recording and playback of ATM traffic, and printing a hex dump of the PDU content on standard output. Any pair of such links can be connected with <b>atmtcp</b>. If additional links are attached to such a connection, they send to all other links, except to the first link and the respective sender, and they receive from all other links.</p>
<p><b>atmtcp</b> can operate with two types of virtual interfaces: ephemeral or persistent. By default, <b>atmtcp</b> interfaces are ephemeral. When the <b>atmtcp</b> process that created an interface terminates, the virtual ATM device is removed as soon all VCs are closed. However, if the interface was previously created as a persistent interface, only the communication stops, but the interface and all VCs on it remain intact. Attempts to send data on an <b>atmtcp</b> interface in this state fail silently, i.e. the interface behaves just like a real ATM interface without a wire. A new <b>atmtcp</b> process can then attach to the interface and resume operation. Persistent interfaces need to be removed explicitly.</p>
<p>If <b>atmtcp</b> has any readable links after processing the command line, it enters a loop to perform the data forwarding. If no readable links have been specified, <b>atmtcp</b> terminates after processing the command line. If any setup operation fails, <b>atmtcp</b> terminates at this point and does not attempt to cancel previous operations (e.g. creation of permanent interfaces).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>print detailed progress information on standard error.</dd> 
<dt><b>-v</b></dt> 
<dd>print some progress information on standard error.</dd> 
<dt><b>-V</b></dt> 
<dd>print version number of <b>atmtcp</b> on standard output and exit.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>create</b> [<i>itf</i>]</dt> 
<dd>create a persistent interface. If no interface number is specified, <b>atmtcp</b> uses the default value 0.</dd> 
<dt><b>remove</b> [<i>itf</i>]</dt> 
<dd>remove a persistent interface. If the interface is still in use, it is marked as ephemeral and will be removed as soon as all VCs are closed. If no interface number is specified, <b>atmtcp</b> uses the default value 0.</dd> 
<dt><b>virtual</b> [<i>itf</i>]</dt> 
<dd>link to the corresponding virtual (ATM over TCP) interface. If no interface number is specified, the kernel assigns the first available number.</dd> 
<dt><b>real</b> [<i>itf</i>]</dt> 
<dd>link to the corresponding ATM interface. If no interface number is specified, <b>atmtcp</b> uses the default value 0. If a link requests that a VC be opened, <b>atmtcp</b> will attempt to open a VC with the specified QoS parameters on that interface. If the operation succeeds, data can be sent or received on that VC. If the operation fails, an error code is returned to the requester. Note that only data arriving on open VCs can be received and that a <i>real</i> ATM interface never initiates a connection. <b>atmtcp</b> can share ATM interfaces with other applications.</dd> 
<dt><b>connect</b> <i>host</i> [<i>port</i>]</dt> 
<dd>connect to an instance of <b>atmtcp</b> running on the specified host. If the port argument is omitted, <b>atmtcp</b> uses the default port 2812.</dd> 
<dt><b>switch</b> <i>host</i> <i>line</i> [<i>port</i>]</dt> 
<dd>like <b>connect</b>, but connects to an ATM over TCP &quot;switch&quot; and selects the specified virtual line.</dd> 
<dt><b>listen</b> [<i>port</i>]</dt> 
<dd>listen for an incoming ATM over TCP connection. If the port argument is omitted, <b>atmtcp</b> uses the default port 2812. <b>atmtcp</b> waits until the connection is established. Only one connection is accepted per <b>listen</b> command.</dd> 
<dt><b>listen-bg</b> [<i>port</i>]</dt> 
<dd>like <b>listen</b>, but run in background after beginning to listen.</dd> 
<dt><b>read</b> <i>file</i> [<i>stream</i>]</dt> 
<dd>play back all streams from the specified file. If a stream number is specified, only that stream is played back.</dd> 
<dt><b>write</b> <i>file</i></dt> 
<dd>record the traffic of all links in the specified file. The PDUs from each link are stored in a stream with the same number as the link.</dd> 
<dt><b>print</b></dt> 
<dd>print a hex dump of the content of all received PDUs on standard output.</dd> 
<dt><b>bg</b></dt> 
<dd>continue to run in background (i.e. in a forked child process).</dd> 
<dt><b>wait</b> [<i>seconds</i>]</dt> 
<dd>wait for the specified number of seconds. If no time is specified, <b>atmtcp</b> waits for a newline on standard input.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Due to recent protocol changes, <b>atmtcp</b> is currently not compatible with the ATM over TCP &quot;switch&quot;.</p>
<p>Only AAL SDUs are exchanged, no segmentation or reassembly is performed. That implies that using different AALs (e.g. AAL5 and AAL0) on either side will reveal limitations of this emulation.</p>
<p>The <b>atmtcp</b> process needs to run during the the whole lifetime of the connection.</p> <h2>EXAMPLES</h2>
<p>Create a pair of virtual ATM over TCP interfaces on the local host and connect them:</p>
<pre>  # session A
  atmtcp virtual listen
  # session B
  atmtcp virtual connect localhost

</pre>
<p>Create virtual interface 1, connect it to real ATM interface 0, then start <b>atmsigd</b> on the virtual interface, and log all the traffic in a file:</p>
<pre>  atmtcp virtual 1 real 0 write /tmp/log
  atmsigd 1.0.5

</pre>
<p>Take the previously created file and examine the traffic sent from <b>atmsigd</b> using <b>saaldump</b>:</p>
<pre>  # session A
  atmtcp virtual 1 read /tmp/log 0 wait
  # session B
  saaldump 1.0.5
  # press [Enter] in session A

</pre> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmdiag/">atmdiag</a>(8)</p>

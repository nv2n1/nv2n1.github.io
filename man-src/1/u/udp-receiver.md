---

title: "udp-receiver(1)"
name: "udp-receiver"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udp-receiver/"
description: "udp-receiver – receive files broadcast by udp-sender"
---

<p>udp-receiver – receive files broadcast by udp-sender</p> <h2>SYNOPSIS</h2>
<pre><code>./udp-receiver [--file file] [--pipe pipe] [--portbase portbase] [--interface net-interface] [--log file] [--ttl time-to-live] [--mcast-rdv-address mcast-rdv-address] [--nokbd] [--exitWait milliseconds] [--stat-period n] [--print-uncompressed-position flag]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Udp-receiver&quot; is used to receive files sent by &quot;udp-sender&quot; (for instance a disk image).</p> <h2>OPTIONS</h2> <h3>Basic options</h3>
<dl> 
<dt>--file <i>file</i></dt> 
<dd>Writes received data to <i>file</i>. If this parameter is not supplied, received data is written to stdout instead.</dd> 
<dt>--pipe <i>command</i></dt> 
<dd>Sends data through <i>pipe</i> after receiving it. This is useful for decompressing the data, or for filling in unused filesystem blocks that may have been stripped out by udp-sender. The <i>command</i> gets a direct handle on the output file or device, and thus may seek inside it, if needed. &quot;Udpcast&quot; itself also keeps a handle on the file, which is used for an informational progress display. The <i>command</i>'s stdin is a pipe from udp-receiver. Example: &quot;udp-receiver -p &quot;gzip -dc&quot;&quot;</dd> 
<dt>--log <i>file</i></dt> 
<dd>Logs some stuff into <i>file</i>.</dd> 
<dt>--nosync</dt> 
<dd>Do not open target in synchronous mode. This is the default when writing to a file or a pipe.</dd> 
<dt>--sync</dt> 
<dd>Write to target in synchronous mode. This is the default when writing to a device (character or block)</dd> 
<dt>--nokbd</dt> 
<dd>Do not read start signal from keyboard, and do not display any message telling the user to press any key to start.</dd> 
<dt>--start-timeout <i>sec</i></dt> 
<dd>receiver aborts at start if it doesn't see a sender within this many seconds. Furthermore, the sender needs to start transmission of data within this delay. Once transmission is started, the timeout no longer applies.</dd> 
<dt>--receive-timeout <i>sec</i></dt> 
<dd>receiver aborts during transmission if it doesn't see a packet from the sender within this many seconds. This timeout only applies once transmission has started.</dd>
</dl> <h3>Networking options</h3>
<dl> 
<dt>--portbase <i>portbase</i></dt> 
<dd>Default ports to use for udpcast. Two ports are used: <i>portbase</i> and <i>portbase+1</i> . Thus, <i>Portbase</i> must be even. Default is 9000. The same <i>portbase</i> must be specified for both &quot;udp-sender&quot; and &quot;udp-receiver&quot;.</dd> 
<dt>--interface <i>interface</i></dt> 
<dd>Network interface used to send out the data. Default is &quot;eth0&quot;</dd> 
<dt>--ttl <i>ttl</i></dt> 
<dd>Time to live for connection request packet (by default connection request is broadcast to the LAN's broadcast address. If ttl is set, the connection request is multicast instead to 224.0.0.1 with the given ttl, which should enable udpcast to work between LANs. Not tested though.</dd> 
<dt>--mcast-rdv-address <i>address</i></dt> 
<dd>Uses a non-standard multicast address for the control connection (which is used by the sender and receivers to &quot;find&quot; each other). This is <b>not</b> the address that is used to transfer the data. By default &quot;mcast-rdv-address&quot; is the Ethernet broadcast address if &quot;ttl&quot; is 1, and 224.0.0.1 otherwise. This setting should not be used except in very special situations, such as when 224.0.0.1 cannot be used for policy reasons.</dd> 
<dt>--exit-wait <i>milliseconds</i></dt> 
<dd>When transmission is over, receiver will wait for this time after receiving the final REQACK. This is done in order to guard against loss of the final ACK. Is 500 milliseconds by default.</dd> 
<dt>--ignore-lost-data</dt> 
<dd>Do not stop reception when data loss is detected, but instead fill with random data. This is useful for multimedia transmission where 100% integrity is not need.</dd>
</dl> <h3>Statistics options</h3>
<dl> 
<dt>--stat-period <i>seconds</i></dt> 
<dd>Every so much milliseconds, print some statistics to stderr: how much bytes received so far log, position in uncompressed file (if applicable), overall bitrate... By default, this is printed every half second.</dd> 
<dt>--print-uncompressed-position <i>flag</i></dt> 
<dd>By default, udp-receiver only prints the position in uncompressed file if the 2 following conditions are met:</dd>
</dl> <ul> <li>Output is piped via a compressor (&quot;-p &quot; option).</li> <li>The final output is seekable (file or device)</li>
</ul> <p>With the &quot;--print-uncompressed-position&quot;, options, you can change this behavior:</p>
<ul> <li>If flag is 0, uncompressed position will <b>never</b> be printed, even if above conditions are met</li> <li>If flag is 1, uncompressed position will <b>always</b> be printed, even if above conditions are <b>not</b> met</li>
</ul>  <h2>SEE ALSO</h2>
<p>udp-sender</p> <h2>AUTHOR</h2>
<p>Alain Knaff</p>

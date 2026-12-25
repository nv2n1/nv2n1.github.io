---

title: "smtp-source(1)"
name: "smtp-source"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smtp-source/"
description: "smtp-source – parallelized SMTP/LMTP test generator"
---

<p>smtp-source – parallelized SMTP/LMTP test generator</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>smtp-source [options] [inet:]host[:port]</p><p>smtp-source [options] unix:pathname</p><h2>DESCRIPTION</h2><p><b>smtp-source</b> connects to the named <i>host</i> and TCP <i>port</i> (default: port 25) and sends one or more messages to it, either sequentially or in parallel. The program speaks either SMTP (default) or LMTP. Connections can be made to UNIX-domain and IPv4 or IPv6 servers. IPv4 and IPv6 are the default.</p>
<p>Note: this is an unsupported test program. No attempt is made to maintain compatibility between successive versions.</p>
<p>Arguments:</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Connect to the server with IPv4. This option has no effect when Postfix is built without IPv6 support.</dd> 
<dt><b>-6</b></dt> 
<dd>Connect to the server with IPv6. This option is not available when Postfix is built without IPv6 support.</dd> 
<dt><b>-A</b></dt> 
<dd>Don't abort when the server sends something other than the expected positive reply code.</dd> 
<dt><b>-c</b></dt> 
<dd>Display a running counter that is incremented each time an SMTP DATA command completes.</dd> 
<dt><b>-C </b><i>count</i></dt> 
<dd>When a host sends RESET instead of SYN|ACK, try <i>count</i> times before giving up. The default count is 1. Specify a larger count in order to work around a problem with TCP/IP stacks that send RESET when the listen queue is full.</dd> 
<dt><b>-d</b></dt> 
<dd>Don't disconnect after sending a message; send the next message over the same connection.</dd> 
<dt><b>-f </b><i>from</i></dt> 
<dd>Use the specified sender address (default: &lt;foo@my-hostname&gt;).</dd> 
<dt><b>-F </b><i>file</i></dt> 
<dd>Send the pre-formatted message header and body in the specified <i>file</i>, while prepending '.' before lines that begin with '.', and while appending CRLF after each line.</dd> 
<dt><b>-l </b><i>length</i></dt> 
<dd>Send <i>length</i> bytes as message payload. The length does not include message headers.</dd> 
<dt><b>-L</b></dt> 
<dd>Speak LMTP rather than SMTP.</dd> 
<dt><b>-m </b><i>message_count</i></dt> 
<dd>Send the specified number of messages (default: 1).</dd> 
<dt><b>-M </b><i>my-hostname</i></dt> 
<dd>Use the specified hostname or [address] in the HELO command and in the default sender and recipient addresses, instead of the machine hostname.</dd> 
<dt><b>-N</b></dt> 
<dd>Generate each recipient address by appending a number (a per-process recipient counter) to the recipient address localpart specified with the <b>-t</b> option. <p>Note: to use the number as an address extension, specify an explicit address delimiter at the end of the recipient localpart, as in &quot;<b>-t localpart+@domain</b>&quot; or &quot;<b>-t</b> <b>localpart+</b>&quot;, where &quot;<b>+</b>&quot; is a Postfix recipient address delimiter.</p> <p>Benefits:</p> </dd>
</dl> <ul> <li>A non-constant recipient address avoids an unrealistic 100% cache hit rate in clients of the Postfix trivial-rewrite service, better approximating performance under real-life work-loads.</li> <li>A fixed recipient address local-part with a non-constant address extension avoids the need to configure a large number of valid recipient addresses in the receiving Postfix server.</li>
</ul> <dl> 
<dt><b>-o</b></dt> 
<dd>Old mode: don't send HELO, and don't send message headers.</dd> 
<dt><b>-r </b><i>recipient_count</i></dt> 
<dd>Send the specified number of recipients per transaction (default: 1), and generate recipient addresses as described under the <b>-N</b> option.</dd> 
<dt><b>-R </b><i>interval</i></dt> 
<dd>Wait a random time (0 &lt;= n &lt;= <i>interval</i>) between messages. Suspending one thread does not affect other delivery threads.</dd> 
<dt><b>-s </b><i>session_count</i></dt> 
<dd>Run the specified number of SMTP sessions in parallel (default: 1).</dd> 
<dt><b>-S </b><i>subject</i></dt> 
<dd>Send mail with the named subject line (default: none).</dd> 
<dt><b>-t </b><i>to</i></dt> 
<dd>Use the specified recipient address (default: &lt;foo@my-hostname&gt;).</dd> 
<dt><b>-T </b><i>windowsize</i></dt> 
<dd>Override the default TCP window size. To work around broken TCP window scaling implementations, specify a value &gt; 0 and &lt; 65536.</dd> 
<dt><b>-v</b></dt> 
<dd>Make the program more verbose, for debugging purposes.</dd> 
<dt><b>-w </b><i>interval</i></dt> 
<dd>Wait a fixed time between messages. Suspending one thread does not affect other delivery threads.</dd> 
<dt>[<b>inet:</b>]<i>host</i>[:<i>port</i>]</dt> 
<dd>Connect via TCP to host <i>host</i>, port <i>port</i>. The default port is <b>smtp</b>.</dd> 
<dt><b>unix:</b><i>pathname</i></dt> 
<dd>Connect to the UNIX-domain socket at <i>pathname</i>.</dd>
</dl> <h2>BUGS</h2><p>No SMTP command pipelining support.</p> <h2>SEE ALSO</h2>
<pre>smtp-sink(1), SMTP/LMTP message dump</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>

---

title: "radclient(1)"
name: "radclient"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radclient/"
description: "radclient – send packets to a RADIUS server, show reply"
---

<p>radclient – send packets to a RADIUS server, show reply</p> <h2>SYNOPSIS</h2>
<pre><code>radclient [-4] [-6] [-b] [-c count] [-d raddb_directory] [-D dictionary_directory] [-f file] [-F] [-h] [-i id] [-n num_requests_per_second] [-p num_requests_in_parallel] [-q] [-r num_retries] [-s] [-S shared_secret_file] [-t timeout] [-v] [-x] server {acct|auth|status|coa|disconnect|auto} secret</code></pre><h2>DESCRIPTION</h2>
<p><b>radclient</b> is a radius client program. It can send arbitrary radius packets to a radius server, then shows the reply. It can be used to test changes you made in the configuration of the radius server, or it can be used to monitor if a radius server is up.</p>
<p><b>radclient</b> reads radius attribute/value pairs from it standard input, or from a file specified on the command line. It then encodes these attribute/value pairs using the dictionary, and sends them to the remote server.</p>
<p>The <i>User-Password</i> and <i>CHAP-Password</i> attributes are automatically encrypted before the packet is sent to the server.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-4</dt> 
<dd>Use IPv4 (default)</dd> 
<dt>-6</dt> 
<dd>Use IPv6</dd> 
<dt>-b</dt> 
<dd>Enforce the Blast RADIUS checks. All replies to an Access-Request packet must contain a Message-Authenticator as the first attribute. <p>For compatibility with old servers, this flag is not set by default. However, radclient still checks for the Blast RADIUS signature, and discards packets which match the attack.</p> </dd> 
<dt>-c <i>count</i></dt> 
<dd>Send each packet <i>count</i> times.</dd> 
<dt>-d <i>raddb_directory</i></dt> 
<dd>The directory that contains the user dictionary file. Defaults to <i>/etc/freeradius/3.0</i>.</dd> 
<dt>-D <i>dictionary_directory</i></dt> 
<dd>The directory that contains the main dictionary file. Defaults to <i>/usr/share/freeradius</i>.</dd> 
<dt>-f <i>file[:file]</i></dt> 
<dd>File to read the attribute/value pairs from. If this is not specified, they are read from stdin. This option can be specified multiple times, in which case packets are sent in order by file, and within each file, by first packet to last packet. A blank line separates logical packets within a file. If a pair of files separated by a colon is specified, the second file will be used to filter the responses to requests from the first. The number of requests and filters must be the same. A summary of filter results will be displayed if -s is passed.</dd> 
<dt>-F</dt> 
<dd>Print the file name, packet number and reply code.</dd> 
<dt>-h</dt> 
<dd>Print usage help information.</dd> 
<dt>-i <i>id</i></dt> 
<dd>Use <i>id</i> as the RADIUS request Id.</dd> 
<dt>-n <i>num_requests_per_second</i></dt> 
<dd>Try to send <i>num_requests_per_second</i>, evenly spaced. This option allows you to slow down the rate at which radclient sends requests. When not using -n, the default is to send packets as quickly as possible, with no inter-packet delays. <p>Due to limitations in radclient, this option does not accurately send the requested number of packets per second.</p> </dd> 
<dt>-p <i>num_requests_in_parallel</i></dt> 
<dd>Send <i>num_requests_in_parallel</i>, without waiting for a response for each one. By default, radclient sends the first request it has read, waits for the response, and once the response is received, sends the second request in its list. This option allows you to send many requests at simultaneously. Once <i>num_requests_in_parallel</i> are sent, radclient waits for all of the responses to arrive (or for the requests to time out), before sending any more packets. <p>This option permits you to discover the maximum load accepted by a RADIUS server.</p> </dd> 
<dt>-P <i>proto</i></dt> 
<dd>Use <i>proto</i> transport protocol (&quot;tcp&quot; or &quot;udp&quot;). Only available if FreeRADIUS is compiled with TCP transport support.</dd> 
<dt>-q</dt> 
<dd>Go to quiet mode, and do not print out anything.</dd> 
<dt>-r <i>num_retries</i></dt> 
<dd>Try to send each packet <i>num_retries</i> times, before giving up on it. The default is 10.</dd> 
<dt>-s</dt> 
<dd>Print out some summaries of packets sent and received.</dd> 
<dt>-S <i>shared_secret_file</i></dt> 
<dd>Rather than reading the shared secret from the command-line (where it can be seen by others on the local system), read it instead from <i>shared_secret_file</i>.</dd> 
<dt>-t <i>timeout</i></dt> 
<dd>Wait <i>timeout</i> seconds before deciding that the NAS has not responded to a request, and re-sending the packet. The default timeout is 3.</dd> 
<dt>-v</dt> 
<dd>Print out version information.</dd> 
<dt>-x</dt> 
<dd>Print out debugging information.</dd> 
<dt>server[:port]</dt> 
<dd>The hostname or IP address of the remote server. Optionally a UDP port can be specified. If no UDP port is specified, it is looked up in <i>/etc/services</i>. The service name looked for is <b>radacct</b> for accounting packets, and <b>radius</b> for all other requests. If a service is not found in <i>/etc/services</i>, 1813 and 1812 are used respectively. For coa and disconnect packets, port 3799 is used. <p>If a host name is specified, then radclient will do a DNS lookup, and use the A record to find the IP address of the RADIUS server. If there is no A record, then radclient will look for an AAAA record. If there is no AAAA record, an error will be produced.</p> <p>IPv6 addresses may be specified by surrounding it in square brackets. For example, [2002:c000:0201:0:0:0:0:0], or with a port, [2002:c000:0201:0:0:0:0:0]:18120.</p> <p>The RADIUS attributes read by <i>radclient</i> can contain the special attribute <b>Packet-Dst-IP-Address</b>. If this attribute exists, then that IP address is where the packet is sent, and the <b>server</b> specified on the command-line is ignored.</p> <p>If the RADIUS attribute list always contains the <b>Packet-Dst-IP-Address</b> attribute, then the <b>server</b> parameter can be given as <b>-</b>.</p> <p>The RADIUS attributes read by <i>radclient</i> can contain the special attribute <b>Packet-Dst-Port</b>. If this attribute exists, then that UDP port is where the packet is sent, and the <b>:port</b> specified on the command-line is ignored.</p>  </dd> 
<dt>acct | auth | status | coa | disconnect | auto</dt> 
<dd>Use <b>auth</b> to send an authentication packet (Access-Request), <b>acct</b> to send an accounting packet (Accounting-Request), <b>status</b> to send a status packet (Status-Server), or <b>coa</b> to send a CoA-Request, or <b>disconnect</b> to send a disconnection request. Instead of these values, you can also use a decimal code here. For example, code 12 is also <b>Status-Server</b>. <p>The RADIUS attributes read by <i>radclient</i> can contain the special attribute <b>Packet-Type</b>. If this attribute exists, then that type of packet is sent, and the <i>type</i> specified on the command-line is ignored.</p> <p>If the RADIUS attribute list always contains the <b>Packet-Type</b> attribute, then the <b>type</b> parameter can be given as <b>auto</b>.</p>  </dd> 
<dt>secret</dt> 
<dd>The shared secret for this client. It needs to be defined on the radius server side too, for the IP address you are sending the radius packets from.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>A sample session that queries the remote server for <i>Status-Server</i> (not all servers support this, but FreeRADIUS has configurable support for it).</p> 
<pre>$ echo &quot;Message-Authenticator = 0x00&quot; | radclient 192.0.2.42 status s3cr3t
Sending request to server 192.0.2.42, port 1812.
radrecv: Packet from host 192.0.2.42 code=2, id=140, length=54
    Reply-Message = &quot;FreeRADIUS up 21 days, 02:05&quot;</pre>
  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radiusd/">radiusd</a>(8),</p> <h2>AUTHORS</h2>
<p>Miquel van Smoorenburg, miquels@cistron.nl. Alan DeKok &lt;aland@freeradius.org&gt;</p>

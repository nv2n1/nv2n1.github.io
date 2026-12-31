---

title: "ldns-notify(1)"
name: "ldns-notify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldns-notify/"
description: "ldns-notify – notify DNS servers that updates are available"
---

<p>ldns-notify – notify DNS servers that updates are available</p> <h2>SYNOPSIS</h2>
<pre><code>ldns-notify [options] -z zone servers</code></pre><h2>DESCRIPTION</h2>
<p><b>ldns-notify</b> sends a NOTIFY message to DNS servers. This tells them that an updated zone is available at the master servers. It can perform TSIG signatures and it can add a SOA serial number of the updated zone. If a server already has that serial number it will disregard the message.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-z zone</b></dt> 
<dd>The zone that is updated.  </dd> 
<dt><b>-I address</b></dt> 
<dd>Source IP to send query from.  </dd> 
<dt><b>-h</b></dt> 
<dd>Show usage and exit  </dd> 
<dt><b>-v</b></dt> 
<dd>Show the version and exit  </dd> 
<dt><b>-s serial</b></dt> 
<dd>Append a SOA record indicating the serial number of the updated zone.  </dd> 
<dt><b>-p port</b></dt> 
<dd>Use port as destination port (default the DNS port 53) for the UDP packets.  </dd> 
<dt><b>-y key:data[:algo] </b></dt> 
<dd>Use the given TSIG key and base64-data, and optionally an algorithm to sign the NOTIFY. The algorithm defaults to hmac-md5.sig-alg.reg.int.  </dd> 
<dt><b>-d</b></dt> 
<dd>Print verbose debug information. The query that is sent and the query that is received.  </dd> 
<dt><b>-r num</b></dt> 
<dd>Specify the maximum number of retries before notify gives up trying to send the UDP packet.  </dd>
</dl> <h2>EXIT CODE</h2>
<p>The program exits with a 0 exit code if all servers replied an acknowledgement to the notify message, and a failure exit code otherwise.</p>
 <h2>AUTHOR</h2>
<p>Written by the ldns team as an example for ldns usage.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dns-team@nlnetlabs.nl&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

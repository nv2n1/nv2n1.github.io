---
title: "protocols.cfg(5)"
name: "protocols-cfg"
section: "5"
letter: "p"
url: "/docs/linux/man/5-protocols-cfg/"
description: "protocols.cfg – Configuration of TCP network services"
---

<p>protocols.cfg – Configuration of TCP network services</p>
 <h2>SYNOPSIS</h2>
<pre><code>$XYMONHOME/etc/protocols.cfg</code></pre><h2>DESCRIPTION</h2>
<p><b>protocols.cfg</b> contains definitions of how <i>xymonnet(1)</i> should test a TCP-based network service (i.e. all common network services except HTTP and DNS). For each service, a simple dialogue can be defined to check that the service is functioning normally, and optional flags determine if the service has e.g. a banner or requires SSL- or telnet-style handshaking to be tested.</p>
 <h2>FILE FORMAT</h2>
<p>protocols.cfg is a text file. A simple service definition for the SMTP service would be this:</p>
<p> <br/> [smtp] <br/> send &quot;mail\r\nquit\r\n&quot; <br/> expect &quot;220&quot; <br/> options banner</p>
<p>This defines a service called &quot;smtp&quot;. When the connection is first established, xymonnet will send the string &quot;mail\r\nquit\r\n&quot; to the service. It will then expect a response beginning with &quot;220&quot;. Any data returned by the service (a so-called &quot;banner&quot;) will be recorded and included in the status message.</p>
<p>The full set of commands available for the protocols.cfg file are:</p>

<dl> 
<dt>[NAME]</dt> 
<dd>Define the name of the TCP service, which will also be the column-name in the resulting display on the test status. If multiple tests share a common definition (e.g. ssh, ssh1 and ssh2 are tested identically), you may list these in a single &quot;[ssh|ssh1|ssh2]&quot; definition, separating each service-name with a pipe-sign.  </dd> 
<dt>send STRING</dt> 
 
<dt>expect STRING</dt> 
<dd>Defines the strings to send to the service after a connection is established, and the response that is expected. Either of these may be omitted, in which case <i>xymonnet(1)</i> will simply not send any data, or match a response against anything. <p>The send- and expect-strings use standard escaping for non-printable characters. &quot;\r&quot; represents a carriage-return (ASCII 13), &quot;\n&quot; represents a line-feed (ASCII 10), &quot;\t&quot; represents a TAB (ASCII 8). Binary data is input as &quot;\xNN&quot; with NN being the hexadecimal value of the byte.</p>  </dd> 
<dt>port NUMBER</dt> 
<dd>Define the default TCP port-number for this service. If no portnumber is defined, <i>xymonnet(1)</i> will attempt to lookup the portnumber in the standard /etc/services file.  </dd> 
<dt>options option1[,option2][,option3]</dt> 
<dd>Defines test options. The possible options are <br/> banner - include received data in the status message <br/> ssl - service uses SSL so perform an SSL handshake <br/> telnet - service is telnet, so exchange telnet options   </dd>
</dl> <h2>FILES</h2>
<p><b>$XYMONHOME/etc/protocols.cfg</b></p>
 <h2>SEE ALSO</h2>
<p>xymonnet(1)</p>

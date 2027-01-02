---
title: "xymonclient.cfg(5)"
name: "xymonclient-cfg"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xymonclient-cfg/"
description: "xymonclient.cfg – Xymon client environment variables"
---

<p>xymonclient.cfg – Xymon client environment variables</p>
 <h2>DESCRIPTION</h2>
<p>Xymon programs use multiple environment variables beside the normal set of variables. For the Xymon client, the environment definitions are stored in the ~xymon/client/etc/xymonclient.cfg file. Each line in this file is of the form <b>NAME=VALUE</b> and defines one environment variable NAME with the value VALUE.</p>
 <h2>SETTINGS</h2>
<dl> 
<dt>XYMSRV</dt> 
<dd>The IP-address used to contact the Xymon server. Default: Chosen when the Xymon client was compiled.  </dd> 
<dt>XYMSERVERS</dt> 
<dd>List of IP-addresses of Xymon servers. Data will be sent to all of the servers listed here. This setting is only used if XYMSRV=0.0.0.0.  </dd> 
<dt>XYMONDPORT</dt> 
<dd>The port number for used to contact the Xymon server. Default: 1984.  </dd> 
<dt>XYMONHOME</dt> 
<dd>The Xymon client top-level directory. Default: The $XYMONCLIENTHOME setting inherited from the &quot;runclient.sh&quot; script which starts the Xymon client.  </dd> 
<dt>XYMONCLIENTLOGS</dt> 
<dd>The directory for the Xymon clients' own log files. Default: $XYMONHOME/logs  </dd> 
<dt>XYMONTMP</dt> 
<dd>Directory used for temporary files. Default: $XYMONHOME/tmp/  </dd> 
<dt>XYMON</dt> 
<dd>Full path to the <i>xymon(1)</i> client program. Default: $XYMONHOME/bin/xymon.  </dd> 
<dt>Commands</dt> 
<dd>Many extension scripts expect a series of environment variables to point at various system utilities. These are included in the file when the client is built.  </dd>
</dl> <h2>INHERITED SETTINGS</h2>
<p>Some environment variables are inherited from the &quot;runclient.sh&quot; script which launches the Xymon client:</p>

<dl> 
<dt>MACHINEDOTS</dt> 
<dd>The hostname of the local system. Default: Taken from &quot;uname -n&quot;.  </dd> 
<dt>MACHINE</dt> 
<dd>The hostname of the local system, with dots replaced by commas. For compatibility with Big Brother extension scripts.  </dd> 
<dt>SERVEROSTYPE</dt> 
<dd>The operating system of the local system, in lowercase. Default: taken from &quot;uname -s&quot;.  </dd> 
<dt>XYMONCLIENTHOME</dt> 
<dd>The top-level directory for the Xymon client. Default: The location of the &quot;runclient.sh&quot; script.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(7)</p>

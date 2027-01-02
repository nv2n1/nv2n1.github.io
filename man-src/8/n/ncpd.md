---
title: "ncpd(8)"
name: "ncpd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ncpd/"
description: "ncpd – Daemon which handles the serial link to a Psion"
---

<p>ncpd – Daemon which handles the serial link to a Psion</p> <h2>SYNOPSIS</h2>
<pre><code>ncpd [-V] [-h] [-v log-class] [-d] [-e] [-p [host:]port] [-s device] [-b baud-rate] [long-options]</code></pre><h2>DESCRIPTION</h2>
<p>ncpd is the daemon which handles the serial link to your Psion. It listens at port 7501 for local connections and provides basic PLP/NCP services for plpfuse and plpftp and other front-ends. It auto-connects to the psion, even after unplugging/switching off therefore it can run all the time if you can dedicate a serial device to it.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display the version and exit</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help text and exit.</dd> 
<dt><b>-e, --autoexit</b></dt> 
<dd>Exit automatically if the device is disconnected.</dd> 
<dt><b>-v, --verbose=</b><i>log-class</i></dt> 
<dd>Increase the logging level of the program. the possible values for log-class are:</dd>
</dl> <dl> 
<dt><i>nl</i></dt> 
<dd>Set NCP debug level to LOG</dd> 
<dt><i>nd</i></dt> 
<dd>Set NCP debug level to DEBUG</dd> 
<dt><i>ll</i></dt> 
<dd>Set Link debug level to LOG</dd> 
<dt><i>ld</i></dt> 
<dd>Set Link debug level to DEBUG</dd> 
<dt><i>pl</i></dt> 
<dd>Set Packet debug level to LOG</dd> 
<dt><i>pd</i></dt> 
<dd>Set Packet debug level to DEBUG</dd> 
<dt><i>ph</i></dt> 
<dd>Set Packet debug level to HANDSHAKE</dd> 
<dt><i>m</i></dt> 
<dd>Set overall debug level to verbose</dd> 
<dt><i>all</i></dt> 
<dd>Turn on all the above logging on.</dd>
</dl> <dl> 
<dt><b>-d, --dontfork</b></dt> 
<dd>Do not background the daemon.</dd> 
<dt><b>-p, --port=[</b><i>host:</i><b>]</b><i>port</i></dt> 
<dd>Specify the port to listen on - by default the value for the host is 127.0.0.1 and the value for the port is looked up in /etc/services using the key <b>psion/tcp.</b> If it is not found there, a default value of 7501 is used.</dd> 
<dt><b>-s, --serial=</b><i>device</i></dt> 
<dd>Specify the serial device to use to connect to the Psion - this defaults to /dev/ttyS0</dd> 
<dt><b>-b, --baudrate=</b><i>baud-rate</i></dt> 
<dd>Specify the baud rate to use for the serial connection. If the word <b>auto</b> is specified, ncpd cycles through baud-rates of 115200, 57600, 38400, 19200 and 9600 baud. Default setting is auto.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>plpfuse(8), plpprintd(8), plpftp(1), sisinstall(1)</p>
 <h2>AUTHOR</h2>
<p>Fritz Elfert <br/> Heavily based on p3nfsd by Rudolf Koenig (rfkoenig@immd4.informatik.uni-erlangen.de) and plp_1_7 by Philip Proudman (phil@proudman51.freeserve.co.uk) <br/> Patches from Matt Gumbley (matt@gumbley.demon.co.uk) <br/> Man page by John Lines (john+plpman@paladin.demon.co.uk)</p>

---
title: "comitup-cli(1)"
name: "comitup-cli"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comitup-cli/"
description: "comitup-cli – command-line interface for comitup network management"
---

<p>comitup-cli – command-line interface for comitup network management</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>$ `comitup-cli [cmd ...]`
State: HOTSPOT
Connection: hotspot-123
Points:
    1: MyAccessPoint
    2: HisAccessPoint
Available Commands:
    (r)eload
    (q)uit
    connect to (&lt;n&gt;)
    [l]ocate the device
    [x] Factory reset (no warning)
command?:
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The <b>comitup-cli</b> utility provides access to the comitup(8) D-Bus interface. It is intended to serve as a debug tool, and a source code example for connecting to the interface.</p>
<p>If an argument is provided, a one-shot command is attempted. Oherwise, the program goes into an interpretive mode.</p>
<p>If the comitup(8) service is not running, <b>comitup-cli</b> will immediately exit.</p> <h3>Command-Mode Display:</h3>
<dl> 
<dt>•</dt> 
<dd><b>State</b></dd>
</dl> <p>The <b>comitup</b> states are <b>HOTSPOT</b>, <b>CONNECTING</b>, and <b>CONNECTED</b>.</p>
<p>In the <b>HOTSPOT</b> mode, <b>comitup</b> creates a wifi hotspot with the name <b>comitup-&lt;nnn&gt;</b>, where &lt;nnn&gt; is a persistent number.</p>
<p>Once in <b>HOTSPOT</b> mode, the system will occasionally (~3 min) cycle through available defined connections, by transitioning to the <b>CONNECTING</b> mode. The Access Point list is updated by this process. Any command issued by <b>comitup-cli</b> will cause the next timeout instance to be skipped.</p>
<p>If any other devices are connected to the Comitup hotspot, the periodic attempt is skipped, to avoid interrupting service to those devices.</p>
<p>Once a connection is established, the system will be in the <b>CONNECTED</b> mode. If the connection is lost, failed, or deleted, the system will transition back to the <b>HOTSPOT</b> state.</p> <dl> 
<dt>•</dt> 
<dd><b>Connection</b></dd>
</dl> <p>The ssid of the current active connection.</p> <dl> 
<dt>•</dt> 
<dd><b>Points</b></dd>
</dl> <p>While in the <b>HOTSPOT</b> mode, <b>comitup-cli</b> will list the currently-visible access points, by ssid. Access points with the strongest signal are sorted to the top of the list. The entries are numbered, for use with the <b>connect</b> command.</p> <h3>Commands</h3>
<dl> 
<dt>•</dt> 
<dd><b>r</b> - <b>Reload</b></dd>
</dl> <p>Refresh the displayed state, mode, and list of access points.</p> <dl> 
<dt>•</dt> 
<dd><b>q</b> - <b>Quit</b></dd>
</dl> <p>Exit <b>comitup.cli</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>d</b> - <b>Delete connection</b></dd>
</dl> <p>Delete the configuration information for the current wifi connection. This will cause <b>comitup</b> to transition to the <b>HOTSPOT</b> mode.</p>
<p>This command is not available in the <b>HOTSPOT</b> mode.</p> <dl> 
<dt>•</dt> 
<dd><b>&lt;n&gt;</b> - <b>Connect to access point &lt;n&gt;</b></dd>
</dl> <p>Define a connection for the selected access point, and then attempt to connect.</p>
<p>This command is only available in the <b>HOTSPOT</b> mode.</p> <dl> 
<dt>•</dt> 
<dd><b>m</b> - <b>Manual connection</b></dd>
</dl> <p>Enter an SSID manually.</p> <dl> 
<dt>•</dt> 
<dd><b>i</b> - <b>Get information</b></dd>
</dl> <p>Return the comitup version and host name for the current instance.</p> <dl> 
<dt>•</dt> 
<dd><b>l</b> - <b>Locate</b></dd>
</dl> <p>Locate the headless Raspberry Pi running Comitup by blinking the front green LED once.</p> <dl> 
<dt>•</dt> 
<dd><b>n</b> - <b>reName</b></dd>
</dl> <p>Change the name of the host, Comitup ap_name, and comitup mdns domain name. This also adds an entry in `hosts'. This causes Comitup to restart, and the cli session to end.</p> <dl> 
<dt>•</dt> 
<dd><b>x</b> - <b>Factory Reset</b></dd>
</dl> <p>Remove all defined WiFi connections, and restart the service. There is no confirmation requested. This will terminate the interpreter session. Note that <i>enable_nuke</i> must be enabled in <i>comitup.conf</i> for this to succeed.</p> <h3>COPYRIGHT</h3>
<p>Comitup is Copyright (C) 2016-2019 David Steele &lt;steele@debian.org&gt;</p> <h3>SEE ALSO</h3>
<p>comitup(8), comitup-conf(5), comitup-web(8), comitup-watch(1)</p>

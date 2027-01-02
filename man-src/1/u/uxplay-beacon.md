---
title: "uxplay-beacon(1)"
name: "uxplay-beacon"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uxplay-beacon/"
description: "uxplay-beacon.py – Python (>= 3.6) script for a Bluetooth LE Service-Discovery beacon."
---

<p>uxplay-beacon.py – Python (&gt;= 3.6) script for a Bluetooth LE Service-Discovery beacon.</p> <h2>SYNOPSIS</h2>
<pre><code>uxplay-beacon.py [BlueIO] [ -h, --help] + more options.</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>UxPlay 1.73.6: Standalone Python Script for Bluetooth LE Service Discovery</dt> 
<dd> <pre>Modules for BLE support:
BlueZ: (Linux, with D-Bus)
winrt: (Windows)
BleuIO: (for a BleuIO USB serial device, all platforms, including macOS).
HCI: Use Host Controller Interface (Linux/*BSD, needs elevated privileges)
The best choice for host platform is made unless option BleuIO or HCI is used.</pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>&lt;module&gt;</b> Force use of non-default &lt;module&gt; = [<b>BleuIO</b>,<b>HCI</b>]</b></dt> 
 
<dt><b>--file</b> fn Specify configuration file (default: ~/.uxplay.beacon)</dt> 
 
<dt><b>--path</b> fn Specify a non-default Bluetooth LE data file used by uxplay</dt> 
 
<dt><b>--ipv4</b> ip Override automatically-found ipv4 address for contacting UxPlay</dt> 
 
<dt><b>--advmin</b> x Minimum Advertising interval in msecs (&gt;= 100)</dt> 
 
<dt><b>--advmax</b> y Maximum Advertising interval in msecs (&gt;= advmin, &lt;= 102400)</dt> 
 
<dt><b>--index</b> x Used to distinguish different instances of BlueZ beacons</dt> 
 
<dt><b>--device</b> p Specify an address for a required device</dt> 
 
<dt><b> -h, --help</b> Show help text.</dt> 

</dl> <h2>FILES</h2>
<p>Options in configuration file are applied first (command-line options may modify them).</p>
<dl> 
<dt>Format: one option per line, with initial &quot;--&quot;; lines beginning with &quot;#&quot; ignored.</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Various, see website or distribution.</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>Various, see website or distribution. License: GPL v3+:</dt> 
 
<dt>GNU GPL version 3 or later. (some parts LGPL v.2.1+ or MIT).</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Website: &lt;https://github.com/FDH2/UxPlay&gt;</dt> 

</dl>

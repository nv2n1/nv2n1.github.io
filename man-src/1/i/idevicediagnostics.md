---

title: "idevicediagnostics(1)"
name: "idevicediagnostics"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicediagnostics/"
description: "idevicediagnostics – Interact with the diagnostics interface of a device."
---

<p>idevicediagnostics – Interact with the diagnostics interface of a device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicediagnostics [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Interact with the diagnostics interface of a device which allows one to retrieve all kinds of information including diagnostics data, mobilegestalt data, remote access to the IORegistry and certain commands like restart, shutdown and sleep. Only available for iOS 4 and later. Accessing IORegistry is only supported on iOS 5 and later.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>diagnostics [TYPE]</b></dt> 
<dd>print diagnostics information from device optionally by TYPE. This includes &quot;All&quot;, &quot;WiFi&quot;, &quot;GasGauge&quot; or &quot;NAND&quot;. Default is &quot;All&quot;.</dd> 
<dt><b>mobilegestalt KEY [...]</b></dt> 
<dd>print values of mobilegestalt keys passed as arguments after the command and separated by a space.</dd> 
<dt><b>ioreg [PLANE]</b></dt> 
<dd>print IORegistry of device, optionally by PLANE like &quot;IODeviceTree&quot;, &quot;IOPower&quot; <br/> or &quot;IOService&quot;. Only available on iOS 5 and later.</dd> 
<dt><b>shutdown</b></dt> 
<dd>shutdown device</dd> 
<dt><b>restart</b></dt> 
<dd>restart device</dd> 
<dt><b>sleep</b></dt> 
<dd>put device into sleep mode which also disconnects it from the host.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>

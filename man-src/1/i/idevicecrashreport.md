---

title: "idevicecrashreport(1)"
name: "idevicecrashreport"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicecrashreport/"
description: "idevicecrashreport – Retrieve crash reports from a device."
---

<p>idevicecrashreport – Retrieve crash reports from a device.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicecrashreport [OPTIONS] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>Simple utility to move crash reports from a device to a local directory.</p>
<p>The utility outputs lines prefixed with either &quot;Link:&quot;, &quot;Copy:&quot; or &quot;Move:&quot; depending on whether a symlink was created, a file was copied or moved from the device to the target DIRECTORY.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>Target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>Connect to network device.</dd> 
<dt><b>-e, --extract</b></dt> 
<dd>Extract raw crash report into separate '.crash' files.</dd> 
<dt><b>-k, --keep</b></dt> 
<dd>Copy but do not remove crash reports from device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable communication debugging.</dd> 
<dt><b>-f, --filter NAME</b></dt> 
<dd>Filter crash reports by NAME (case sensitive)</dd> 
<dt><b>--remove-all</b></dt> 
<dd>Remove all crash log files without copying. Can be used with <b>-f</b> to only remove matching files.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Szulecki</p>
<p>Nikias Bassen</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>

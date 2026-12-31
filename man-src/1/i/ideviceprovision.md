---

title: "ideviceprovision(1)"
name: "ideviceprovision"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ideviceprovision/"
description: "ideviceprovision – Manage provisioning profiles on a device."
---

<p>ideviceprovision – Manage provisioning profiles on a device.</p> <h2>SYNOPSIS</h2>
<pre><code>ideviceprovision [OPTIONS] COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>Manage provisioning profiles on a device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-x, --xml</b></dt> 
<dd>print XML output when using the 'dump' command.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>install FILE</b></dt> 
<dd>Install the provisioning profile specified by FILE. A valid &quot;.mobileprovision&quot; file is expected.</dd> 
<dt><b>list</b></dt> 
<dd>Get a list of all provisioning profiles on the device.</dd> 
<dt><b>copy PATH</b></dt> 
<dd>Retrieves all provisioning profiles from the device and stores them into the existing directory specified by PATH. The files will be stored as &quot;UUID.mobileprovision&quot;.</dd> 
<dt><b>remove UUID</b></dt> 
<dd>Removes the provisioning profile identified by UUID.</dd> 
<dt><b>dump FILE</b></dt> 
<dd>Prints detailed information about the provisioning profile specified by FILE.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Nikias Bassen</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>

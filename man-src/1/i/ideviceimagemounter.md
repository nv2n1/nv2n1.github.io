---

title: "ideviceimagemounter(1)"
name: "ideviceimagemounter"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ideviceimagemounter/"
description: "ideviceimagemounter – Mount, list, or unmount a disk image on the device."
---

<p>ideviceimagemounter – Mount, list, or unmount a disk image on the device.</p> <h2>SYNOPSIS</h2>
<pre><code>ideviceimagemounter [OPTIONS] COMMAND [COMMAND OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Mount, list, or unmount a disk image on the device.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>mount PATH</b></dt> 
<dd>Mount the developer disk image at PATH. For iOS 17+, PATH is a directory containing a .dmg image, a BuildManifest.plist, and a Firmware sub-directory. <p>For older versions PATH is a .dmg filename with a .dmg.signature file in the same directory, or with another parameter pointing to a file elsewhere.</p> </dd> 
<dt><b>list</b></dt> 
<dd>List mounted disk images.</dd> 
<dt><b>unmount PATH</b></dt> 
<dd>Unmount the image mounted at PATH.</dd> 
<dt><b>devmodestatus</b></dt> 
<dd>Query the developer mode status (iOS 16+)  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-t, --imagetype NAME</b></dt> 
<dd>the image type to use, default is 'Developer'</dd> 
<dt><b>-x, --xml</b></dt> 
<dd>use XML output</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Nikias Bassen</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>

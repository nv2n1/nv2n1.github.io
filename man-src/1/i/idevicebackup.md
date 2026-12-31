---

title: "idevicebackup(1)"
name: "idevicebackup"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicebackup/"
description: "idevicebackup – Create or restore backup for devices."
---

<p>idevicebackup – Create or restore backup for devices.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicebackup [OPTIONS] CMD [DIRECTORY]</code></pre><h2>DESCRIPTION</h2>
<p>Create or restore backup in/from the specified directory.</p>
<p><b>NOTE</b>: This tool is outdated. See <a href="/docs/linux/man/1-idevicebackup2/">idevicebackup2</a>(1) for an updated tool.</p>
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
<dt><b>backup</b></dt> 
<dd>saves a device backup into DIRECTORY.</dd> 
<dt><b>restore</b></dt> 
<dd>restores a device backup from DIRECTORY.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
<p>Nikias Bassen</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-idevicebackup2/">idevicebackup2</a>(1)</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>

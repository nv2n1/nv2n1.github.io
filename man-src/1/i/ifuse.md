---

title: "ifuse(1)"
name: "ifuse"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifuse/"
description: "ifuse – Mount directories of an iOS device locally using fuse."
---

<p>ifuse – Mount directories of an iOS device locally using fuse.</p> <h2>SYNOPSIS</h2>
<pre><code>ifuse MOUNTPOINT [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Mount directories of an iOS device locally using fuse. By default the media directory is mounted, options allow to also mount the sandbox container of an app, an app's documents folder or even the root filesystem on jailbroken devices.</p>
<p>Example:</p>
<p>$ ifuse /media/iPhone --root</p>
<p>This mounts the root filesystem of the first attached device on this computer in the directory /media/iPhone.</p>
<p>Regular users are able to unmount fuse mounts using &quot;fusermount -u MOUNTPOINT&quot;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o opt,[opt...]</b></dt> 
<dd>mount options.</dd> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>mount specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>print usage information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>print version.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable libimobiledevice communication debugging.</dd> 
<dt><b>--documents APPID</b></dt> 
<dd>mount 'Documents' folder of app identified by APPID.</dd> 
<dt><b>--container APPID</b></dt> 
<dd>mount sandbox root of an app identified by APPID.</dd> 
<dt><b>--list-apps</b></dt> 
<dd>list installed apps that have file sharing enabled.</dd> 
<dt><b>--root</b></dt> 
<dd>mount root file system (jailbroken device required).  </dd>
</dl> <h2>AUTHOR</h2>
<p>Julien Lavergne (man page)</p>
<p>Martin Szulecki</p>
<p>Matt Colyer</p>
<p>Nikias Bassen</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fusermount/">fusermount</a>(1)</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/ifuse</p>

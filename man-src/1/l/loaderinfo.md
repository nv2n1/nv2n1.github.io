---

title: "loaderinfo(1)"
name: "loaderinfo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loaderinfo/"
description: "loaderinfo – report SCSI tape device info"
---

<p>loaderinfo – report SCSI tape device info</p> <h2>SYNOPSIS</h2>
<pre><code>loaderinfo -f &lt;scsi-generic-device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>loaderinfo</b> command reads various information from SCSI tape loaders. Its intended use is for high-level programs that are trying to decide what the capabilities of a device are.</p>
<p>The following are printed:</p>
<dl> 
<dt><b>Element Address Assignment Page:</b></dt> 
<dd>This tells how many elements are in the loader, and what their raw hardware addresses are.  </dd> 
<dt><b>Transport Geometry Descriptor Page:</b></dt> 
<dd>Will display whether media is invertible or not (usable with some optical jukeboxes for detirmining whether to &quot;flip&quot; media after writing to the first side).  </dd> 
<dt><b>Device Capabilities Page</b></dt> 
<dd>Currently will only display whether we can transfer between slots (i.e. whether 'mtx transfer' works).  </dd> 
<dt><b>Inquiry Page</b></dt> 
<dd>Aside from the normal inquiry info, will also print out whether we have a bar code reader (for loaders that support the Exabyte extension for reporting presence of said reader).   </dd>
</dl> <h2>OPTIONS</h2>
<p>The first argument, given following <b>-f</b> , is the SCSI generic device corresponding to your tape loader. Consult your operating system's documentation for more information (for example, under Linux these are generally start at /dev/sg0 under FreeBSD these start at /dev/pass0).</p>
<p>Under FreeBSD, 'camcontrol devlist' will tell you what SCSI devices you have, along with which 'pass' device controls them. Under Linux, the command <b>lsscsi --generic</b> will tell you what SCSI devices you have. Under Solaris 8, <b>find /devices -name '*changer*'</b> will display the device names for your attached changers. Make sure to configure your 'sgen' driver first.</p>
 <h2>BUGS AND LIMITATIONS</h2>
<p>This program has only been tested on Linux with a limited number of loaders (Ecrix Autopack, Exabyte 220, IBM TS3100).</p> <h2>AVAILABILITY</h2>
<p><b>loaderinfo</b> is currently being maintained by Robert Nelson &lt;robertnelson@users.sourceforge.net&gt; as part of the 'mtx' suite of programs. The 'mtx' home page is http://mtx.sourceforge.net and the actual code is currently available there and via SVN from http://sourceforge.net/projects/mtx.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mt/">mt</a></b>(1),<b><a href="/docs/linux/man/1-tapeinfo/">tapeinfo</a></b>(1),<b><a href="/docs/linux/man/1-mtx/">mtx</a></b>(1)</p>

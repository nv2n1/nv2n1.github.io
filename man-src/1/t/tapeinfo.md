---

title: "tapeinfo(1)"
name: "tapeinfo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tapeinfo/"
description: "tapeinfo – report SCSI tape device info"
---

<p>tapeinfo – report SCSI tape device info</p> <h2>SYNOPSIS</h2>
<pre><code>tapeinfo -f &lt;scsi-generic-device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tapeinfo</b> command reads various information from SCSI tape drives that is not generally available via most vendors' tape drivers. It issues raw commands directly to the tape drive, using either the operating system's SCSI generic device ( e.g. /dev/sg0 on Linux, /dev/pass0 on FreeBSD) or the raw SCSI I/O ioctl on a tape device on some operating systems.</p>
<p>One good time to use 'tapeinfo' is immediately after a tape i/o operation has failed. On tape drives that support HP's 'tapealert' API, 'tapeinfo' will report a more exact description of what went wrong.</p>
<p>Do be aware that 'tapeinfo' is not a substitute for your operating system's own 'mt' or similar tape driver control program. It is intended to supplement, not replace, programs like 'mt' that access your operating system's tape driver in order to report or set information.</p> <h2>OPTIONS</h2>
<p>The first argument, given following <b>-f</b> , is the SCSI generic device corresponding to your tape drive. Consult your operating system's documentation for more information (for example, under Linux these are generally start at /dev/sg0 under FreeBSD these start at /dev/pass0).</p>
<p>Under FreeBSD, <b>camcontrol devlist</b> will tell you what SCSI devices you have, along with which 'pass' device controls them. Under Linux, the command <b>lsscsi --generic</b> will tell you what SCSI devices you have.</p>
 <h2>BUGS AND LIMITATIONS</h2>
<p>This program has only been tested on Linux with a limited number of tape drives (HP DDS4, Seagate AIT, IBM LTO-6).</p> <h2>AVAILABILITY</h2>
<p><b>tapeinfo</b> is currently being maintained by Robert Nelson &lt;robertnelson@users.sourceforge.net&gt; as part of the 'mtx' suite of programs. The 'mtx' home page is http://mtx.sourceforge.net and the actual code is currently available there and via SVN from http://sourceforge.net/projects/mtx.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mt/">mt</a></b>(1),<b><a href="/docs/linux/man/1-mtx/">mtx</a></b>(1),<b><a href="/docs/linux/man/1-scsitape/">scsitape</a></b>(1),<b><a href="/docs/linux/man/1-scsieject/">scsieject</a></b>(1),<b><a href="/docs/linux/man/1-loaderinfo/">loaderinfo</a></b>(1)</p>

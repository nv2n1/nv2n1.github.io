---

title: "sane-find-scanner(1)"
name: "sane-find-scanner"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sane-find-scanner/"
description: "sane-find-scanner – find SCSI and USB scanners and their device files"
---

<p>sane-find-scanner – find SCSI and USB scanners and their device files</p> <h2>SYNOPSIS</h2>
<pre><code>sane-find-scanner [-?|-h|--help]
    [-v] [-q] [-p] [-f] [-F filename]
    [devname]</code></pre><h2>DESCRIPTION</h2>
<p><b>sane-find-scanner</b> is a command-line tool to find SCSI and USB scanners and determine their UNIX device files. Its primary aim is to make sure that scanners can be detected by SANE backends.</p>
<p>For <b>SCSI</b> scanners, it checks the default generic SCSI device files (e.g., <i>/dev/sg0</i>) and <i>/dev/scanner</i>. The test is done by sending a SCSI inquiry command and looking for a device type of &quot;scanner&quot; or &quot;processor&quot; (some old HP scanners seem to send &quot;processor&quot;). So <b>sane-find-scanner</b> will find any SCSI scanner connected to those default device files even if it isn't supported by any SANE backend.</p>
<p>For <b>USB</b> scanners, first the USB kernel scanner device files (e.g. <i>/dev/usb/scanner0</i>, <i>/dev/usb/scanner</i>, and <i>/dev/usbscanner</i>) are tested. The files are opened and the vendor and device ids are determined, if the operating system supports this feature. Currently USB scanners are only found this way if they are supported by the Linux scanner module or the FreeBSD or OpenBSD uscanner driver. After that test, <b>sane-find-scanner</b> tries to scan for USB devices found by the USB library libusb (if available). There is no special USB class for scanners, so the heuristics used to distinguish scanners from other USB devices is not perfect. <b>sane-find-scanner</b> also tries to find out the type of USB chip used in the scanner. If detected, it will be printed after the vendor and product ids. <b>sane-find-scanner</b> will even find USB scanners, that are not supported by any SANE backend.</p>
<p><b>sane-find-scanner</b> won't find most parallel port scanners, or scanners connected to proprietary ports. Some <b>parallel port</b> scanners may be detected by <i>sane-find-scanner -p .</i> At the time of writing this will only detect Mustek parallel port scanners.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Prints a short usage message.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output. If used once, <b>sane-find-scanner</b> shows every device name and the test result. If used twice, SCSI inquiry information and the USB device descriptors are also printed.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet. Print only the devices, no comments.</dd> 
<dt><b>-p</b></dt> 
<dd>Probe parallel port scanners.</dd> 
<dt><b>-f</b></dt> 
<dd>Force opening all explicitly given devices as SCSI and USB devices. That's useful if <b>sane-find-scanner</b> is wrong in determining the device type.</dd> 
<dt><b>-F filename</b></dt> 
<dd>filename is a file that contains USB descriptors in the format of /proc/bus/usb/devices as used by Linux. <b>sane-find-scanner</b> tries to identify the chipset(s) of all USB scanners found in such a file. This option is useful for developers when the output of <i>cat /proc/bus/usb/devices</i> is available but the scanner itself isn't.</dd> 
<dt><b>devname</b></dt> 
<dd>Test device file &quot;devname&quot;. No other devices are checked if devname is given.</dd>
</dl> <h2>EXAMPLE</h2>
<p><i>sane-find-scanner -v</i> <br/> Check all SCSI and USB devices for available scanners and print a line for every device file.</p>
<p><i>sane-find-scanner /dev/scanner</i> <br/> Look for a (SCSI) scanner only at /dev/scanner and print the result.</p>
<p><i>sane-find-scanner -p</i> <br/> Probe for parallel port scanners.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b>sane-&quot;backendname&quot;</b>(5)</p>
 <h2>AUTHOR</h2>
<p>Oliver Rauch, Henning Meier-Geinitz and others</p> <h2>SUPPORTED PLATFORMS</h2>
<p>USB support is limited to Linux (kernel, libusb), FreeBSD (kernel, libusb), NetBSD (libusb), OpenBSD (kernel, libusb). Detecting the vendor and device ids only works with Linux or libusb.</p>
<p>SCSI support is available on Irix, EMX, Linux, Next, AIX, Solaris, FreeBSD, NetBSD, OpenBSD, and HP-UX.</p>
 <h2>BUGS</h2>
<p>No support for most parallel port scanners yet. <br/> Detection of USB chipsets is limited to a few chipsets.</p>

---
title: "sane-hp(5)"
name: "sane-hp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hp/"
description: "sane-hp – SANE backend for HP ScanJet scanners"
---

<p>sane-hp – SANE backend for HP ScanJet scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hp</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to HP ScanJet scanners which support SCL (Scanner Control Language by HP). The following scanners are known positively to work with this backend:</p>
 <pre>Model:         Product id:     Interface:
----------     -----------     ----------
ScanJet Plus   C9195A          HP Parallel Interface Card
ScanJet IIc    C1750A 3226     SCSI
ScanJet IIcx   C2500A 3332     SCSI
ScanJet IIp    C1790A          SCSI
ScanJet 3C     C2520A 3503     SCSI
ScanJet 3P     C2570A 3406     SCSI
ScanJet 4C     C2520A          SCSI
ScanJet 4P     C1130A 3540     SCSI
ScanJet 4100C  C6290A          USB
ScanJet 5P     C5110A          SCSI
ScanJet 5100C  C5190A          parallel port
ScanJet 5200C  C7190A 3846     parallel port/USB
ScanJet 6100C  C2520A 3644     SCSI
ScanJet 6200C  C6270A 3828     SCSI/USB
ScanJet 6250C  C6270A 3828     SCSI/USB
ScanJet 6300C  C7670A          SCSI/USB
ScanJet 6350C  C7670A          SCSI/USB
ScanJet 6390C  C7670A          SCSI/USB
PhotoSmart     C5100A R029,R030,R032    SCSI</pre> <p>Support for models 5100C/5200C connected to the parallel port requires the ppSCSI driver available at <i>http://cyberelk.net/tim/parport/ppscsi.html</i> and <i>http://penguin-breeder.org/kernel/download/</i>.</p>

<p>Support for models 5200C/62X0C/63X0C connected to USB requires libusb. See <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) for more details.</p>
<p>The <b>sane-hp</b> backend no longer supports OfficeJet multi-function peripherals. For these devices use the external &quot;hplip&quot; packages available at: <i>https://developers.hp.com/hp-linux-imaging-and-printing/</i>. For information about the previous hpoj driver, see: <i>http://hpoj.sourceforge.net/</i>.</p>
<p>Because Hewlett-Packard does no longer produce scanners that support SCL (beside the OfficeJets), the above list of supported scanners is complete. Other HP scanners are not supported by the <b>sane-hp</b> backend, but might be supported by another one. See <i>http://www.sane-project.org/</i>. You can also watch the sane-devel mailing list at <i>http://www.sane-project.org/mailing-lists.html</i>.</p>
<p>More details about the hp backend can be found on its homepage <i>http://web.archive.org/web/20070206115546/http://www.kirchgessner.net/sane.html</i>.</p> <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>special</i></p>
<p>Where <i>special</i> is the UNIX path-name for the special device that corresponds to the scanner. For SCSI scanners the special device name must be a generic SCSI device or a symlink to such a device. Under Linux, such a device name could be <i>/dev/sga</i> or <i>/dev/sg2</i>, for example. If the special device name contains &quot;usb&quot;, &quot;uscanner&quot; or &quot;ugen&quot;, it is assumed that the scanner is connected by USB. For the HP ScanJet Plus the special device name must be the device that corresponds to the parallel interface card that was shipped with the scanner. That is <i>/dev/hpscan</i>. A special driver is required for this card. See <i>ftp://rvs.ctrl-c.liu.se/pub/wingel/hpscan</i> for details. If the link does not work, try <i>ftp://sunsite.unc.edu/pub/Linux/kernel/patches/scanners</i>.</p> <h2>CONFIGURATION</h2>
<p>The contents of the <i>hp.conf</i> file is a list of options and device names that correspond to HP ScanJet scanners. Empty lines and lines starting with a hash mark (#) are ignored. See <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5) and <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) on details of what constitutes a valid device name.</p>
<p>Options specified in front of the first line that contains a device name are defaults for all devices. Options specified below a line that contains a device name apply just to the most recently mentioned device.</p>
<p>Supported options are <b>connect-scsi</b>, <b>connect-device</b>, <b>enable-image-buffering</b>, and <b>dumb-read</b>.</p>
<p>Option <b>connect-scsi</b> specifies that the scanner is connected to the system by SCSI. Input/output is performed using SCSI-commands. This is the default. But if your SCSI device name contains &quot;usb&quot;, &quot;uscanner&quot; or &quot;ugen&quot;, option connect-scsi must be specified. Otherwise it is assumed that the scanner is connected by USB.</p>
<p>Option <b>connect-device</b> specifies that the scanner is connected to the system by a special device. Input/output is performed by <b>read</b>()/<b>write</b>()-operations on the device. This option must be used for HP ScanJet Plus or scanners connected to USB which are accessed through a named device (e.g. <i>/dev/usb/scanner0</i>). For device names that contain &quot;usb&quot;, &quot;uscanner&quot; or &quot;ugen&quot;, it is not necessary to specify option connect-device.</p>
<p>Option <b>enable-image-buffering</b> stores the scanned image in memory before passing it to the frontend. Could be used in case of forward/backward moving scanner lamp.</p>
<p>Option <b>dumb-read</b> can be used to work around problems with &quot;Error during device I/O&quot;. These problems may occur with certain SCSI-to-USB converters or Buslogic SCSI cards. The option should not be used for SCSI devices which are working correctly. Otherwise startup of frontends and changing parameters might be slower.</p>
<p>A sample configuration file is shown below:</p>
 <pre>/dev/scanner
# this is a comment
/dev/hpscan
option connect-device</pre> <p><i>/dev/scanner</i> is typically a symlink to the actual SCSI scanner device.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/hp.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd> 
<dt><i>$HOME/.sane/calib-hp:&lt;device&gt;.dat</i></dt> 
<dd>Calibration data for HP PhotoSmart PhotoScanner that is retrieved from the scanner after calibration. The data is uploaded to the scanner at start of the backend if it is in media mode 'print media' or if the media mode is changed to 'print media'.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (<i>.</i>) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_HP</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.</dd> 
<dt><b>SANE_HOME_HP</b></dt> 
<dd>Only used for OS/2 and along with use of HP PhotoSmart PhotoScanner. Must be set to the directory where the directory <i>.sane</i> is located. Is used to save and read the calibration file.</dd> 
<dt><b>SANE_HP_KEEPOPEN_SCSI</b></dt> 
 
<dt><b>SANE_HP_KEEPOPEN_USB</b></dt> 
 
<dt><b>SANE_HP_KEEPOPEN_DEVICE</b></dt> 
<dd>For each type of connection (connect-scsi, connect-usb, connect-device) it can be specified if the connection to the device should be kept open (&quot;1&quot;) or not (&quot;0&quot;). Usually the connections are closed after an operation is performed. Keeping connection open to SCSI-devices can result in errors during device IO when the scanner has not been used for some time. By default, USB-connections are kept open. Other connections are closed.</dd> 
<dt><b>SANE_HP_RDREDO</b></dt> 
<dd>Specifies number of retries for read operation before returning an EOF error. Only supported for non-SCSI devices. Default: 1 retry. Time between retries is 0.1 seconds.  </dd>
</dl> <h2>BUGS</h2>
<dl> 
<dt><b>HP PhotoSmart PhotoScanner</b></dt> 
<dd>In media mode 'slide' and 'negative', scan resolutions are rounded to multiple of 300 dpi. The scanner does not scale the data correctly on other resolutions. Some newer models (firmware code R030 and later) do not support adjustment of contrast/intensity level and tone map. The backend will simulate this by software, but only for gray and 24 bit color.</dd> 
<dt><b>Automatic Document Feeder (ADF)</b></dt> 
<dd>For use of the ADF with <b>xscanimage</b>(1), first place paper in the ADF and then change option scan source to 'ADF'. Press 'change document' to load a sheet. Then press 'scan' to start a scan. Maybe it is sufficient to press 'scan' without 'change document' for repeated scans. The use of the preview window is not recommended when working with the ADF. Setting a window to scan from ADF is not supported with <b>xscanimage</b>(1). Try <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</dd> 
<dt><b>Immediate actions</b></dt> 
<dd>Some actions in <b>xscanimage</b>(1) (i.e. unload, select media, calibrate) have an immediate effect on the scanner without starting a scan. These options can not be used with <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1).  </dd>
</dl> <h2>TODO</h2>
<dl> 
<dt><b>HP PhotoSmart PhotoScanner</b></dt> 
<dd>PhotoScanners with firmware release R030 and up have no firmware support for contrast/brightness/gamma table. In the current backend this is simulated by software on 24 bits data. Simulation on 30 bits should give better results.</dd> 
<dt><b>Data widths greater than 8 bits</b></dt> 
<dd>Custom gamma table does not work.</dd> 
<dt><b>Parallel scanner support</b></dt> 
<dd>Beside the ScanJet Plus which came with its own parallel interface card, currently only the HP ScanJet 5100C/5200C are supported. These scanners are using an internal parallel-to-SCSI converter which is supported by the ppSCSI-driver (see above).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>The sane-hp backend was written by Geoffrey T. Dairiki. <br/> HP PhotoSmart PhotoScanner support by Peter Kirchgessner.</p>

---
title: "fdc(4)"
name: "fdc"
section: "4"
letter: "f"
url: "/docs/linux/man/4-fdc/"
description: "fdc – PC architecture floppy disk controller driver"
---

<p><code>fdc</code> – PC architecture floppy disk controller driver</p> <h2>SYNOPSIS</h2>
<p>device fdc</p><p>In /boot/device.hints: hint.fdc.0.at="isa" hint.fdc.0.port="0x3F0" hint.fdc.0.irq="6" hint.fdc.0.drq="2" hint.fdc.0.flags="0x0" hint.fd.0.at="fdc0" hint.fd.0.drive="0" hint.fd.0.flags="0x0" hint.fd.1.at="fdc0" hint.fd.1.drive="1" hint.fd.1.flags="0x0"</p><h2>DESCRIPTION</h2> <h3>Device Usage</h3>
<p>This driver provides access to floppy disk drives. Floppy disks using either FM (single-density) or MFM (double or high-density) recording can be handled.</p>
<p>Floppy disk controllers can connect up to four drives each. The <code>fdc</code> driver can currently handle up to two drives per controller (or four drives on ACPI). Upon driver initialization, an attempt is made to find out the type of the floppy controller in use. The known controller types are either the original NE765 or i8272 chips, or alternatively <i>enhanced</i> controllers that are compatible with the NE72065 or i82077 chips. These enhanced controllers (among other enhancements) implement a FIFO for floppy data transfers that will automatically be enabled once an enhanced chip has been detected. This FIFO activation can be disabled using the per-controller flags value of <var>0x1</var>.</p>
<p>By default, this driver creates a single device node /dev/fd<var>N</var> for each attached drive with number <var>N</var>. For historical reasons, device nodes that use a trailing UFS-style partition letter (ranging from ‘a’ through ‘h’) can also be accessed, which will be implemented as symbolic links to the main device node.</p>
<p>Accessing the main device node will attempt to autodetect the density of the available medium for multi-density devices. Thus it is possible to use either a 720 KB medium or a 1440 KB medium in a high-density 3.5 inch standard floppy drive. Normally, this autodetection will only happen once at the first call to <a href="/docs/linux/man/2-open/">open</a>(2) for the device after inserting the medium. This assumes the drive offers proper changeline support so media changes can be detected by the driver. To indicate a drive that does not have the changeline support, this can be overridden using the per-drive device flags value of <var>0x10</var> (causing each call to <a href="/docs/linux/man/2-open/">open</a>(2) to perform the autodetection).</p>
<p>When trying to use a floppy device with special-density media, other device nodes can be created, of the form /dev/fd<var>N</var>.<var>MMMM</var>, where <var>N</var> is the drive number, and <var>MMMM</var> is a number between one and four digits describing the device density. Up to 15 additional subdevices per drive can be created that way. The administrator is free to decide on a policy how to assign these numbers. The two common policies are to either implement subdevices numbered 1 through 15, or to use a number that describes the medium density in kilobytes. Initially, each of those devices will be configured to the maximal density that is possible for the drive type (like 1200 KB for 5.25 inch HD drives or 1440 KB for 3.5 inch HD drives). The desired density to be used on that subdevice needs to be configured using fdcontrol(8).</p>
<p>Drive types are configured using the lower four bits of the per-drive device flags. The following values can be specified:</p> <dl> 
<dt><var>1</var></dt> 
<dd>5.25 inch double-density device with 40 cylinders (360 KB native capacity)</dd> 
<dt><var>2</var></dt> 
<dd>5.25 inch high-density device with 80 cylinders (1200 KB native capacity)</dd> 
<dt><var>3</var></dt> 
<dd>3.5 inch double-density device with 80 cylinders (720 KB native capacity)</dd> 
<dt><var>4</var></dt> 
<dd>3.5 inch high-density device with 80 cylinders (1440 KB native capacity)</dd> 
<dt><var>5</var></dt> 
<dd>3.5 inch extra-density device with 80 cylinders (2880 KB native capacity, usage currently restricted to at most 1440 KB media)</dd> 
<dt><var>6</var></dt> 
<dd>Same as type 5, available for compatibility with some BIOSes</dd>
</dl> <p>On IA32 architectures, the drive type can be specified as 0 for the drives. In that case, the CMOS configuration memory will be consulted to obtain the value for that drive. The ACPI probe automatically determines these values via the _FDE and _FDI methods, but this can be overridden by specifying a drive type hint.</p>
<p>Normally, each configured drive will be probed at initialization time, using a short seek sequence. This is intended to find out about drives that have been configured but are actually missing or otherwise not responding. (The ACPI probe method does not perform this seek.) In some environments (like laptops with detachable drives), it might be desirable to bypass this drive probe, and pretend a drive to be there so the driver autoconfiguration will work even if the drive is currently not present. For that purpose, a per-drive device flags value of <var>0x20</var> needs to be specified.</p> <h3>Programming Interface</h3>
<p>In addition to the normal read and write functionality, the <code>fdc</code> driver offers a number of configurable options using <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2). In order to access any of this functionality, programmers need to include the header file <code>&lt;sys/fdcio.h&gt;</code> into their programs. The call to <a href="/docs/linux/man/2-open/">open</a>(2) can be performed in two possible ways. When opening the device without the <code>O_NONBLOCK</code> flag set, the device is opened in a normal way, which would cause the main device nodes to perform automatic media density selection, and which will yield a file descriptor that is fully available for any I/O operation or any of the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands.</p>
<p>When opening the device with <code>O_NONBLOCK</code> set, automatic media density selection will be bypassed, and the device remains in a half-opened state. No actual I/O operations are possible, but many of the <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands described below can be performed. This mode is intended for access to the device without the requirement to have an accessible media present, like for status inquiries to the drive, or in order to format a medium. <code>O_NONBLOCK</code> needs to be cleared before I/O operations are possible on the descriptor, which requires a prior specification of the density using the <code>FD_STYPE</code> command (see below). Operations that are not allowed on the half-opened descriptor will cause an error value of <code>EAGAIN</code>.</p>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands are currently available:</p>
<dl> 
<dt><code>FD_FORM</code></dt> 
<dd>Used to format a floppy disk medium. Third argument is a pointer to a <var>struct fd_formb</var> specifying which track to format, and which parameters to fill into the ID fields of the floppy disk medium.</dd> 
<dt><code>FD_GTYPE</code></dt> 
<dd>Returns the current density definition record for the selected device. Third argument is a pointer to <var>struct fd_type</var>.</dd> 
<dt><code>FD_STYPE</code></dt> 
<dd>Adjusts the density definition of the selected device. Third argument is a pointer to <var>struct fd_type</var>. For the fixed-density subdevices (1 through 15 per drive), this operation is restricted to a process with superuser privileges. For the auto-selecting subdevice 0, the operation is temporarily allowed to any process, but this setting will be lost again upon the next autoselection. This can be used when formatting a new medium (which will require to open the device using <code>O_NONBLOCK</code>, and thus to later adjust the density using <code>FD_STYPE</code>).</dd> 
<dt><code>FD_GOPTS</code></dt> 
<dd>Obtain the current drive options. Third argument is a pointer to <var>int</var>, containing a bitwise union of the following possible flag values: <dl> 
<dt><code>FDOPT_NORETRY</code></dt> 
<dd>Do not automatically retry operations upon failure.</dd> 
<dt><code>FDOPT_NOERRLOG</code></dt> 
<dd>Do not cause “hard error” kernel logs for failed I/O operations.</dd> 
<dt><code>FDOPT_NOERROR</code></dt> 
<dd>Do not indicate I/O errors when returning from <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-write/">write</a>(2) system calls. The caller is assumed to use <code>FD_GSTAT</code> calls in order to inquire about the success of each operation. This is intended to allow even erroneous data from bad blocks to be retrieved using normal I/O operations.</dd> 
<dt><code>FDOPT_AUTOSEL</code></dt> 
<dd>Device performs automatic density selection. Unlike the above flags, this one is read-only.</dd> </dl> </dd> 
<dt><code>FD_SOPTS</code></dt> 
<dd>Set device options, see above for their meaning. Third argument is a pointer to <var>int</var>. Drive options will always be cleared when closing the descriptor.</dd> 
<dt><code>FD_CLRERR</code></dt> 
<dd>Clear the internal low-level error counter. Normally, controller-level I/O errors are only logged up to <code>FDC_ERRMAX</code> errors (currently defined to 100). This command resets the counter. Requires superuser privileges.</dd> 
<dt><code>FD_READID</code></dt> 
<dd>Read one sector ID field from the floppy disk medium. Third argument is a pointer to <var>struct fdc_readid</var>, where the read data will be returned. Can be used to analyze a floppy disk medium.</dd> 
<dt><code>FD_GSTAT</code></dt> 
<dd>Return the recent floppy disk controller status, if available. Third argument is a pointer to <var>struct fdc_status</var>, where the status registers (ST0, ST1, ST2, C, H, R, and N) are being returned. <code>EINVAL</code> will be caused if no recent status is available.</dd> 
<dt><code>FD_GDTYPE</code></dt> 
<dd>Returns the floppy disk drive type. Third argument is a pointer to <var>enum fd_drivetype</var>. This type is the same as being used in the per-drive configuration flags, or in the CMOS configuration data or ACPI namespace on IA32 systems.</dd>
</dl> <h2>DEPRECATION NOTICE</h2>
<p>The PC Card attachment of this driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>FILES</h2>
<dl> 
<dt>/dev/fd*</dt> 
<dd>floppy disk device nodes</dd>
</dl> <h2>SEE ALSO</h2>
<p>fdformat(1), fdread(1), fdwrite(1), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-open/">open</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), fdcontrol(8)</p> <h2>AUTHORS</h2>
<p>This man page was initially written by Wilko Bulte, and later vastly rewritten by Jörg Wunsch.</p>

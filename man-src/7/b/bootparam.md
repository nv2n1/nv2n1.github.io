---
title: "bootparam(7)"
name: "bootparam"
section: "7"
letter: "b"
url: "/docs/linux/man/7-bootparam/"
description: "bootparam – introduction to boot time parameters of the Linux kernel"
---

<p>bootparam – introduction to boot time parameters of the Linux kernel</p> <h2>DESCRIPTION</h2>
<p>The Linux kernel accepts certain 'command-line options' or 'boot time parameters' at the moment it is started. In general, this is used to supply the kernel with information about hardware parameters that the kernel would not be able to determine on its own, or to avoid/override the values that the kernel would otherwise detect.</p>
<p>When the kernel is booted directly by the BIOS, you have no opportunity to specify any parameters. So, in order to take advantage of this possibility you have to use a boot loader that is able to pass parameters, such as GRUB.</p> <h3>The argument list</h3>
<p>The kernel command line is parsed into a list of strings (boot arguments) separated by spaces. Most of the boot arguments have the form:</p>

<pre>name[=value_1][,value_2]...[,value_10]
</pre><p>where 'name' is a unique keyword that is used to identify what part of the kernel the associated values (if any) are to be given to. Note the limit of 10 is real, as the present code handles only 10 comma separated parameters per keyword. (However, you can reuse the same keyword with up to an additional 10 parameters in unusually complicated situations, assuming the setup function supports it.)</p>
<p>Most of the sorting is coded in the kernel source file <i>init/main.c</i>. First, the kernel checks to see if the argument is any of the special arguments 'root=', 'nfsroot=', 'nfsaddrs=', 'ro', 'rw', 'debug', or 'init'. The meaning of these special arguments is described below.</p>
<p>Then it walks a list of setup functions to see if the specified argument string (such as 'foo') has been associated with a setup function ('foo_setup()') for a particular device or part of the kernel. If you passed the kernel the line foo=3,4,5,6 then the kernel would search the bootsetups array to see if 'foo' was registered. If it was, then it would call the setup function associated with 'foo' (foo_setup()) and hand it the arguments 3, 4, 5, and 6 as given on the kernel command line.</p>
<p>Anything of the form 'foo=bar' that is not accepted as a setup function as described above is then interpreted as an environment variable to be set. A (useless?) example would be to use 'TERM=vt100' as a boot argument.</p>
<p>Any remaining arguments that were not picked up by the kernel and were not interpreted as environment variables are then passed onto PID 1, which is usually the <b><a href="/docs/linux/man/1-init/">init</a></b>(1) program. The most common argument that is passed to the <i>init</i> process is the word 'single' which instructs it to boot the computer in single user mode, and not launch all the usual daemons. Check the manual page for the version of <b><a href="/docs/linux/man/1-init/">init</a></b>(1) installed on your system to see what arguments it accepts.</p> <h3>General non-device-specific boot arguments</h3>
<dl> 
<dt><b>'init=...'</b></dt> 
<dd>This sets the initial command to be executed by the kernel. If this is not set, or cannot be found, the kernel will try <i>/sbin/init</i>, then <i>/etc/init</i>, then <i>/bin/init</i>, then <i>/bin/sh</i> and panic if all of this fails.</dd> 
<dt><b>'nfsaddrs=...'</b></dt> 
<dd>This sets the NFS boot address to the given string. This boot address is used in case of a net boot.</dd> 
<dt><b>'nfsroot=...'</b></dt> 
<dd>This sets the NFS root name to the given string. If this string does not begin with '/' or ',' or a digit, then it is prefixed by '/tftpboot/'. This root name is used in case of a net boot.</dd> 
<dt><b>'root=...'</b></dt> 
<dd>This argument tells the kernel what device is to be used as the root filesystem while booting. The default of this setting is determined at compile time, and usually is the value of the root device of the system that the kernel was built on. To override this value, and select the second floppy drive as the root device, one would use 'root=/dev/fd1'.</dd>
<dd>The root device can be specified symbolically or numerically. A symbolic specification has the form <i>/dev/XXYN</i>, where XX designates the device type (e.g., 'hd' for ST-506 compatible hard disk, with Y in 'a'–'d'; 'sd' for SCSI compatible disk, with Y in 'a'–'e'), Y the driver letter or number, and N the number (in decimal) of the partition on this device.</dd> 
 
<dd>Note that this has nothing to do with the designation of these devices on your filesystem. The '/dev/' part is purely conventional.</dd> 
 
<dd>The more awkward and less portable numeric specification of the above possible root devices in major/minor format is also accepted. (For example, <i>/dev/sda3</i> is major 8, minor 3, so you could use 'root=0x803' as an alternative.)</dd></dl>
<dl> 
<dt><b>'rootdelay='</b></dt> 
<dd>This parameter sets the delay (in seconds) to pause before attempting to mount the root filesystem.</dd> 
<dt><b>'rootflags=...'</b></dt> 
<dd>This parameter sets the mount option string for the root filesystem (see also <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5)).</dd> 
<dt><b>'rootfstype=...'</b></dt> 
<dd>The 'rootfstype' option tells the kernel to mount the root filesystem as if it where of the type specified. This can be useful (for example) to mount an ext3 filesystem as ext2 and then remove the journal in the root filesystem, in fact reverting its format from ext3 to ext2 without the need to boot the box from alternate media.</dd> 
<dt><b>'ro'</b></dt> 
 
<dt><b>'rw'</b></dt> 
<dd>The 'ro' option tells the kernel to mount the root filesystem as 'read-only' so that filesystem consistency check programs (fsck) can do their work on a quiescent filesystem. No processes can write to files on the filesystem in question until it is 'remounted' as read/write capable, for example, by 'mount -w -n -o remount /'. (See also <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).)</dd>
<dd>The 'rw' option tells the kernel to mount the root filesystem read/write. This is the default.</dd></dl>
<dl> 
<dt><b>'resume=...'</b></dt> 
<dd>This tells the kernel the location of the suspend-to-disk data that you want the machine to resume from after hibernation. Usually, it is the same as your swap partition or file. Example:</dd>
<dd><pre>resume=/dev/hda2
    </pre> </dd></dl>
<dl> 
<dt><b>'reserve=...'</b></dt> 
<dd>This is used to protect I/O port regions from probes. The form of the command is:</dd>
<dd><pre><b>reserve=</b><i>iobase,extent[,iobase,extent]...</i>
    </pre> </dd> 
 
<dd>In some machines it may be necessary to prevent device drivers from checking for devices (auto-probing) in a specific region. This may be because of hardware that reacts badly to the probing, or hardware that would be mistakenly identified, or merely hardware you don't want the kernel to initialize.</dd> 
 
<dd>The reserve boot-time argument specifies an I/O port region that shouldn't be probed. A device driver will not probe a reserved region, unless another boot argument explicitly specifies that it do so.</dd> 
 
<dd>For example, the boot line</dd> 
 
<dd><pre>reserve=0x300,32  blah=0x300
    </pre> </dd> 
 
<dd>keeps all device drivers except the driver for 'blah' from probing 0x300-0x31f.</dd></dl>
<dl> 
<dt><b>'panic=N'</b></dt> 
<dd>By default, the kernel will not reboot after a panic, but this option will cause a kernel reboot after N seconds (if N is greater than zero). This panic timeout can also be set by</dd>
<dd><pre>echo N &gt; /proc/sys/kernel/panic
    </pre> </dd></dl>
<dl> 
<dt><b>'reboot=[warm|cold][,[bios|hard]]'</b></dt> 
<dd>Since Linux 2.0.22, a reboot is by default a cold reboot. One asks for the old default with 'reboot=warm'. (A cold reboot may be required to reset certain hardware, but might destroy not yet written data in a disk cache. A warm reboot may be faster.) By default, a reboot is hard, by asking the keyboard controller to pulse the reset line low, but there is at least one type of motherboard where that doesn't work. The option 'reboot=bios' will instead jump through the BIOS.</dd> 
<dt><b>'nosmp'</b></dt> 
 
<dt><b>'maxcpus=N'</b></dt> 
<dd>(Only when __SMP__ is defined.) A command-line option of 'nosmp' or 'maxcpus=0' will disable SMP activation entirely; an option 'maxcpus=N' limits the maximum number of CPUs activated in SMP mode to N.</dd>
</dl> <h3>Boot arguments for use by kernel developers</h3>
<dl> 
<dt><b>'debug'</b></dt> 
<dd>Kernel messages are handed off to a daemon (e.g., <b>klogd</b>(8) or similar) so that they may be logged to disk. Messages with a priority above <i>console_loglevel</i> are also printed on the console. (For a discussion of log levels, see <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2).) By default, <i>console_loglevel</i> is set to log messages at levels higher than <b>KERN_DEBUG</b>. This boot argument will cause the kernel to also print messages logged at level <b>KERN_DEBUG</b>. The console loglevel can also be set on a booted system via the <i>/proc/sys/kernel/printk</i> file (described in <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2)), the <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) <b>SYSLOG_ACTION_CONSOLE_LEVEL</b> operation, or <b>dmesg</b>(8).</dd> 
<dt><b>'profile=N'</b></dt> 
<dd>It is possible to enable a kernel profiling function, if one wishes to find out where the kernel is spending its CPU cycles. Profiling is enabled by setting the variable <i>prof_shift</i> to a nonzero value. This is done either by specifying <b>CONFIG_PROFILE</b> at compile time, or by giving the 'profile=' option. Now the value that <i>prof_shift</i> gets will be N, when given, or <b>CONFIG_PROFILE_SHIFT</b>, when that is given, or 2, the default. The significance of this variable is that it gives the granularity of the profiling: each clock tick, if the system was executing kernel code, a counter is incremented:</dd>
<dd><pre>profile[address &gt;&gt; prof_shift]++;
    </pre> </dd> 
 
<dd>The raw profiling information can be read from <i>/proc/profile</i>. Probably you'll want to use a tool such as readprofile.c to digest it. Writing to <i>/proc/profile</i> will clear the counters.</dd></dl> <h3>Boot arguments for ramdisk use</h3>
<p>(Only if the kernel was compiled with <b>CONFIG_BLK_DEV_RAM</b>.) In general it is a bad idea to use a ramdisk under Linux—the system will use available memory more efficiently itself. But while booting, it is often useful to load the floppy contents into a ramdisk. One might also have a system in which first some modules (for filesystem or hardware) must be loaded before the main disk can be accessed.</p>
<dl> 
 
<dd>In Linux 1.3.48, ramdisk handling was changed drastically. Earlier, the memory was allocated statically, and there was a 'ramdisk=N' parameter to tell its size. (This could also be set in the kernel image at compile time.) These days ram disks use the buffer cache, and grow dynamically. For a lot of information on the current ramdisk setup, see the kernel source file <i>Documentation/blockdev/ramdisk.rst</i>.</dd> 
 
<dd>There are four parameters, two boolean and two integral.</dd>
</dl>
<dl> 
<dt><b>'load_ramdisk=N'</b></dt> 
<dd>If N=1, do load a ramdisk. If N=0, do not load a ramdisk. (This is the default.)</dd> 
<dt><b>'prompt_ramdisk=N'</b></dt> 
<dd>If N=1, do prompt for insertion of the floppy. (This is the default.) If N=0, do not prompt. (Thus, this parameter is never needed.)</dd> 
<dt><b>'ramdisk_size=N'</b> or (obsolete) <b>'ramdisk=N'</b></dt> 
<dd>Set the maximal size of the ramdisk(s) to N kB. The default is 4096 (4 MB).</dd> 
<dt><b>'ramdisk_start=N'</b></dt> 
<dd>Sets the starting block number (the offset on the floppy where the ramdisk starts) to N. This is needed in case the ramdisk follows a kernel image.</dd> 
<dt><b>'noinitrd'</b></dt> 
<dd>(Only if the kernel was compiled with <b>CONFIG_BLK_DEV_RAM</b> and <b>CONFIG_BLK_DEV_INITRD</b>.) These days it is possible to compile the kernel to use initrd. When this feature is enabled, the boot process will load the kernel and an initial ramdisk; then the kernel converts initrd into a &quot;normal&quot; ramdisk, which is mounted read-write as root device; then <i>/linuxrc</i> is executed; afterward the &quot;real&quot; root filesystem is mounted, and the initrd filesystem is moved over to <i>/initrd</i>; finally, the usual boot sequence (e.g., invocation of <i>/sbin/init</i>) is performed.</dd>
<dd>For a detailed description of the initrd feature, see the kernel source file <i>Documentation/admin-guide/initrd.rst</i>.</dd> 
 
<dd>The 'noinitrd' option tells the kernel that although it was compiled for operation with initrd, it should not go through the above steps, but leave the initrd data under <i>/dev/initrd</i>. (This device can be used only once: the data is freed as soon as the last process that used it has closed <i>/dev/initrd</i>.)</dd></dl> <h3>Boot arguments for SCSI devices</h3>
<p>General notation for this section:</p>
<p><i>iobase</i> -- the first I/O port that the SCSI host occupies. These are specified in hexadecimal notation, and usually lie in the range from 0x200 to 0x3ff.</p>
<p><i>irq</i> -- the hardware interrupt that the card is configured to use. Valid values will be dependent on the card in question, but will usually be 5, 7, 9, 10, 11, 12, and 15. The other values are usually used for common peripherals like IDE hard disks, floppies, serial ports, and so on.</p>
<p><i>scsi-id</i> -- the ID that the host adapter uses to identify itself on the SCSI bus. Only some host adapters allow you to change this value, as most have it permanently specified internally. The usual default value is 7, but the Seagate and Future Domain TMC-950 boards use 6.</p>
<p><i>parity</i> -- whether the SCSI host adapter expects the attached devices to supply a parity value with all information exchanges. Specifying a one indicates parity checking is enabled, and a zero disables parity checking. Again, not all adapters will support selection of parity behavior as a boot argument.</p>
<dl> 
<dt><b>'max_scsi_luns=...'</b></dt> 
<dd>A SCSI device can have a number of 'subdevices' contained within itself. The most common example is one of the new SCSI CD-ROMs that handle more than one disk at a time. Each CD is addressed as a 'Logical Unit Number' (LUN) of that particular device. But most devices, such as hard disks, tape drives, and such are only one device, and will be assigned to LUN zero.</dd>
<dd>Some poorly designed SCSI devices cannot handle being probed for LUNs not equal to zero. Therefore, if the compile-time flag <b>CONFIG_SCSI_MULTI_LUN</b> is not set, newer kernels will by default probe only LUN zero.</dd> 
 
<dd>To specify the number of probed LUNs at boot, one enters 'max_scsi_luns=n' as a boot arg, where n is a number between one and eight. To avoid problems as described above, one would use n=1 to avoid upsetting such broken devices.</dd></dl>
<dl> 
<dt><b>SCSI tape configuration</b></dt> 
<dd>Some boot time configuration of the SCSI tape driver can be achieved by using the following:</dd>
<dd><pre><b>st=</b><i>buf_size[,write_threshold[,max_bufs]]</i>
    </pre> </dd> 
 
<dd>The first two numbers are specified in units of kB. The default <i>buf_size</i> is 32k B, and the maximum size that can be specified is a ridiculous 16384 kB. The <i>write_threshold</i> is the value at which the buffer is committed to tape, with a default value of 30 kB. The maximum number of buffers varies with the number of drives detected, and has a default of two. An example usage would be:</dd> 
 
<dd><pre>st=32,30,2
    </pre> </dd> 
 
<dd>Full details can be found in the file <i>Documentation/scsi/st.rst</i>.</dd></dl> <h3>Hard disks</h3>
<dl> 
<dt><b>IDE Disk/CD-ROM Driver Parameters</b></dt> 
<dd>The IDE driver accepts a number of parameters, which range from disk geometry specifications, to support for broken controller chips. Drive-specific options are specified by using 'hdX=' with X in 'a'–'h'.</dd>
<dd>Non-drive-specific options are specified with the prefix 'hd='. Note that using a drive-specific prefix for a non-drive-specific option will still work, and the option will just be applied as expected.</dd> 
 
<dd>Also note that 'hd=' can be used to refer to the next unspecified drive in the (a, ..., h) sequence. For the following discussions, the 'hd=' option will be cited for brevity.</dd> 
 
<dd>Support for IDE was removed in Linux 5.14.</dd></dl>
<dl> 
<dt><b>The 'hd=cyls,heads,sects[,wpcom[,irq]]' options</b></dt> 
<dd>These options are used to specify the physical geometry of the disk. Only the first three values are required. The cylinder/head/sectors values will be those used by fdisk. The write precompensation value is ignored for IDE disks. The IRQ value specified will be the IRQ used for the interface that the drive resides on, and is not really a drive-specific parameter.</dd> 
<dt><b>The 'hd=serialize' option</b></dt> 
<dd>The dual IDE interface CMD-640 chip is broken as designed such that when drives on the secondary interface are used at the same time as drives on the primary interface, it will corrupt your data. Using this option tells the driver to make sure that both interfaces are never used at the same time.</dd> 
<dt><b>The 'hd=noprobe' option</b></dt> 
<dd>Do not probe for this drive. For example,</dd>
<dd><pre>hdb=noprobe hdb=1166,7,17
    </pre> </dd> 
 
<dd>would disable the probe, but still specify the drive geometry so that it would be registered as a valid block device, and hence usable.</dd></dl>
<dl> 
<dt><b>The 'hd=nowerr' option</b></dt> 
<dd>Some drives apparently have the <b>WRERR_STAT</b> bit stuck on permanently. This enables a work-around for these broken devices.</dd> 
<dt><b>The 'hd=cdrom' option</b></dt> 
<dd>This tells the IDE driver that there is an ATAPI compatible CD-ROM attached in place of a normal IDE hard disk. In most cases the CD-ROM is identified automatically, but if it isn't then this may help.</dd> 
<dt><b>Standard ST-506 Disk Driver Options ('hd=')</b></dt> 
<dd>The standard disk driver can accept geometry arguments for the disks similar to the IDE driver. Note however that it expects only three values (C/H/S); any more or any less and it will silently ignore you. Also, it accepts only 'hd=' as an argument, that is, 'hda=' and so on are not valid here. The format is as follows:</dd>
<dd><pre>hd=cyls,heads,sects
    </pre> </dd> 
 
<dd>If there are two disks installed, the above is repeated with the geometry parameters of the second disk.</dd></dl> <h3>Ethernet devices</h3>
<p>Different drivers make use of different parameters, but they all at least share having an IRQ, an I/O port base value, and a name. In its most generic form, it looks something like this:</p>

<pre>ether=irq,iobase[,param_1[,...param_8]],name
</pre><p>The first nonnumeric argument is taken as the name. The param_n values (if applicable) usually have different meanings for each different card/driver. Typical param_n values are used to specify things like shared memory address, interface selection, DMA channel and the like.</p>
<p>The most common use of this parameter is to force probing for a second ethercard, as the default is to probe only for one. This can be accomplished with a simple:</p>

<pre>ether=0,0,eth1
</pre><p>Note that the values of zero for the IRQ and I/O base in the above example tell the driver(s) to autoprobe.</p>
<p>The Ethernet-HowTo has extensive documentation on using multiple cards and on the card/driver-specific implementation of the param_n values where used. Interested readers should refer to the section in that document on their particular card.</p> <h3>The floppy disk driver</h3>
<p>There are many floppy driver options, and they are all listed in <i>Documentation/blockdev/floppy.rst</i>. See that file for the details.</p> <h3>The sound driver</h3>
<p>The sound driver can also accept boot arguments to override the compiled-in values. This is not recommended, as it is rather complex. It is described in the Linux kernel source file <i>Documentation/sound/oss/README.OSS</i> (<i>drivers/sound/Readme.linux</i> in older kernel versions). It accepts a boot argument of the form:</p>

<pre>sound=device1[,device2[,device3...[,device10]]]
</pre><p>where each deviceN value is of the following format 0xTaaaId and the bytes are used as follows:</p>
<p>T - device type: 1=FM, 2=SB, 3=PAS, 4=GUS, 5=MPU401, 6=SB16, 7=SB16-MPU401</p>
<p>aaa - I/O address in hex.</p>
<p>I - interrupt line in hex (i.e., 10=a, 11=b, ...)</p>
<p>d - DMA channel.</p>
<p>As you can see, it gets pretty messy, and you are better off to compile in your own personal values as recommended. Using a boot argument of 'sound=0' will disable the sound driver entirely.</p> <h3>The line printer driver</h3>
<dl> 
<dt><b>'lp='</b></dt> 
<dd>Syntax:</dd>
<dd><pre>lp=0
lp=auto
lp=reset
lp=port[,port...]
    </pre> </dd> 
 
<dd>You can tell the printer driver what ports to use and what ports not to use. The latter comes in handy if you don't want the printer driver to claim all available parallel ports, so that other drivers (e.g., PLIP, PPA) can use them instead.</dd> 
 
<dd>The format of the argument is multiple port names. For example, lp=none,parport0 would use the first parallel port for lp1, and disable lp0. To disable the printer driver entirely, one can use lp=0.</dd></dl> <h2>SEE ALSO</h2>
<p><b>klogd</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
<p>For up-to-date information, see the kernel source file <i>Documentation/admin-guide/kernel-parameters.txt</i>.</p>

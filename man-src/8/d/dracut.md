---
title: "dracut(8)"
name: "dracut"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dracut/"
description: "dracut – low-level tool for generating an initramfs/initrd image"
---

<p>dracut – low-level tool for generating an initramfs/initrd image</p> <h2>SYNOPSIS</h2>
<pre><code>dracut [OPTION...] [&lt;image&gt;
    [&lt;kernel version&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p>Create an initramfs &lt;image&gt; for the kernel with the version &lt;kernel version&gt;. If &lt;kernel version&gt; is omitted, then the version of the actual running kernel is used. If &lt;image&gt; is omitted or empty, the default location will be determined by the local configuration or Linux distribution policy.</p>
<p>dracut creates an initial image used by the kernel for preloading the block device modules (such as IDE, SCSI or RAID) which are needed to access the root filesystem, mounting the root filesystem and booting into the real system.</p>
<p>At boot time, the kernel unpacks that archive into RAM disk, mounts and uses it as initial root file system. All finding of the root device happens in this early userspace.</p>
<p>Initramfs images are also called &quot;initrd&quot;.</p>
<p>For a complete list of kernel command line options see man:dracut.cmdline[7].</p>
<p>If you are dropped to an emergency shell, while booting your initramfs, the file <i>/run/initramfs/rdsosreport.txt</i> is created, which can be saved to a (to be mounted by hand) partition (usually /boot) or a USB stick. Additional debugging info can be produced by adding <b>rd.debug</b> to the kernel command line. <i>/run/initramfs/rdsosreport.txt</i> contains all logs and the output of some tools. It should be attached to any report about dracut problems.</p>
<p>Dracut is expected to run as the root user to have unrestricted access to the root filesystem during initramfs generation. Running dracut as any user other than root supports only a limited set of functionalities. As an example, to facilitate secure sulogin in the emergency console with the host password requires read access to /etc/shadow on the host, which is usually only allowed for the root user.</p> <h2>USAGE</h2>
<p>To create a initramfs image, the most simple command is:</p>
 <pre># dracut</pre> <p>This will generate a general purpose initramfs image, with all possible functionality resulting of the combination of the installed dracut modules and system tools. The image contains the kernel modules of the currently active kernel with version <i></i>&lt;kernel-version&gt;<i></i>. The default location of the image is determined by the local configuration or Linux distribution policy.</p>
<p>If the initramfs image already exists, dracut will display an error message, and to overwrite the existing image, you have to use the --force option.</p>
 <pre># dracut --force</pre> <p>If you want to specify another filename for the resulting image you would issue a command like:</p>
 <pre># dracut foobar.img</pre> <p>To generate an image for a specific kernel version, the command would be:</p>
 <pre># dracut foobar.img 2.6.40-1.rc5.f20</pre> <p>A shortcut to generate the image at the default location for a specific kernel version is:</p>
 <pre># dracut --kver 2.6.40-1.rc5.f20</pre> <p>If you want to create lighter, smaller initramfs images, you may want to specify the --hostonly or -H option. Using this option, the resulting image will contain only those dracut modules, kernel modules and filesystems, which are needed to boot this specific machine. This has the drawback, that you can’t put the disk on another controller or machine, and that you can’t switch to another root filesystem, without recreating the initramfs image. It is recommended to keep a copy of a general purpose image (and corresponding kernel) as a fallback to rescue your system.</p> <h2>INSPECTING THE CONTENTS</h2>
<p>To see the contents of the image created by dracut, you can use the lsinitrd tool.</p>
 <pre># lsinitrd | less</pre> <p>To display the contents of a file in the initramfs also use the lsinitrd tool:</p>
 <pre># lsinitrd -f /etc/ld.so.conf
include ld.so.conf.d/*.conf</pre> <h2>ADDING DRACUT MODULES</h2>
<p>Some dracut modules are turned off by default and have to be activated manually. You can do this by adding the dracut modules to the configuration file <i>/etc/dracut.conf</i> or <i>/etc/dracut.conf.d/myconf.conf</i>. See man:dracut.conf[5] You can also add dracut modules on the command line by using the -a or --add option:</p>
 <pre># dracut --add module initramfs-module.img</pre> <p>To see a list of available dracut modules, use the --list-modules option:</p>
 <pre># dracut --list-modules</pre> 
<p><br/>
<b>Tip</b></p><p>Omitted modules will <i>override</i> added modules. --force-add can be used <br/> to add a module in host-only mode if it is specified as omitted (usually via a distribution configuration file).</p>
 <h2>OMITTING DRACUT MODULES</h2>
<p>Sometimes you don’t want a dracut module to be included for reasons of speed, size or functionality. To do this, either specify the omit_dracutmodules variable in the <i>dracut.conf</i> or <i>/etc/dracut.conf.d/myconf.conf</i> configuration file (see man:dracut.conf[5]) or use the -o or --omit option on the command line:</p>
 <pre># dracut -o &quot;multipath lvm&quot; no-multipath-lvm.img</pre> <h2>ADDING KERNEL MODULES</h2>
<p>If you need a special kernel module in the initramfs, which is not automatically picked up by dracut, you have the use the --add-drivers option on the command line or the drivers variable in the <i>/etc/dracut.conf</i> or <i>/etc/dracut.conf.d/myconf.conf</i> configuration file (see man:dracut.conf[5]):</p>
 <pre># dracut --add-drivers mymod initramfs-with-mymod.img</pre> <h2>BOOT PARAMETERS</h2>
<p>An initramfs generated without the &quot;hostonly&quot; mode, does not contain any system configuration files (except for some special exceptions), so the configuration has to be done on the kernel command line. With this flexibility, you can easily boot from a changed root partition, without the need to recompile the initramfs image. So, you could completely change your root partition (move it inside a md raid with encryption and LVM on top), as long as you specify the correct filesystem LABEL or UUID on the kernel command line for your root device, dracut will find it and boot from it.</p>
<p>Files from the host root filesystem under the /etc, /var, or /run directories should only be copied over to the generated initramfs in &quot;hostonly&quot; mode, as these host directories are meant to be customized by users for each host. Only host files from the /usr directory in the host root filesystem are meant to be included in the generated initramfs in both &quot;hostonly&quot; and &quot;non-hostonly&quot; mode. As an example /etc/fstab and /etc/cryptab files should be only consulted when dracut is run in &quot;hostonly&quot; mode.</p>
<p>The only exception to this rule is the /etc/dracut.conf file and /etc/dracut.conf.d/ directory that is considered both in &quot;hostonly&quot; and &quot;non-hostonly&quot; modes.</p>
<p>Some command line arguments (e.g. --include) can override the default &quot;hostonly&quot;/&quot;non-hostonly&quot; modes.</p>
<p>Generic initrd’s are larger, but should be able to automatically boot any bootable configuration with appropriate boot flags (root device, network configuration information, etc.)</p>
<p>The kernel command line can also be provided by the dhcp server with the root-path option. See NETWORK BOOT.</p>
<p>For a full reference of all kernel command line parameters, see man:dracut.cmdline[7].</p>
<p>To get a quick start for the suitable kernel command line on your system, use the <i>--print-cmdline</i> option:</p>
 <pre># dracut --print-cmdline
 root=UUID=8b8b6f91-95c7-4da2-831b-171e12179081 rootflags=rw,relatime,discard,data=ordered rootfstype=ext4</pre> <h3>Specifying the root Device</h3>
<p>This is the only option dracut really needs to boot from your root partition. Because your root partition can live in various environments, there are a lot of formats for the root= option. The most basic one is root=<i></i>&lt;path to device node&gt;<i></i>:</p>
 <pre>root=/dev/sda2</pre> <p>Because device node names can change, dependent on the drive ordering, you are encouraged to use the filesystem identifier (UUID) or filesystem label (LABEL) to specify your root partition:</p>
 <pre>root=UUID=19e9dda3-5a38-484d-a9b0-fa6b067d0331</pre> <p>or</p>
 <pre>root=LABEL=myrootpartitionlabel</pre> <p>To see all UUIDs or LABELs on your system, do:</p>
 <pre># ls -l /dev/disk/by-uuid</pre> <p>or</p>
 <pre># ls -l /dev/disk/by-label</pre> <p>If your root partition is on the network see NETWORK BOOT.</p> <h3>Keyboard Settings</h3>
<p>If you have to input passwords for encrypted disk volumes, you might want to set the keyboard layout and specify a display font.</p>
<p>A typical german kernel command line would contain:</p>
 <pre>rd.vconsole.font=eurlatgr rd.vconsole.keymap=de-latin1-nodeadkeys rd.locale.LANG=de_DE.UTF-8</pre> <p>Setting these options can override the setting stored on your system, if you use a modern init system, like systemd.</p> <h3>Blacklisting Kernel Modules</h3>
<p>Sometimes it is required to prevent the automatic kernel module loading of a specific kernel module. To do this, just add rd.driver.blacklist=<i></i>&lt;kernel module name&gt;<i></i>, with <i></i>&lt;kernel module name&gt;<i></i> not containing the <i>.ko</i> suffix, to the kernel command line. For example:</p>
 <pre>rd.driver.blacklist=mptsas rd.driver.blacklist=nouveau</pre> <p>The option can be specified multiple times on the kernel command line.</p> <h3>Speeding up the Boot Process</h3>
<p>If you want to speed up the boot process, you can specify as much information for dracut on the kernel command as possible. For example, you can tell dracut, that you root partition is not on a LVM volume or not on a raid partition, or that it lives inside a specific crypto LUKS encrypted volume. By default, dracut searches everywhere. A typical dracut kernel command line for a plain primary or logical partition would contain:</p>
 <pre>rd.luks=0 rd.lvm=0 rd.md=0 rd.dm=0</pre> <p>This turns off every automatic assembly of LVM, MD raids, DM raids and crypto LUKS.</p>
<p>Of course, you could also omit the dracut modules in the initramfs creation process, but then you would lose the possibility to turn it on on demand.</p> <h2>INJECTING CUSTOM FILES</h2>
<p>To add your own files to the initramfs image, you have several possibilities.</p>
<p>The --include option let you specify a source path and a target path. For example</p>
 <pre># dracut --include cmdline-preset /etc/cmdline.d/50-mycmdline.conf initramfs-cmdline-pre.img</pre> <p>will create an initramfs image, where the file cmdline-preset will be copied inside the initramfs to <i>/etc/cmdline.d/50-mycmdline.conf</i>.</p>
 <pre># mkdir -p rd.overlay/etc/cmdline.d
# mkdir -p rd.overlay/etc/conf.d
# echo &quot;ip=dhcp&quot; &gt;&gt; rd.overlay/etc/cmdline.d/50-mycmdline.conf
# echo export FOO=testtest &gt;&gt; rd.overlay/etc/conf.d/testvar.conf
# echo export BAR=testtest &gt;&gt; rd.overlay/etc/conf.d/testvar.conf
# tree rd.overlay/
rd.overlay/
`-- etc
    |-- cmdline.d
    |   `-- 50-mycmdline.conf
    `-- conf.d
        `-- testvar.conf
# dracut --include rd.overlay / initramfs-rd.overlay.img</pre> <p>This will put the contents of the rd.overlay directory into the root of the initramfs image.</p>
<p>The --install option let you specify several files, which will get installed in the initramfs image at the same location, as they are present on initramfs creation time.</p>
 <pre># dracut --install 'strace fsck.ext4 ssh' initramfs-dbg.img</pre> <p>This will create an initramfs with the strace, fsck.ext4 and ssh executables, together with the libraries needed to start those. The --install option can be specified multiple times.</p> <h2>NETWORK BOOT</h2>
<p>If your root partition is on a network drive, you have to have the network dracut modules installed to create a network aware initramfs image.</p>
<p>If you specify ip=dhcp on the kernel command line, then dracut asks a dhcp server about the ip address for the machine. The dhcp server can also serve an additional root-path, which will set the root device for dracut. With this mechanism, you have static configuration on your client machine and a centralized boot configuration on your TFTP/DHCP server. If you can’t pass a kernel command line, then you can inject <i>/etc/cmdline.d/50-mycmdline.conf</i>, with a method described in INJECTING CUSTOM FILES.</p> <h3>Reducing the Image Size</h3>
<p>To reduce the size of the initramfs, you should create it with by omitting all dracut modules, which you know, you don’t need to boot the machine.</p>
<p>You can also specify the exact dracut and kernel modules to produce a very tiny initramfs image.</p>
<p>For example for a NFS image, you would do:</p>
 <pre># dracut -m &quot;nfs network base&quot; initramfs-nfs-only.img</pre> <p>Then you would boot from this image with your target machine and reduce the size once more by creating it on the target machine with the --host-only option:</p>
 <pre># dracut -m &quot;nfs network base&quot; --host-only initramfs-nfs-host-only.img</pre> <p>This will reduce the size of the initramfs image significantly.</p> <h2>TROUBLESHOOTING</h2>
<p>If the boot process does not succeed, you have several options to debug the situation.</p> <h2>IDENTIFYING YOUR PROBLEM AREA</h2>
<p>1.Remove <i>'splash</i>' and <i>'quiet</i>' from the kernel command line</p>

<p>2.Add <i>'rd.shell</i>' to the kernel command line. This will present a shell should dracut be unable to locate your root device</p>

<p>3.Add <i>'rd.shell rd.debug log_buf_len=1M</i>' to the kernel command line so that dracut shell commands are printed as they are executed</p>

<p>4.The file /run/initramfs/rdsosreport.txt is generated, which contains all the logs and the output of all significant tools, which are mentioned later.</p>
<p>If you want to save that output, simply mount /boot by hand or insert an USB stick and mount that. Then you can store the output for later inspection.</p> <h2>INFORMATION TO INCLUDE IN YOUR REPORT</h2> <h3>All bug reports</h3>
<p>In all cases, the following should be mentioned and attached to your bug report:</p>

<p>•The exact kernel command-line used. Typically from the bootloader configuration file (e.g. <i>/boot/grub2/grub.cfg</i>) or from <i>/proc/cmdline</i>.</p>

<p>•A copy of your disk partition information from <i>/etc/fstab</i>, which might be obtained booting an old working initramfs or a rescue medium.</p>

<p>•Turn on dracut debugging (see <i>the </i><i>debugging dracut</i><i> section</i><i>), and attach</i> <i>the file /run/initramfs/rdsosreport.txt.</i></p>

<p>•If you use a dracut configuration file, please include <i>/etc/dracut.conf</i> and all files in <i>/etc/dracut.conf.d/*.conf</i></p> <h3>Network root device related problems</h3>
<p>This section details information to include when experiencing problems on a system whose root device is located on a network attached volume (e.g. iSCSI, NFS or NBD). As well as the information from All bug reports, include the following information:</p>

<p>•Please include the output of</p> <pre># /sbin/ifup &lt;interfacename&gt;
# ip addr show</pre> <h2>DEBUGGING DRACUT</h2> <h3>Configure a serial console</h3>
<p>Successfully debugging dracut will require some form of console logging during the system boot. This section documents configuring a serial console connection to record boot messages.</p>

<p>1.First, enable serial console output for both the kernel and the bootloader.</p>

<p>2.Open the file <i>/boot/grub2/grub.cfg</i> for editing. Below the line <i>'timeout=5</i>', add the following:</p> <pre>serial --unit=0 --speed=9600
terminal --timeout=5 serial console</pre> 
<p>3.Also in <i>/boot/grub2/grub.cfg</i>, add the following boot arguments to the <i>'kernel</i>' line:</p> <pre>console=tty0 console=ttyS0,9600</pre> 
<p>4.When finished, the <i>/boot/grub2/grub.cfg</i> file should look similar to the example below.</p> <pre>default=0
timeout=5
serial --unit=0 --speed=9600
terminal --timeout=5 serial console
title Fedora (2.6.29.5-191.fc11.x86_64)
  root (hd0,0)
  kernel /vmlinuz-2.6.29.5-191.fc11.x86_64 ro root=/dev/mapper/vg_uc1-lv_root console=tty0 console=ttyS0,9600
  initrd /dracut-2.6.29.5-191.fc11.x86_64.img</pre> 
<p>5.More detailed information on how to configure the kernel for console output can be found at <i></i> &lt;http://www.faqs.org/docs/Linux-HOWTO/Remote-Serial-Console-HOWTO.html#CONFIGURE-KERNEL&gt;.</p>

<p>6.Redirecting non-interactive output</p>
<p><br/>
<b>Note</b></p><p>You can redirect all non-interactive output to <i>/dev/kmsg</i> and the kernel <br/> will put it out on the console when it reaches the kernel buffer by doing</p>
  <pre># exec &gt;/dev/kmsg 2&gt;&amp;1 &lt;/dev/console</pre> <h3>Using the dracut shell</h3>
<p>dracut offers a shell for interactive debugging in the event dracut fails to locate your root filesystem. To enable the shell:</p>

<p>1.Add the boot parameter <i>'rd.shell</i>' to your bootloader configuration file (e.g. <i>/boot/grub2/grub.cfg</i>)</p>

<p>2.Remove the boot arguments <i>'splash</i>' and <i>'quiet</i>'</p><p>A sample <i>/boot/grub2/grub.cfg</i> bootloader configuration file is listed below.</p>
 <pre>default=0
timeout=5
serial --unit=0 --speed=9600
terminal --timeout=5 serial console
title Fedora (2.6.29.5-191.fc11.x86_64)
  root (hd0,0)
  kernel /vmlinuz-2.6.29.5-191.fc11.x86_64 ro root=/dev/mapper/vg_uc1-lv_root console=tty0 rd.shell
  initrd /dracut-2.6.29.5-191.fc11.x86_64.img</pre> 
<p>3.If system boot fails, you will be dropped into a shell as seen in the example below.</p> <pre>No root device found
Dropping to debug shell.
#</pre> 
<p>4.Use this shell prompt to gather the information requested above (see All bug reports).</p> <h3>Accessing the root volume from the dracut shell</h3>
<p>From the dracut debug shell, you can manually perform the task of locating and preparing your root volume for boot. The required steps will depend on how your root volume is configured. Common scenarios include:</p>

<p>•A block device (e.g. <i>/dev/sda7</i>)</p>

<p>•A LVM logical volume (e.g. <i>/dev/VolGroup00/LogVol00</i>)</p>

<p>•An encrypted device (e.g. <i>/dev/mapper/luks-4d5972ea-901c-4584-bd75-1da802417d83</i>)</p>

<p>•A network attached device (e.g. <i>netroot=iscsi:@192.168.0.4::3260::iqn.2009-02.org.example:for.all</i>)</p>
<p>The exact method for locating and preparing will vary. However, to continue with a successful boot, the objective is to locate your root volume and create a symlink <i>/dev/root</i> which points to the file system. For example, the following example demonstrates accessing and booting a root volume that is an encrypted LVM Logical volume.</p>

<p>1.Inspect your partitions using parted</p> <pre># parted /dev/sda -s p
Model: ATA HTS541060G9AT00 (scsi)
Disk /dev/sda: 60.0GB
Sector size (logical/physical): 512B/512B
Partition Table: msdos
Number  Start   End     Size    Type      File system  Flags
1      32.3kB  10.8GB  107MB   primary   ext4         boot
2      10.8GB  55.6GB  44.7GB  logical                lvm</pre> 
<p>2.You recall that your root volume was a LVM logical volume. Scan and activate any logical volumes.</p> <pre># lvm vgscan
# lvm vgchange -ay</pre> 
<p>3.You should see any logical volumes now using the command blkid:</p> <pre># blkid
/dev/sda1: UUID=&quot;3de247f3-5de4-4a44-afc5-1fe179750cf7&quot; TYPE=&quot;ext4&quot;
/dev/sda2: UUID=&quot;Ek4dQw-cOtq-5MJu-OGRF-xz5k-O2l8-wdDj0I&quot; TYPE=&quot;LVM2_member&quot;
/dev/mapper/linux-root: UUID=&quot;def0269e-424b-4752-acf3-1077bf96ad2c&quot; TYPE=&quot;crypto_LUKS&quot;
/dev/mapper/linux-home: UUID=&quot;c69127c1-f153-4ea2-b58e-4cbfa9257c5e&quot; TYPE=&quot;ext4&quot;
/dev/mapper/linux-swap: UUID=&quot;47b4d329-975c-4c08-b218-f9c9bf3635f1&quot; TYPE=&quot;swap&quot;</pre> 
<p>4.From the output above, you recall that your root volume exists on an encrypted block device. Following the guidance disk encryption guidance from the Installation Guide, you unlock your encrypted root volume.</p> <pre># UUID=$(cryptsetup luksUUID /dev/mapper/linux-root)
# cryptsetup luksOpen /dev/mapper/linux-root luks-$UUID
Enter passphrase for /dev/mapper/linux-root:
Key slot 0 unlocked.</pre> 
<p>5.Next, make a symbolic link to the unlocked root volume</p> <pre># ln -s /dev/mapper/luks-$UUID /dev/root</pre> 
<p>6.With the root volume available, you may continue booting the system by exiting the dracut shell</p> <pre># exit</pre> <h3>Additional dracut boot parameters</h3>
<p>For more debugging options, see man:dracut.cmdline[7].</p> <h3>Debugging dracut on shutdown</h3>
<p>To debug the shutdown sequence on systemd systems, you can <i>rd.break</i> on <i>pre-shutdown</i> or <i>shutdown</i>.</p>
<p>To do this from an already booted system:</p>
 <pre># mkdir -p /run/initramfs/etc/cmdline.d
# echo &quot;rd.debug rd.break=pre-shutdown rd.break=shutdown&quot; &gt; /run/initramfs/etc/cmdline.d/debug.conf
# touch /run/initramfs/.need_shutdown</pre> <p>This will give you a dracut shell after the system pivot’ed back in the initramfs.</p> <h2>OPTIONS</h2>
<p><b>--kver</b> <i>&lt;kernel version&gt;</i></p>
<p>Set the kernel version. This enables to specify the kernel version, without specifying the location of the initramfs image. For example:</p>
 <pre># dracut --kver 3.5.0-0.rc7.git1.2.fc18.x86_64</pre> <p><b>-f, --force</b></p>
<p>Overwrite existing initramfs file.</p>
<p><i>&lt;output file&gt;</i> <b>--rebuild</b></p>
<p>Append the current arguments to those with which the input initramfs image was built. This option helps in incrementally building the initramfs for testing. If optional <i>&lt;output file&gt;</i> is not provided, the input initramfs provided to rebuild will be used as output file.</p>
<p><b>-a, --add</b> <i>&lt;list of dracut modules&gt;</i></p>
<p>Add a space-separated list of dracut modules to the default set of modules. If a module appears in both <i>add</i> and <i>omit</i> lists, it will be omitted. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --add &quot;module1 module2&quot;  ...</pre>  <p><b>--force-add</b> <i>&lt;list of dracut modules&gt;</i></p>
<p>A space-separated list of dracut modules appended to the default set of modules when <i>host-only</i> (-H) mode is specified. Unlike --add, --force-add will <i>override</i> omittied (-o) modules; it is thus useful to ensure that a module is added even if it is specified as omitted in configuration files. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --force-add &quot;module1 module2&quot;  ...</pre>  <p><b>-o, --omit</b> <i>&lt;list of dracut modules&gt;</i></p>
<p>Omit a space-separated list of dracut modules. This parameter can be specified multiple times. Warning: Avoid manually omitting dracut modules, as you may inadvertently remove essential ones that dracut can’t detect or warn you about. Using this option is not recommended and is at your own risk.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --omit &quot;module1 module2&quot;  ...</pre>  <p><b>--prefer</b> <i>&lt;list of dracut modules&gt;</i></p>
<p>Add a space-separated list of dracut modules to be preferred. Preferred modules will be included if they are supported by your system, but safely skipped if they are not compatible or have missing dependencies. If a module appears in both <i>prefer</i> and <i>omit</i> lists, it will be omitted. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --prefer &quot;module1 module2&quot;  ...</pre>  <p><b>-m, --modules</b> <i>&lt;list of dracut modules&gt;</i></p>
<p>Specify a space-separated list of dracut modules to call when building the initramfs. Modules are located in <i>/usr/lib/dracut/modules.d</i>. This parameter can be specified multiple times. This option forces dracut to only include the specified dracut modules. In most cases the &quot;--add&quot; option is what you want to use. This option is not recommended to use (use at your own risk).</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --modules &quot;module1 module2&quot;  ...</pre>  <p><b>-d, --drivers</b> <i>&lt;list of kernel modules&gt;</i></p>
<p>Specify a space-separated list of kernel modules to exclusively include in the initramfs. The kernel modules have to be specified without the &quot;.ko&quot; suffix. This parameter can be specified multiple times. This option forces dracut to only include the specified kernel modules. In most cases the &quot;--add-drivers&quot; option is what you want to use. This option is not recommended to use (use at your own risk).</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --drivers &quot;kmodule1 kmodule2&quot;  ...</pre>  <p><b>--add-drivers</b> <i>&lt;list of kernel modules&gt;</i></p>
<p>Specify a space-separated list of kernel modules to add to the initramfs. The kernel modules have to be specified without the &quot;.ko&quot; suffix. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --add-drivers &quot;kmodule1 kmodule2&quot;  ...</pre>  <p><b>--force-drivers</b> <i>&lt;list of kernel modules&gt;</i></p>
<p>See add-drivers above. But in this case it is ensured that the drivers are tried to be loaded early via modprobe.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --force-drivers &quot;kmodule1 kmodule2&quot;  ...</pre>  <p><b>--omit-drivers</b> <i>&lt;list of kernel modules&gt;</i></p>
<p>Specify a space-separated list of kernel modules not to add to the initramfs. The kernel modules have to be specified without the &quot;.ko&quot; suffix. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --omit-drivers &quot;kmodule1 kmodule2&quot;  ...</pre>  <p><b>--filesystems</b> <i>&lt;list of filesystems&gt;</i></p>
<p>Specify a space-separated list of kernel filesystem modules to exclusively include in the generic initramfs. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --filesystems &quot;filesystem1 filesystem2&quot;  ...</pre>  <p><b>-k, --kmoddir</b> <i>&lt;kernel directory&gt;</i></p>
<p>Specify the directory, where to look for kernel modules.</p>
<p><b>--fwdir</b> <i>&lt;dir&gt;[:&lt;dir&gt;...]++</i></p>
<p>Specify additional directories, where to look for firmwares. This parameter can be specified multiple times.</p>
<p><b>--libdirs</b> <i>&lt;list of directories&gt;</i></p>
<p>Specify a space-separated list of directories to look for libraries to include in the generic initramfs. This parameter can be specified multiple times.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --libdirs &quot;dir1 dir2&quot;  ...</pre>  <p><b>--kernel-cmdline &lt;parameters&gt;</b></p>
<p>Specify default kernel command line parameters. Despite its name, this command only sets initrd parameters.</p>
<p><b>--kernel-only</b></p>
<p>Only install kernel drivers and firmware files.</p>
<p><b>--no-kernel</b></p>
<p>Do not install kernel drivers and firmware files.</p>
<p><b>--early-microcode</b></p>
<p>Combine early microcode with ramdisk.</p>
<p><b>--no-early-microcode</b></p>
<p>Do not combine early microcode with ramdisk.</p>
<p><b>--print-cmdline</b></p>
<p>Print part of the kernel command line required to boot for the current disk layout. This option does not return all kernel command line options that dracut might add to the initrd.</p>
<p><b>--mdadmconf</b></p>
<p>Include local <i>/etc/mdadm.conf</i> file.</p>
<p><b>--nomdadmconf</b></p>
<p>Do not include local <i>/etc/mdadm.conf</i> file.</p>
<p><b>--lvmconf</b></p>
<p>Include local <i>/etc/lvm/lvm.conf</i> file.</p>
<p><b>--nolvmconf</b></p>
<p>Do not include local <i>/etc/lvm/lvm.conf</i> file.</p>
<p><b>--nvmf-nbft-mode</b> <i>&lt;mode&gt;</i></p>
<p>Use <i>&lt;mode&gt;</i> for generating <i>rd.nvmf.discover=</i> command line parameters for NVMeoF boot. This parameter is only effective if the <i>nvmf</i> dracut module is in use. Possible values are &quot;static&quot; (add explicit connection parameters for all NVMeoF devices), &quot;nbft&quot; (don’t generate command line entries, rely on autodetection via the NBFT firmware table), and &quot;match&quot; (only generate explicit entries for connections that are not listed in the NBFT). The default is &quot;match&quot;.</p>
<p><b>--fscks</b> <i>&lt;list of fsck tools&gt;</i></p>
<p>Add a space-separated list of fsck tools, in addition to <i>dracut.conf</i>'s specification; the installation is opportunistic (non-existing tools are ignored).</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --fscks &quot;fsck.foo barfsck&quot;  ...</pre>  <p><b>--nofscks</b></p>
<p>Inhibit installation of any fsck tools.</p>
<p><b>--strip</b></p>
<p>Strip binaries in the initramfs (default).</p>
<p><b>--aggressive-strip</b></p>
<p>Strip more than just debug symbol and sections, for a smaller initramfs build. The --strip option must also be specified.</p>
<p><b>--nostrip</b></p>
<p>Do not strip binaries in the initramfs.</p>
<p><b>--hardlink</b></p>
<p>Hardlink files in the initramfs (default).</p>
<p><b>--nohardlink</b></p>
<p>Do not hardlink files in the initramfs.</p>
<p><b>--prefix</b> <i>&lt;dir&gt;</i></p>
<p>Prefix initramfs files with the specified directory.</p>
<p><b>--noprefix</b></p>
<p>Do not prefix initramfs files (default).</p>
<p><b>-h, --help</b></p>
<p>Display help text and exit.</p>
<p><b>--debug</b></p>
<p>Output debug information of the build process.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity level (default is warnings(3)). Could be specified multiple times.</p>
<p><b>--version</b></p>
<p>Display version and exit.</p>
<p><b>-q, --quiet</b></p>
<p>Decrease verbosity level (default is warnings(3)). Could be specified multiple times.</p>
<p><b>-c, --conf</b> <i>&lt;dracut configuration file&gt;</i></p>
<p>Specify configuration file to use.</p><p>Default: <i>/etc/dracut.conf</i></p> <p><b>--confdir</b> <i>&lt;configuration directory&gt;</i></p>
<p>Specify configuration directory to use.</p><p>Default: <i>/etc/dracut.conf.d</i></p> <p><b>--add-confdir</b> <i>&lt;configuration directory&gt;</i></p>
<p>Add an extra configuration directory to use *.conf files from. If the directory is not existed, will look for subdirectory under confdir.</p><p>Default: <i>empty</i></p> <p><b>--tmpdir</b> <i>&lt;temporary directory&gt;</i></p>
<p>Specify temporary directory to use.</p><p>Default: <i>/var/tmp</i></p> <p><b>-r, --sysroot</b> <i>&lt;sysroot directory&gt;</i></p>
<p>Specify the sysroot directory to collect files from. This is useful to create the initramfs image from a cross-compiled sysroot directory. For the extra helper variables, see <b>ENVIRONMENT</b> below.</p><p>Default: <i>empty</i></p> <p><b>--sshkey</b> <i>&lt;sshkey file&gt;</i></p>
<p>SSH key file used with ssh-client module.</p>
<p><b>--logfile</b> <i>&lt;logfile&gt;</i></p>
<p>Logfile to use; overrides any setting from the configuration files.</p><p>Default: <i>/var/log/dracut.log</i></p> <p><b>-l, --local</b></p>
<p>Activates the local mode. dracut will use modules from the current working directory instead of the system-wide installed modules in <i>/usr/lib/dracut/modules.d</i>. This is useful when running dracut from a git checkout.</p>
<p><b>-H, --hostonly</b></p>
<p>Host-only mode: Install files from the host root filesystem, including from directories that are customized by system administrators and users such as /etc and generate host-specific configuration (default). Resilience to minor hardware changes of the generated initramfs is controlled by <i>hostonly-mode</i> .</p>
<p><br/>
<b>Warning</b></p><p>If chrooted to another root other than the real root device, use &quot;--fstab&quot; and <br/> provide a valid <i>/etc/fstab</i>.</p>
 <p><b>-N, --no-hostonly</b></p>
<p>Disable host-only mode.</p>
<p><b>--hostonly-mode</b> <i>&lt;mode&gt;</i></p>
<p>Specify the host-only mode to use. <i>&lt;mode&gt;</i> could be one of &quot;sloppy&quot; or &quot;strict&quot;. In &quot;sloppy&quot; host-only mode, extra drivers and modules will be installed, so minor hardware change won’t make the image unbootable (e.g. changed keyboard), and the image is still portable among similar hosts. With &quot;strict&quot; mode enabled, anything not necessary for booting the local host in its current state will not be included, and modules may do some extra job to save more space. Minor change of hardware or environment could make the image unbootable.</p><p>Default: <i>sloppy</i></p> <p><b>--hostonly-cmdline</b></p>
<p>Allow dracut modules to generate and store host-specific initrd arguments. These arguments will be stored in the <i>etc/cmdline.d</i> directory inside the generated initrd. The kernel cmdline arguments (specified by e.g. bootloader or UKI) take priority over initrd arguments generated by dracut modules. For example the <i>rootfs-block</i> dracut module could store the <i>root=</i> initrd cmdline argument in the <i>etc/cmdline.d</i> directory, which would set the root device if it is not already specified in <i>/proc/cmdline</i>.</p>
<p><b>--no-hostonly-cmdline</b></p>
<p>Do not store kernel command line arguments needed in the initramfs. Ensures that dracut modules are not allowed to generate and store host-specific initrd arguments in the <i>etc/cmdline.d</i> directory inside the generated initrd.</p>
<p><b>--no-hostonly-default-device</b></p>
<p>Do not generate implicit host devices like root, swap, fstab, etc. Use &quot;--mount&quot; or &quot;--add-device&quot; to explicitly add devices as needed.</p>
<p><b>--hostonly-i18n</b></p>
<p>Install only needed keyboard and font files according to the host configuration (default).</p>
<p><b>--no-hostonly-i18n</b></p>
<p>Install all keyboard and font files available.</p>
<p><b>--hostonly-nics</b> <i>&lt;list of nics&gt;</i></p>
<p>Only enable listed NICs in the initramfs. The list can be empty, so other modules can install only the necessary network drivers.</p>
<p><b>--persistent-policy</b> <i>&lt;policy&gt;</i></p>
<p>Use <i>&lt;policy&gt;</i> to address disks and partitions. <i>&lt;policy&gt;</i> can be any directory name found in /dev/disk (e.g. &quot;by-uuid&quot;, &quot;by-label&quot;), or &quot;mapper&quot; to use /dev/mapper device names (default).</p>
<p><b>--fstab</b></p>
<p>Use <i>/etc/fstab</i> instead of <i>/proc/self/mountinfo</i>.</p>
<p><b>--add-fstab</b> <i>&lt;filename&gt;</i></p>
<p>Add entries of <i>&lt;filename&gt;</i> to the initramfs /etc/fstab.</p>
<p><b>--mount</b> &quot;<i>&lt;device&gt;</i> <i>&lt;mountpoint&gt;</i> <i>&lt;filesystem type&gt;</i> [<i>&lt;filesystem options&gt;</i> [<i>&lt;dump frequency&gt;</i> [<i>&lt;fsck order&gt;</i>]]]&quot;</p>
<p>Mount <i>&lt;device&gt;</i> on <i>&lt;mountpoint&gt;</i> with <i>&lt;filesystem type&gt;</i> in the initramfs. <i>&lt;filesystem options&gt;</i>, <i>&lt;dump options&gt;</i> and <i>&lt;fsck order&gt;</i> can be specified, see fstab manpage for the details. The default <i>&lt;filesystem options&gt;</i> is &quot;defaults&quot;. The default <i>&lt;dump frequency&gt;</i> is &quot;0&quot;. The default <i>&lt;fsck order&gt;</i> is &quot;2&quot;.</p>
<p><b>--mount</b> &quot;<i>&lt;mountpoint&gt;</i>&quot;</p>
<p>Like above, but <i>&lt;device&gt;</i>, <i>&lt;filesystem type&gt;</i> and <i>&lt;filesystem options&gt;</i> are determined by looking at the current mounts.</p>
<p><b>--add-device</b> <i>&lt;device&gt;</i></p>
<p>Bring up <i>&lt;device&gt;</i> in initramfs, <i>&lt;device&gt;</i> should be the device name. This can be useful in host-only mode for resume support when your swap is on LVM or an encrypted partition. [NB --device can be used for compatibility with earlier releases]</p>
<p><b>-i, --include</b> <i>&lt;SOURCE&gt;</i> <i>&lt;TARGET&gt;</i></p>
<p>Include the files in the SOURCE directory into the TARGET directory in the final initramfs. If SOURCE is a file, it will be installed to TARGET in the final initramfs. This parameter can be specified multiple times.</p>
<p><b>-I, --install</b> <i>&lt;file list&gt;</i></p>
<p>Install the space separated list of files into the initramfs.</p>
<p><br/>
<b>Note</b></p><p>If the list has multiple arguments, then you have to put these in quotes. For <br/> example:</p>
 <pre># dracut --install &quot;/bin/foo /sbin/bar&quot;  ...</pre>  <p><b>--remove</b> <i>&lt;file/dir list&gt;</i></p>
<p>Remove a space-separated list of files and directories from the initramfs. These <i>file/dir</i> are shell wildcard patterns (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)).</p>
<p><b>--install-optional</b> <i>&lt;file list&gt;</i></p>
<p>Install the space separated list of files into the initramfs, if they exist.</p>
<p><b>--gzip</b></p>
<p>Compress the generated initramfs using gzip.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has gzip decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=gzip -9&quot;.</p>
 <p><b>--bzip2</b></p>
<p>Compress the generated initramfs using bzip2.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has bzip2 decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=bzip2 -9&quot;.</p>
 <p><b>--lzma</b></p>
<p>Compress the generated initramfs using lzma.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has lzma decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=lzma -9 -T0&quot;.</p>
 <p><b>--xz</b></p>
<p>Compress the generated initramfs using xz.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has xz decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=xz --check=crc32 --lzma2=dict=1MiB -T0&quot;.</p>
 <p><b>--lzo</b></p>
<p>Compress the generated initramfs using lzop.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has lzo decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=lzop -9&quot;.</p>
 <p><b>--lz4</b></p>
<p>Compress the generated initramfs using lz4.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has lz4 decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=lz4 -l -9&quot;.</p>
 <p><b>--zstd</b></p>
<p>Compress the generated initramfs using Zstandard.</p>
<p><br/>
<b>Warning</b></p><p>Make sure your kernel has zstd decompression support compiled in, otherwise you <br/> will not be able to boot. Equivalent to &quot;--compress=zstd -15 -q -T0&quot;.</p>
 <p><b>--compress</b> <i>&lt;compressor&gt;</i></p>
<p>Compress the generated initramfs using the passed compression program. If you pass it just the name of a compression program, it will call that program with known-working arguments. If you pass a quoted string with arguments, it will be called with exactly those arguments. Depending on what you pass, this may result in an initramfs that the kernel cannot decompress. The default value can also be set via the <i>INITRD_COMPRESS</i> environment variable.</p>
<p><b>--squash-compressor</b> <i>&lt;compressor&gt;</i></p>
<p>Compress the squashfs image using the passed compressor and compressor specific options for mksquashfs. You can refer to mksquashfs manual for supported compressors and compressor specific options. If squash module is not called when building the initramfs, this option will not take effect.</p>
<p><b>--no-compress</b></p>
<p>Do not compress the generated initramfs. This will override any other compression options.</p>
<p><b>--reproducible</b></p>
<p>Create reproducible images.</p>
<p><b>--no-reproducible</b></p>
<p>Do not create reproducible images.</p>
<p><b>--list-modules</b></p>
<p>List all available dracut modules.</p>
<p><b>-M, --show-modules</b></p>
<p>Print included module’s name to standard output during build.</p>
<p><b>--keep</b></p>
<p>Keep the initramfs temporary directory for debugging purposes.</p>
<p><b>--printconfig</b></p>
<p>Print the computed configuration and exit.</p>
<p><b>--printsize</b></p>
<p>Print out the module install size.</p>
<p><b>--profile</b></p>
<p>Output profile information of the build process.</p>
<p><b>--ro-mnt</b></p>
<p>Mount / and /usr read-only by default.</p>
<p><b>-L, --stdlog</b> <i>&lt;level&gt;</i></p>
<p>[0-6] Specify logging level (to standard error).</p>
 <pre>          0 - suppress any messages
          1 - only fatal errors
          2 - all errors
          3 - warnings
          4 - info
          5 - debug info (here starts lots of output)
          6 - trace info (and even more)</pre> <p><b>--regenerate-all</b></p>
<p>Regenerate all initramfs images at the default location with the kernel versions found on the system. Additional parameters are passed through.</p>
<p><b>-p, --parallel</b></p>
<p>Try to execute tasks in parallel. Currently only supported with <b>--regenerate-all</b> (build initramfs images for all kernel versions simultaneously).</p>
<p><b>--noimageifnotneeded</b></p>
<p><br/> Do not create an image in host-only mode, if no kernel driver is needed and no /etc/cmdline/*.conf will be generated into the initramfs.</p>
<p><b>--loginstall</b> <i>&lt;directory&gt;</i></p>
<p>Log all files installed from the host to <i>&lt;directory&gt;</i>.</p>
<p><b>--uefi</b></p>
<p>Instead of creating an initramfs image, dracut will create an UEFI executable, which can be executed by an UEFI BIOS. The default output filename is <i>&lt;EFI&gt;/EFI/Linux/linux-$kernel$-&lt;MACHINE_ID&gt;-&lt;BUILD_ID&gt;.efi</i>. &lt;EFI&gt; might be <i>/efi</i>, <i>/boot</i> or <i>/boot/efi</i> depending on where the ESP partition is mounted. The &lt;BUILD_ID&gt; is taken from BUILD_ID in <i>/usr/lib/os-release</i> or if it exists <i>/etc/os-release</i> and is left out, if BUILD_ID is non-existent or empty.</p>
<p><b>--ukify</b></p>
<p>Enables using ukify to create UKI (default).</p>
<p><b>--no-uefi</b></p>
<p>Disables UEFI mode.</p>
<p><b>--no-ukify</b></p>
<p>Disables using ukify to create UKI even if ukify is installed.</p>
<p><b>--no-machineid</b></p>
<p>Affects the default output filename of <b>--uefi</b> and will discard the &lt;MACHINE_ID&gt; part.</p>
<p><b>--uefi-stub</b> <i>&lt;file&gt;</i></p>
<p>Specifies the UEFI stub loader, which will load the attached kernel, initramfs and kernel command line and boots the kernel. The default is <i>$prefix/lib/systemd/boot/efi/linux&lt;EFI-MACHINE-TYPE-NAME&gt;.efi.stub</i>.</p>
<p><b>--uefi-splash-image</b> <i>&lt;file&gt;</i></p>
<p>Specifies the UEFI stub loader’s splash image. Requires bitmap (<b>.bmp</b>) image format.</p>
<p><b>--kernel-image</b> <i>&lt;file&gt;</i></p>
<p>Specifies the kernel image, which to include in the UEFI executable. The default is <i>/lib/modules/&lt;KERNEL-VERSION&gt;/vmlinuz</i> or <i>/boot/vmlinuz-&lt;KERNEL-VERSION&gt;</i>.</p>
<p><b>--sbat</b> <i>&lt;parameters&gt;</i></p>
<p>Specifies the SBAT parameters, which to include in the UEFI executable. By default the default SBAT string added is &quot;sbat,1,SBAT Version,sbat,1, <i>.&quot;</i> &lt;https://github.com/rhboot/shim/blob/main/SBAT.md&quot; &quot; &gt;</p>
<p><b>--enhanced-cpio</b></p>
<p>Attempt to use the dracut-cpio binary, which optimizes archive creation for copy-on-write filesystems by using the man:copy_file_range[2] syscall via Rust’s io::copy(). When specified, initramfs archives are also padded to ensure optimal data alignment for extent sharing. To retain reflink data deduplication benefits, this should be used alongside the <b>--no-compress</b> and <b>--nostrip</b> parameters, with initramfs source files, <b>--tmpdir</b> staging area and destination all on the same copy-on-write capable filesystem.</p> <h2>ENVIRONMENT</h2>
<p>Environment variables override settings in configuration files, and command-line options override both.</p>
<p><i>INITRD_COMPRESS</i></p>
<p>sets the default compression program. See <b>--compress</b>.</p>
<p><i>DRACUT_LDCONFIG</i></p>
<p>sets the <i>ldconfig</i> program path and options. Optional. Used for <b>--sysroot</b>.</p><p>Default: <i>ldconfig</i></p> <p><i>PKG_CONFIG</i></p>
<p>sets the <i>pkg-config</i> program path and options. Optional. Most useful together with <b>--sysroot</b>.</p><p>Default: <i>pkg-config</i></p> <p><i>DRACUT_TESTBIN</i></p>
<p>sets the initially tested binary for detecting library paths. Optional. Used for <b>--sysroot</b>. In the cross-compiled sysroot, the default value (<i>/bin/sh</i>) is unusable, as it is an absolute symlink and points outside the sysroot directory.</p><p>Default: <i>/bin/sh</i></p> <p><i>DRACUT_INSTALL</i></p>
<p>overrides path and options for executing <i>dracut-install</i> internally. Optional. Can be used to debug <i>dracut-install</i> while running the main dracut script.</p><p>Default: <i>dracut-install</i></p>
<p>Example: DRACUT_INSTALL=&quot;valgrind dracut-install&quot;</p> <p><i>DRACUT_COMPRESS_BZIP2</i>, <i>DRACUT_COMPRESS_LBZIP2</i>, <i>DRACUT_COMPRESS_LZMA</i>, <i>DRACUT_COMPRESS_XZ</i>, <i>DRACUT_COMPRESS_GZIP</i>, <i>DRACUT_COMPRESS_PIGZ</i>, <i>DRACUT_COMPRESS_LZOP</i>, <i>DRACUT_COMPRESS_ZSTD</i>, <i>DRACUT_COMPRESS_LZ4</i>, <i>DRACUT_COMPRESS_CAT</i></p>
<p>overrides for compression utilities to support using them from non-standard paths.</p><p>Default values are the default compression utility names to be found in <b>PATH</b>.</p> <p><i>DRACUT_ARCH</i></p>
<p>overrides the value of <b>uname -m</b>. Used for <b>--sysroot</b>.</p><p>Default: <i>empty</i> (the value of <b>uname -m</b> on the host system)</p> <p><i>DRACUT_EXTRA_ARGS</i></p>
<p>A string of additional <i>dracut</i> command-line arguments. The value is word-split and prepended to the argument list before option parsing, so explicit flags supplied directly on the command line will override the values set here.</p><p>Arguments that contain spaces must be shell-quoted within the value:</p>
 <pre>DRACUT_EXTRA_ARGS='--add &quot;module1 module2&quot;' dracut</pre> <p><i>SYSTEMD_VERSION</i></p>
<p>overrides systemd version. Used for <b>--sysroot</b>.</p>
<p><i>SYSTEMCTL</i></p>
<p>overrides the systemctl binary. Used for <b>--sysroot</b>.</p>
<p><i>NM_VERSION</i></p>
<p>overrides the NetworkManager version. Used for <b>--sysroot</b>.</p>
<p><i>DRACUT_INSTALL_PATH</i></p>
<p>overrides <b>PATH</b> environment for <b>dracut-install</b> to look for binaries relative to <b>--sysroot</b>. In a cross-compiled environment (e.g. Yocto), PATH points to natively built binaries that are not in the host’s /bin, /usr/bin, etc. <b>dracut-install</b> still needs plain /bin and /usr/bin that are relative to the cross-compiled sysroot.</p><p>Default: <i>PATH</i></p> <p><i>DRACUT_INSTALL_LOG_TARGET</i></p>
<p>overrides <b>DRACUT_LOG_TARGET</b> for <b>dracut-install</b>. It allows running <b>dracut-install</b> with a different log target than <b>dracut</b>.</p><p>Default: <i>DRACUT_LOG_TARGET</i></p> <p><i>DRACUT_INSTALL_LOG_LEVEL</i></p>
<p>overrides <b>DRACUT_LOG_LEVEL</b> for <b>dracut-install</b>. It allows running <b>dracut-install</b> with a different log level than <b>dracut</b>.</p><p>Default: <i>DRACUT_LOG_LEVEL</i></p> <h2>FILES</h2>
<p><i>/var/log/dracut.log</i></p>
<p>logfile of initramfs image creation</p>
<p><i>/tmp/dracut.log</i></p>
<p>logfile of initramfs image creation, if <i>/var/log/dracut.log</i> is not writable</p>
<p><i>/etc/dracut.conf</i></p>
<p>see dracut.conf5</p>
<p><i>/etc/dracut.conf.d/*.conf</i></p>
<p>see dracut.conf5</p>
<p><i>/usr/lib/dracut/dracut.conf.d/*.conf</i></p>
<p>see dracut.conf5</p> <h3>Configuration in the initramfs</h3>
<p><i>/etc/conf.d/</i></p>
<p>Any files found in <i>/etc/conf.d/</i> will be sourced in the initramfs to set initial values. Command line options will override these values set in the configuration files.</p>
<p><i>/etc/cmdline</i></p>
<p>Can contain additional command line options. Deprecated, better use /etc/cmdline.d/*.conf.</p>
<p><i>/etc/cmdline.d/*.conf</i></p>
<p>Can contain additional command line options. It is recommended to use an ordering schema for these conf files in the range of 50-59. Dracut generated conf files are placed in the 10-49 and 60-99 ordering range.</p> <h2>AVAILABILITY</h2>
<p>The dracut command is part of the dracut package and is available from <i></i> &lt;https://github.com/dracut-ng/dracut&gt; <i>&quot;&quot;</i> &lt;&quot;https://github.com/dracut-ng/dracut&quot;&gt;</p> <h2>AUTHORS</h2>
<p>Harald Hoyer</p>
<p>Victor Lowther</p>
<p>Amadeusz Żołnowski</p>
<p>Hannes Reinecke</p>
<p>Daniel Molkentin</p>
<p>Will Woods</p>
<p>Philippe Seewer</p>
<p>Warren Togami</p> <h2>SEE ALSO</h2>
<p>man:dracut.cmdline[7] man:dracut.conf[5] man:lsinitrd[1]</p>

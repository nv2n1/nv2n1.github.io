---
title: "grml2usb(8)"
name: "grml2usb"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grml2usb/"
description: "grml2usb – install Grml ISO(s) on USB device for booting"
---

<p>grml2usb – install Grml ISO(s) on USB device for booting</p> <h2>SYNOPSIS</h2>
<p>grml2usb [ options ] &lt;ISO[s]&gt; &lt;device&gt;</p><p>Important! The Grml team does not take responsibility for loss of any data!</p><h2>INTRODUCTION</h2>
<p>grml2usb installs Grml on a given partition of your USB device and makes it bootable. It provides multiboot ISO support, meaning you can specify several Grml ISOs on the command line at once and select the Grml flavour you would like to boot on the bootprompt then. Note that the <b>first</b> ISO specified on the grml2usb command line will become the default one (that’s the one that will boot when just pressing enter on the bootprompt or wait until the boot timeout matches).</p>

<p><br/>
<b>Important</b></p><p>By default a compatible master boot record (MBR) is installed on the device (being for example /dev/sdX when executing <i>grml2usb grml.iso /dev/sdX1</i>) and syslinux is being used as default bootloader. Avoid installation of the default MBR using the <i>--skip-mbr</i> option or if you encounter any problems with the default MBR consider using <i>--syslinux-mbr</i> instead.</p>
 <h2>OPTIONS</h2>
<p>ISO[s] should be the path to one or multiple grml-ISOs and/or the path to the currently running live-system (being /run/live/medium).</p>
<p>The device either might be a device name like /dev/sdX1 or a directory. When specifying a device name the device is mounted automatically. When specifying a directory grml2usb is assuming that you did set up a bootloader on your own (or don’t need one) and a bootloader won’t be installed automatically.</p>
<p>The following options are supported:</p>
<p><b>--bootoptions=...</b></p>
<p>Use specified bootoptions as default. To use flavour name as a argument for a boot parameter use %flavour which will be expanded to the flavour name. To add multiple bootoptions you can specify the option multiple time.</p>
<p><b>--bootloader-only</b></p>
<p>Do <b>not</b> copy files but instead just install a bootloader. Note that the boot addons are copied to /boot/addons at this stage as well. If you want to skip copying the boot addons consider using the --skip-addons option.</p>
<p><b>--copy-only</b></p>
<p>Copy files only but do <b>not</b> install a bootloader.</p>
<p><b>--dry-run</b></p>
<p>Avoid executing commands, instead show what would be executed. Warning: please notice that the ISO has to be mounted anyway, otherwise identifying the Grml flavour would not be possible.</p>
<p><b>--format</b></p>
<p>Format specified partition with FAT. <b>Important:</b> this will destroy any existing data on the specified partition!</p>
<p><b>--force</b></p>
<p>Force any (possible dangerous) actions requiring manual interaction (like --format).</p>
<p><b>--grub</b></p>
<p>Install grub bootloader instead of (default) syslinux.</p>
<p><b>--grub-mbr</b></p>
<p>Install grub into MBR (Master Boot Record) instead of PBR (Partition Boot Record). Check out the <i>mbr-vs-pbr</i> section in the FAQ of this document for further details.</p>
<p><b>--help</b></p>
<p>Display usage information and exit.</p>
<p><b>--mbr-menu</b></p>
<p>Install master boot record (MBR) with integrated boot menu: interactively choose the partition to boot from, with a timeout to load the default partition, or boot from floppy. When NOT using the --mbr-menu option a MBR with LBA and large disc support but without an integrated boot menu is installed (so it’s not visible at all but instead directly jumps to the bootloader - being grub or syslinux). Note: This options is available only when using the default MBR and won’t have any effect if you’re using the <i>--syslinux-mbr</i> option.</p>
<p><b>--quiet</b></p>
<p>Do not output anything but just errors on console.</p>
<p><b>--skip-addons</b></p>
<p>Do not install /boot/addons/ files (like dos, grub, memdisk,...).</p>
<p><b>--remove-bootoption=...</b></p>
<p>Remove specified bootoption (could be a regex) from existing boot options. Use multiple entries for removing different bootoptions at once.</p>
<p><b>--skip-bootflag</b></p>
<p>Do not check for presence of boot flag on target device.</p>
<p><b>--skip-grub-config</b></p>
<p>Skip generation of grub configuration files. By default the configuration files for syslinux <b>and</b> grub will be written so you’ve a working configuration file no matter whether you’re using grub or syslinux as bootloader.</p>
<p><b>--skip-mbr</b></p>
<p>Do not touch/install the master boot record (MBR).</p>
<p><b>--skip-syslinux-config</b></p>
<p>Skip generation of syslinux configuration files. By default the configuration files for syslinux <b>and</b> grub will be written so you’ve a working configuration file no matter whether you’re using grub or syslinux as bootloader.</p>
<p><b>--skip-usb-check</b></p>
<p>Skip check to verify whether given device is a removable device. Some USB devices are known to report wrong information, when using such a device you can skip grml2usb’s removable device check.</p>
<p><b>--syslinux</b></p>
<p>This option is deprecated and is being left only for backwards compatibility reasons. Syslinux is the default bootloader of grml2usb and therefore the <i>--syslinux</i> option doesn’t have any effects. If you do not want to use syslinux as bootloader consider using the <i>--grub</i> option.</p>
<p><b>--syslinux-mbr</b></p>
<p>Install syslinux' master boot record (MBR, which is booting from the partition with the &quot;active&quot; flag set) instead of the default one. If you encounter any problems with the default MBR you can try using the syslinux MBR instead. If that works for you please let us know so we can adjust our default MBR accordingly.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Return version and exit.</p>
<p><b>--verbose</b></p>
<p>Enable verbose mode.</p> <h2>DEVELOPERS CORNER</h2> <h3>Directory layout on USB device</h3> <pre>boot/ -&gt;
  |-- addons/
  |   |-- ...              [as provided on ISO]
  |-- release/
  |   |-- grml/
  |   |   |-- vmlinuz      [Kernel]
  |   |   |-- initrd.gz    [initramfs]
  |   |-- grml64
  |   |   |-- vmlinuz      [Kernel]
  |   |   |-- initrd.gz    [initramfs]
  |   |-- grml-small
  |   |   |-- vmlinuz
  |   |   |-- initrd.gz
  |   `-- grml64-small
  |       |-- vmlinuz
  |       |-- initrd.gz
  |-- grub/
  |   |-- grml.png         [graphical bootsplash background image for grub2]
  |   |-- grub.cfg         [configuration file for grub2]
  `-- syslinux/
      |-- grml.png         [graphical bootsplash background image for syslinux]
      |-- syslinux.cfg     [main configuration file for syslinux]
      `-- [....]           [several further config files for syslinux]</pre>  <pre>grml/
  |-- grml2usb.txt         [not yet implemented]
  |-- grml-cheatcodes.txt  [list of bootoptions for Grml]
  |-- grml-version.txt     [file containing information about grml-version]
  |-- LICENSE.txt          [license information]
  |-- md5sums              [md5sums of original ISO]
  |-- README.txt           [informational text]
  `-- web/                 [browser related files]
      |-- index.html
      |-- style.css
      `-- images/
          |-- button.png
          |-- favicon.png
          |-- linux.jpg
          `-- logo.png</pre>  <pre>live/
  |-- grml/
  |   |-- filesystem.module    [module specifying which squashfs should be used for grml]
  |   `-- grml.squashfs        [squashfs file for grml]
  |-- grml-small/
  |   |-- filesystem.module    [module specifying which squashfs should be used for grml-small]
  |   `-- grml-small.squashfs  [squashfs file for grml-small]
  `-- ...</pre> <h3>Grabbing the source</h3> <pre>% git clone https://github.com/grml/grml2usb.git</pre> <h3>Developers Debugging Hints</h3>
<p>To play with grml2usb you can avoid using a real device via a loopback file setup, like:</p>
 <pre># dd if=/dev/zero of=~/loopback bs=1M count=100 # adjust size to your needs
# losetup /dev/loop1 ~/loopback</pre> <p>Then create according partitions either running for example:</p>
 <pre># echo -en &quot;n\np\n1\n\n\nt\n6\na\n1\n w\n&quot; | fdisk /dev/loop1</pre> <p>or:</p>
 <pre># parted /dev/loop1 -s &quot;mkpart primary fat32 0 -1s mkfs 1 fat32&quot;</pre> <p>Finally create a filesystem and execute grml2usb as needed:</p>
 <pre># mkfs.vfat /dev/loop1
# grml2usb --bootloader-only /grml/isos/grml-full-2025.08-amd64.iso /dev/loop1</pre> <h3>Performance tracing</h3> <pre># blktrace -d /dev/sdX -o - | blkparse -i -
# grml2usb grml-full-2025.08-amd64.iso /dev/sdX1</pre> <h2>TROUBLESHOOTING AND PITFALLS WHEN BOOTING</h2>
<p>Here is a list of common error messages from BIOS/bootloader when trying to boot from USB.</p>
<table> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">ran out of input data. System halted</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">Everything OK, except for the filesystem used on your USB device. So instead of fat16 you are using for example fat32. Fix: use the appropriate filesystem (fat16 for USB flash drive usually). The Bootsplash might be displayed, the kernel loads but you very soon get the error message.</td> </tr> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">Invalid operating system</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">the partition layout is not ok. Very probably there’s no primary partition (/dev/sdX{1..4}) or none has the flag <i>bootable</i> set.</td> </tr> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">Boot error.</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">Some BIOSses offer different modes for USB booting. The proper mode to boot a USB stick is USB-HDD. If that doesn’t work or is not supported by your system, you need to format your USB-Stick as USB-ZIP. To do this, syslinux contains an utility called mkdiskimage, which you can use to re-format your USB stick in USB-ZIP format running <i>mkdiskimage -4 /dev/sdX 1 64 32</i>. Please be aware that this procedure will erase all data on your stick. After executing mkdiskimage just continue installing as usual (grml2usb ... /dev/sdX4). Note that this is not going to work for any device larger than 8 GB, since mkdiskimage only supports 1024c 256h 63s. For a more detailed explanation, refer to /usr/share/doc/syslinux-common/usbkey.txt.</td> </tr> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">No operating system found.</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">you forgot to set the boot-flag on the partition. Or there really isn’t any operating system at all. :)</td> </tr> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">kernel-panic: unable to mount root-fs...</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">Kernel boots but fails to find the root filesystem. The root= argument in your kernel commandline is pointing to the wrong device. Adjust root=..., consider using root=UUID=....</td> </tr> <tr> <td style="vertical-align: top;"><b>Error message</b></td> <td style="vertical-align: top;">Could not find kernel image: ...</td> </tr> <tr> <td style="vertical-align: top;"><b>Reason</b></td> <td style="vertical-align: top;">either a broken isolinux/syslinux version or a broken BIOS. Check out whether the vendor provides a BIOS update or if using bootloader grub instead of isolinux/syslinux fixes the problem.</td> </tr>
</table>
 <h2>FREQUENTLY ASKED QUESTIONS (FAQ)</h2> <h3>Where can I get grml2usb?</h3>
<p>grml2usb is available as Debian package via <b>the grml-testing Debian repository</b>[1].</p>
<p>If you do not want to (or can’t) use the grml2usb Debian package you can either use the grml2usb git tree running:</p>
 <pre>git clone https://github.com/grml/grml2usb.git
cd grml2usb
sudo ./grml2usb ...</pre> 
<p><br/>
<b>Note</b></p><p>It is <b>NOT</b> enough to have just the grml2usb script itself without the according files provided either via the Debian package or the git tree.</p>
 <h3>Why can’t I just dd the ISO to a USB device?</h3>
<p>Well, you can. :) Starting with Grml 2009.10 the ISOs are dd-able straight out-of-the-box.</p>

<p><br/>
<b>Important</b></p><p>Note that ANY existing data on your USB device will be destroyed when using the dd approach.</p>
 <p>This allows you to dd the Grml ISO to your USB device (use for example <b>rawwrite</b>[2] if you’ve just a Windows system available) running:</p>
 <pre>% dd if=grml-full-2025.08-amd64.iso of=/dev/sdX</pre> <p>where /dev/sdX is your USB device. Of course this doesn’t provide such a flexible system like with grml2usb (no multi-ISO setup, no additional default bootoptions,...) but it’s a nice way to get a working USB boot setup if you don’t have grml2usb available.</p> <h3>What’s the difference between grml2usb and just using dd?</h3>
<p>grml2usb does not remove any data from your USB device and does not alter the partition table at all. grml2usb provides multi-ISO support, support for adding default bootoptions and selecting the bootloader (syslinux vs. grub) without having to manually touch the ISO at all.</p> <h3>What’s grml2iso?</h3>
<p>grml2iso is a script which uses grml2usb to generate a multiboot ISO out of several Grml ISOs. See <i>man grml2iso</i> for further details.</p> <h3>grub-install complains about /sbin/grub-install and/or xfs_freeze?!</h3>
<p>The following message:</p>
 <pre>You shouldn't call /sbin/grub-install. Please call /usr/sbin/grub-install instead!
xfs_freeze: specified file [&quot;/tmp/tmpqaBK6z/boot/grub&quot;] is not on an XFS filesystem</pre> <p>This is &quot;normal&quot;. grub-install sends those messages to stderr. To avoid hiding any possible real error messages grml2usb doesn’t ignore those messages.</p> <h3>grub-install complains about a unary operator?!</h3>
<p>The following message:</p>
 <pre>'/usr/sbin/grub-install: line 374: [: =: unary operator expected'</pre> <p>This is &quot;normal&quot;. Just ignore it. (It usually doesn’t appear on the second invocation on the same device.)</p> <h3>grub-install fails with grub-probe: error: unknown filesystem?!</h3>
<p>The following message:</p>
 <pre>grub-probe: error: unknown filesystem
Auto-detection of a filesystem module failed.
Please specify the module with the option `--modules' explicitly.</pre> <p>usually means that the device partition table says something else than the filesystem on the device. For example using FAT16 as filesystem type and using FAT32 as filesystem on the partition will not work. Either set filesystem type to FAT32 or format the partition using FAT16. It is essential that device partition table and filesystem use the same filesystem type.</p> <h3>grub-setup fails after Attempting to install GRUB to a partition instead of the MBR?!</h3>
<p>The following message:</p>
 <pre>grub-setup: warn: Attempting to install GRUB to a partition instead of the MBR.  This is a BAD idea.
grub-setup: warn: Embedding is not possible.  GRUB can only be installed in this setup by using blocklists.  However, blocklists are UNRELIABLE and its use is discouraged.
grub-setup: error: Cannot read `/grub/core.img' correctly</pre> <p>appears when using grub2 versions older than 1.98 as those version introduced a regression which avoids that grub is being installed into a partition (PBR, Partition Boot Record) instead of MBR (Master Boot Record).</p>
<p>To work around this issue you can either 1) upgrade to grub versions &gt;=1.98, 2) install grub into the MBR (Master Boot Record) using the <i>--grub-mbr</i> option of grml2usb or 3) switch to syslinux as bootmanager (just drop the <i>--grub</i> option).</p> <h3>I’m getting something like Error: /usr/share/grml2usb/grub/splash.xpm.gz can not be read&quot;!?&quot;</h3>
<p>Looks like you’ve only the grml2usb script itself available. Please make sure you’ve the grml2usb Debian package installed. The most resent stable version is available via <b>the grml-testing Debian repository</b>[1]. If you do not have a Debian system please see section Where can I get grml2usb? in this FAQ.</p> <h3>Why do I have to use a FAT16/FAT32 filesystem?</h3>
<p>Syslinux (currently) does not support any other filesystems besides FAT16/FAT32 (though that’s a sane default if you want to share your files with other (operating) systems). If you want to use a different filesystem (like ext2/3) use the bootloader grub instead using grml2usb’s <i>--grub</i> option.</p> <h3>I think I’ve got a really cool idea!</h3>
<p>Great! Please check out <b>the TODO file</b>[3]. Feel free to report your wishes to the author. Patches highly appreciated.</p> <h3>I’ve problems with booting from USB.</h3>
<p>Check out Troubleshooting and Pitfalls when booting.</p> <h3>I’ve found a bug!</h3>
<p>Please report it to the author. Please provide usage examples and output of your grml2usb commandline (consider using the &quot;--verbose&quot; option).</p> <h2>USAGE EXAMPLES</h2> <pre># grml2usb /home/grml/grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install specified ISO on device /dev/sdX1.</p>
 <pre># grml2usb /home/grml/grml-full-2025.08-amd64.iso /home/grml/grml-full-2025.08-arm64.iso  /dev/sdX1</pre> <p>Install specified ISOs on device /dev/sdX1 for multibooting ISOs.</p>
 <pre># grml2usb /run/live/medium /dev/sdX1</pre> <p>Install currently running Grml live system on device /dev/sdX1.</p>
 <pre># grml2usb /run/live/medium /home/grml/grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install currently running Grml live system and the specified ISO on device /dev/sdX1 for multibooting.</p>
 <pre># grml2usb --format /home/grml/grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install specified ISO on device /dev/sdX1 and format partition /dev/sdX1 with FAT filesystem.</p>
 <pre># grml2usb --grub --grub-mbr /home/grml/grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install specified ISO on device /dev/sdX1 and use grub as bootloader (instead of syslinux being the default) and install a master boot record (MBR) to the MBR of /dev/sdX.</p>
 <pre># grml2usb --bootoptions=&quot;lang=de ssh=mysecret&quot; grml-full-2025.08-amd64.iso /dev/sdX1
# grml2usb --bootoptions=&quot;lang=de&quot; --bootoptions=&quot;ssh=mysecret&quot; grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install specified ISO on device /dev/sdX1 and use &quot;lang=de ssh=mysecret&quot; as default bootoptions.</p>
 <pre># grml2usb --remove-bootoption=&quot;vga=791&quot; --remove-bootoption=&quot;nomce&quot; grml-full-2025.08-amd64.iso /dev/sdX1</pre> <p>Install specified ISO on device /dev/sdX1 remove vga=791 and nomce from existing bootoptions.</p>
 <pre># grml2usb --bootoptions=&quot;persistent-path=%flavour_name&quot; grml-full-2025.08-amd64.iso grml-full-2025.08-arm64.iso /dev/sdX1</pre> <p>Install specified ISOs on device /dev/sdx and add parameter persistent-path to every menu entry. %flavour_name will be expanded to the flavour of the specific iso, e.g. grml64 and grml.</p> <h2>ONLINE RESOURCES</h2>
<p>Check out the <b>grml2usb webpage</b>[4], the <b>grml2usb git repository</b>[5] and the wiki for <b>persistency</b>[6].</p> <h2>BUGS</h2>
<p>Please report feedback, bugreports and wishes to the author.</p> <h2>AUTHOR</h2>
<p>Michael Prokop &lt;<b>mika@grml.org</b>[7]&gt;</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the grml-testing Debian repository</dd>
</dl>
<p>https://deb.grml.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>rawwrite</dd>
</dl>
<p>http://www.chrysocome.net/rawwrite</p>
<dl> 
<dt> 3.</dt> 
<dd>the TODO file</dd>
</dl>
<p>https://github.com/grml/grml2usb/blob/master/TODO</p>
<dl> 
<dt> 4.</dt> 
<dd>grml2usb webpage</dd>
</dl>
<p>https://grml.org/grml2usb/</p>
<dl> 
<dt> 5.</dt> 
<dd>grml2usb git repository</dd>
</dl>
<p>https://github.com/grml/grml2usb</p>
<dl> 
<dt> 6.</dt> 
<dd>persistency</dd>
</dl>
<p>https://github.com/grml/grml/wiki/persistency</p>
<dl> 
<dt> 7.</dt> 
<dd>mika@grml.org</dd>
</dl>
<p>mailto:mika@grml.org</p>

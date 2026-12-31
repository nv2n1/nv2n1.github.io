---

title: "mkwinpeimg(1)"
name: "mkwinpeimg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkwinpeimg/"
description: "mkwinpeimg – Make a customized bootable image of Windows PE"
---

<p>mkwinpeimg – Make a customized bootable image of Windows PE</p> <h2>SYNOPSIS</h2>
<pre><code>mkwinpeimg [OPTIONS] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>mkwinpeimg</b> is able to make a bootable image of Windows PE by taking files from a mounted Windows installation ISO image (Vista or later) or the mounted ISO image for the Windows Automated Installation Kit (WAIK) or the WAIK supplement. The <b>--windows-dir</b> and <b>--waik-dir</b> options are used to specify the locations of these mounted ISOs. You only need one or the other. The files that <b>mkwinpeimg</b> will retrieve are <i>boot.wim</i>, <i>bootmgr</i>, <i>boot.sdi</i>, and <i>bcd</i>. If making an ISO image, the file <i>etfsboot.com</i> is also retrieved. Microsoft owns the rights to these files and they are not distributed with wimlib.</p>
<p><b>mkwinpeimg</b> can make two types of bootable images. The default is to make a bootable disk image. The image is not partitioned and is formatted into a FAT filesystem. <b><a href="/docs/linux/man/1-syslinux/">syslinux</a></b>(1) is required to make this type of image, as it is used to chainload <i>bootmgr</i>. Also, <b><a href="/docs/linux/man/1-mtools/">mtools</a></b>(1) is required so that the FAT filesystem can be created without root privileges.</p>
<p>The other type of bootable image that <b>mkwinpeimg</b> can make is a bootable ISO image. To make this type of image, give the <b>--iso</b> option. <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) is required to make this type of image. In <b>--iso</b> mode, you can specify <i>IMAGE</i> as &quot;-&quot; to write the ISO image to standard output.</p>
<p>If you make a disk image, you could put it on a USB drive, and if you make an ISO image, you could put it on a CD. In addition, both types of images can be loaded by the SYSLINUX or PXELINUX bootloaders using the MEMDISK module.</p>
<p>Windows PE itself is contained in the <i>boot.wim</i> file. <b>mkwinpeimg</b> can modify this file before embedding it in a bootable image. The most useful modification is to specify an executable or batch file for Windows PE to execute as soon as it starts up. Use the <b>--start-script</b> <i>FILE</i> option to specify such a file. You may also add arbitrary files to <i>boot.wim</i> by putting them in a directory, then specifying the <b>--overlay</b> <i>DIR</i> option. However, for more extensive modifications, consider modifying the <i>boot.wim</i> file separately using <b><a href="/docs/linux/man/1-wimmountrw/">wimmountrw</a></b>(1) or <b>wimupdate</b>(1), then providing it to <b>mkwinpeimg</b> using the <b>--wim</b> option.</p>
<p><b>mkwinpeimg</b> can also make only a modified <i>boot.wim</i>, rather than a bootable ISO or disk image, if the <b>--only-wim</b> option is given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--iso</b></dt> 
<dd>Make an ISO image instead of a disk image.</dd> 
<dt><b>-o</b>, <b>--only-wim</b></dt> 
<dd>Make neither a disk image nor an ISO image; instead, only make a modified <i>boot.wim</i> file.</dd> 
<dt><b>-W</b>, <b>--windows-dir</b>=<i>DIR</i></dt> 
<dd>Use DIR as the location of the mounted Windows installation ISO image. If neither <b>--windows-dir</b> nor <b>--waik-dir</b> is specified, then the script looks for the mounted ISO in the following default locations: /mnt/windows, /mnt/windows7, /mnt/windows8, and /mnt/windows10.</dd> 
<dt><b>-A</b>, <b>--waik-dir</b>=<i>DIR</i></dt> 
<dd>Get the boot files and boot.wim from the ISO of the Windows Automated Installation Kit mounted on DIR instead of from a Windows installation ISO. This also works if the mounted ISO is for the WAIK supplement rather than the WAIK itself.</dd> 
<dt><b>-s</b>, <b>--start-script</b>=<i>FILE</i></dt> 
<dd>Add FILE to the root directory of Windows PE image and adjust \Windows\System32\winpeshl.ini to execute FILE when Windows PE starts up.</dd> 
<dt><b>-w</b>, <b>--wim</b>=<i>WIM</i></dt> 
<dd>Use WIM as the &quot;boot.wim&quot; file. This defaults to the appropriate WIM file from the Windows ISO, WAIK, or WAIK supplement.</dd> 
<dt><b>-O</b>, <b>--overlay</b>=<i>DIR</i></dt> 
<dd>Adds all the files in DIR to the Windows PE image.</dd> 
<dt><b>-t</b>, <b>--tmp-dir</b>=<i>DIR</i></dt> 
<dd>Use DIR for temporary files. Defaults to a directory made using &quot;mktemp -d&quot;.</dd> 
<dt><b>-a</b>, <b>--arch</b>=<i>ARCH</i></dt> 
<dd>Use the Windows PE version from the Windows Automated Installation Kit (or the WAIK supplement) that has the CPU architecture <i>ARCH</i>. Only valid with <b>--waik-dir</b>. Possible values: &quot;x86&quot; or &quot;amd64&quot;. Default is &quot;x86&quot;. Note: the WAIK also contains a Windows PE image for the ia64 (Itanium) architecture; however, this is not supported by this script.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a bootable disk image of Windows PE from the Windows (Vista or later) installation media mounted on /media/windows:</p> <p>mkwinpeimg --windows-dir=/media/windows winpe.img</p> <p>Create a bootable ISO of Windows PE from the WAIK (or WAIK supplement) mounted on /media/waik, and add all the files in &quot;winpe_overlay&quot; to Windows PE's filesystem:</p> <p>mkwinpeimg --iso --waik-dir=/media/waik --overlay=winpe_overlay winpe.iso</p> <p>Create a bootable image of Windows PE from the Windows installation media mounted on /media/windows, add and make it execute &quot;install.cmd&quot; when it starts up. In this example the image is created in the root directory of the TFTP server for network booting.</p> <p>mkwinpeimg --start-script=install.cmd --windows-dir=/media/windows /var/tftpboot/winpe.img</p> <h2>NOTES</h2>
<p>Microsoft's licenses may limit the things that Windows PE can be used for, and they may limit your rights to redistribute customized versions of Windows PE.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <i>https://wimlib.net/forums/</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1)</p>

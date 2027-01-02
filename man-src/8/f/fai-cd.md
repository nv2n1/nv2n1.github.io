---
title: "fai-cd(8)"
name: "fai-cd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-cd/"
description: "fai-cd – make a bootable CD-ROM or USB stick that performs an FAI"
---

<p>fai-cd – make a bootable CD-ROM or USB stick that performs an FAI</p> <h2>SYNOPSIS</h2>
<pre><code>fai-cd [OPTION] -m MIRROR ISOFILE
fai-cd [OPTION] -B FILE
fai-cd [OPTION] -d URL
fai-cd [OPTION] -S IMAGEFILE</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a bootable ISO CD-ROM image that performs the fully automatic installation from the CD-ROM without an install server. The ISO image will be written to FILE. To create the image the command requires the NFSROOT, configuration space, and optionally a partial mirror (which is created by fai-mirror). The ISO image will contain a compressed squashfs filesystem. This hybrid CD image can be written to an USB stick using <a href="/docs/linux/man/1-dd/">dd</a>(1).</p>
<p>NOTE: By default, fai-cd uses the grub file from /etc/fai/grub.cfg, which is designed for demo purposes. This grub menu passes the &quot;menu&quot; flag to the FAI_FLAGS parameter, which causes a menu with various installation and boot options to be displayed on each boot. To avoid this, you must specify your own grub file using the -g flag, as described below.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b></dt> 
<dd>Create a boot only CD image (also usable for an USB stick) with autodiscover functionality. The CD will scan the subnet for a FAI server. By default it shows a menu with all profiles available from which you can select a type of installation. This image only needs 25MB. You can add the -J option to make the image smaller.</dd> 
<dt><b>-B</b></dt> 
<dd>Create a boot only ISO image which does a network installation. It does not include the nfsroot, the partial mirror and the config space; however for it to automatically initiate the installation -d has to be set. By default CONFIG_SRC will be empty.</dd> 
<dt><b>-b</b></dt> 
<dd>After creating the ISO image burn it by calling <a href="/docs/linux/man/1-wodim/">wodim</a>(1) (a version of cdrecord).</dd> 
<dt><b>-c </b><i>DIRECTORY</i></dt> 
<dd>Override the value of FAI_CONFIGDIR set in nfsroot.conf.</dd> 
<dt><b>-C </b><i>DIRECTORY</i></dt> 
<dd>Use DIRECTORY as the configuration directory instead of the default /etc/fai. You can also set the environment variable FAI_ETC_DIR.</dd> 
<dt><b>-d </b><i>URL</i></dt> 
<dd>Do not include the config space in the image. Instead set the variable to the location of the config space to URL. This sets FAI_CONFIG_SRC in the grub config, which is obtained from the FAI configuration dir (see -C). Set it to &quot;&quot; to not set FAI_CONFIG_SRC at all. If not set, the config space is taken from FAI_CONFIGDIR and copied to /var/lib/fai/config in the image. Currently no file: is allowed here, instead set FAI_CONFIGDIR in nfsroot.conf(5).</dd> 
<dt><b>-e</b></dt> 
<dd>Exclude the directory /var/tmp from the nfsroot. You may put the file base.tar.xz in the configuration space into the subdirectory basefiles. This option will save about 50MB of disk space. This option will exclude the directory even when -H is given.</dd> 
<dt><b>-f</b></dt> 
<dd>Force removal of an existing ISO image before creating a new one.</dd> 
<dt><b>-g </b><i>FILE</i></dt> 
<dd>Use FILE as the grub.cfg file. The script will look for FILE in CFDIR. If FILE is located in another directory then a full path must be specified. If not specified, use /etc/fai/grub.cfg.</dd> 
<dt><b>-h</b></dt> 
<dd>Show simple help and version.</dd> 
<dt><b>-H</b></dt> 
<dd>Do not hide directories. Using this option will consume about 45MB more disk space on your media. By default, some directories like man pages and locales are hidden and will not be put onto the CD or the USB stick.</dd> 
<dt><b>-J</b></dt> 
<dd>Use xz compression when calling mksquashfs. Default is zstd, which is much faster.</dd> 
<dt><b>-M </b></dt> 
<dd>Do not add the package mirror to the CD. Packages that would be fetched from the mirror are obtained from the normal sources configured elsewhere, usually remote repositories.</dd> 
<dt><b>-m </b><i>DIRECTORY</i></dt> 
<dd>Use DIRECTORY as partial FAI mirror. This option is mandatory, unless you use -M or -B.</dd> 
<dt><b>-n </b><i>DIRECTORY</i></dt> 
<dd>Override the value of NFSROOT set in nfsroot.conf.</dd> 
<dt><b>-s </b><i>blocks</i></dt> 
<dd>This option is now unused and will be ignored.</dd> 
<dt><b>-S</b></dt> 
<dd>Create a squashfs image file instead of a complete iso. The image contains the nfsroot and can be fetched through various ways over the network. For an example, see the section &quot;FAI without NFS&quot; in the FAI Guide.</dd> 
<dt><b>-V</b></dt> 
<dd>Set the volume id of the ISO. Default id is FAI_CD. You also must adjust the CDLABEL in /etc/fai/grub.cfg, or use -g and specify your own grub.cfg.</dd>
</dl> <h2>EXAMPLES</h2>
<p>After you've created a mirror with fai-mirror in /media/mirror, you can create a CD using:</p>
<p> <br/> # fai-cd -m /media/mirror fai-cd.iso</p>
<p>If you want to create a bootable USB stick (here /dev/sdf), write the CD image to the stick via <a href="/docs/linux/man/1-dd/">dd</a>(1).</p>
<p> <br/> # dd if=fai-cd.iso of=/dev/sdf bs=1M</p>

<p><b>Building a live ISO</b>:</p>
<p>You can create a live ISO using two FAI commands. First, you need to build your own live environment, containing all software including configuration that you like to use. Using the command &quot;fai dirinstall&quot; you do an installation using the FAI config space into a directory which will become your live system. After that you create a bootable ISO which includes this directory tree.</p>
<p>Define the FAI classes:</p>
<p>cl=&quot;DEBIAN,BOOKWORM64,AMD64,FAIBASE,XFCE,XORG,DHCPC,DEMO,LIVEISO,LAST&quot;</p>
<p>Build the live environment directory tree:</p>
<p> <br/> # LC_ALL=C fai -v dirinstall -u xfce33 -c $cl \ <br/> -s file:///srv/fai/config /srv/xfce</p>
<p>Then create the live ISO:</p>
<p> <br/> # fai-cd -s500 -MH -d none -g /etc/fai/grub.cfg.live \ <br/> -n /srv/xfce live.iso</p>
<p>Hint: The FAI nfsroot is not needed when building a live ISO.</p>
<p><b>More advanced usage</b>:</p>
<p>You can build a special installation ISO for an USB stick that contains the config space on a writeable partition instead inside the read-only ISO. The log files of the installations will be save to this partition. After you have created the mirror in /tmp/mirror, build the ISO using the following two commands:</p>
<p> <br/> # fai-cd -d detect:// -m /tmp/mirror fai.iso <br/> # mk-data-partition -c fai.iso /srv/fai/config</p>
<p>After that copy this ISO onto the USB stick.</p>
<p>It is possible to install over the network without using NFS, i.e. by getting the nfsroot via an http request. To do so you have to create a squashfs image using the following command:</p>
<p> <br/> # fai-cd -S squashfs.img</p>
<p>In addition to that you can create said image without a config space and without a mirror. This is useful for when you want to avoid creating a new image after modifying your config space or updating your mirror:</p>
<p> <br/> # fai-cd -d &quot;&quot; -SMeJ squashfs.img</p>
<p>To fetch the image via http, use the following kernel command line option:</p>
<p> <br/> root=live:http://your_server_or_IP/path/to/squashfs.img</p>
<p>Create the autodiscover boot image:</p>
<p> <br/> # fai-cd -JAg /etc/fai/grub.cfg.autodiscover fai-autod.iso</p>
<p>Create a minimalistic compressed network boot ISO image (~60MB) without nfsroot, the partial mirror and basefiles:</p>
<p> <br/> # fai-cd -BMJe fai-cd.iso</p>
<p>This ISO image can even be further reduced in size using the -s flag to fai-make-nfsroot(8).</p>
<p>Specify your own grub file:</p>
<p> <br/> # fai-cd -g /srv/fai/config/my_extras/grub.cfg -m /srv/fai/mirror /srv/fai/iso/fai-cd.iso</p>
 <h2>NOTES</h2>
<p>Additional kernel command line options can be found in the man page of <a href="/docs/linux/man/7-dracut-cmdline/">dracut.cmdline</a>(7). fai-cd needs enough disk space in TMPDIR (/tmp by default) for creating the compressed filesystem. You may want to set it to another directories, before calling fai-cd.</p>
 <h2>SEE ALSO</h2>
<p><b>fai-mirror(1)</b></p>
<p><b><a href="/docs/linux/man/1-mksquashfs/">mksquashfs</a>(1)</b></p>
<p><b>fai-make-nfsroot(8)</b></p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fai/fai.conf</i></dt> 
<dd>The FAI configuration file.</dd> 
<dt><i>/etc/fai/grub.cfg</i></dt> 
<dd>The default grub2 menu configuration file for fai-cd.</dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>

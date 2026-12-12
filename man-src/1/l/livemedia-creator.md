---

title: "livemedia-creator(1)"
name: "livemedia-creator"
section: "1"
letter: "l"
url: "/docs/linux/man/1-livemedia-creator/"
description: "livemedia-creator – Create live install media"
---

<p> livemedia-creator &#8211; Create live install media </p>
<h2>SYNOPSIS</h2>
<p> livemedia-creator [-h]<br/>
&nbsp;(--make-iso | --make-disk | --make-fsimage | --make-appliance | --make-ami | --make-tar | --make-pxe-live | --make-ostree-live)<br/>
&nbsp;[--iso ISO]&nbsp;[--disk-image DISK_IMAGE]<br/>
&nbsp;[--fs-image FS_IMAGE]&nbsp;[--ks KS]<br/>
&nbsp;[--image-name IMAGE_NAME]&nbsp;[--image-only]<br/>
&nbsp;[--fs-label FS_LABEL]<br/>
&nbsp;[--compression]&nbsp;[--compress-arg]<br/>
&nbsp;[--live-rootfs-size LIVE_ROOTFS_SIZE]<br/>
&nbsp;[--live-rootfs-keep-size LIVE_ROOTFS_KEEP_SIZE]<br/>
&nbsp;[--keep-image]&nbsp;[--no-virt]&nbsp;[--proxy PROXY]<br/>
&nbsp;[--anaconda-arg ANACONDA_ARGS]<br/>
&nbsp;[--armplatform ARMPLATFORM]&nbsp;[--location LOCATION]<br/>
&nbsp;[--logfile LOGFILE]<br/>
&nbsp;[--lorax-templates LORAX_TEMPLATES]&nbsp;[--tmp TMP]<br/>
&nbsp;[--resultdir RESULT_DIR]&nbsp;[--app-name APP_NAME]<br/>
&nbsp;[--app-template APP_TEMPLATE]&nbsp;[--app-file APP_FILE]<br/>
&nbsp;[--ram MEMORY]&nbsp;[--vcpus VCPUS]&nbsp;[--vnc VNC]<br/>
&nbsp;[--arch ARCH]&nbsp;[--kernel-args KERNEL_ARGS]<br/>
&nbsp;[--dracut-arg DRACUT_ARGS]&nbsp;[--title TITLE]<br/>
&nbsp;[--project PROJECT]&nbsp;[--releasever RELEASEVER]<br/>
&nbsp;[--volid VOLID]&nbsp;[--squashfs_args SQUASHFS_ARGS] </p>
<h2>DESCRIPTION</h2>
<p> livemedia-creator uses Anaconda, kickstart and Lorax to create bootable media that use the same install path as a normal system install. It can be used to make live isos, bootable (partitioned) disk images and filesystem images for use with virtualization. </p>
<p> The general idea is to use virt-install to install into a disk image and then use the disk image to create the bootable media. </p>
<p> livemedia-creator --help will describe all of the options available. At the minimum you need: </p>
<p> --make-iso to create a final bootable .iso --iso to specify the Anaconda install media to use with virt-install --ks is the kickstart to use to install the system </p>
<h2>OPTIONAL ARGUMENTS:</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd> show this help message and exit </dd>
<dt><code>--make-iso</code></dt>
<dd> Build a live iso </dd>
<dt><code>--make-disk</code></dt>
<dd> Build a partitioned disk image </dd>
<dt><code>--make-fsimage</code></dt>
<dd> Build a filesystem image </dd>
<dt><code>--make-appliance</code></dt>
<dd> Build an appliance image and XML description </dd>
<dt><code>--make-ami</code></dt>
<dd> Build an ami image </dd>
<dt><code>--make-tar</code></dt>
<dd> Build a tar of the root filesystem. Defaults to root.tar.xz </dd>
<dt><code>--make-pxe-live</code></dt>
<dd> Build a live pxe boot squashfs image </dd>
<dt><code>--make-ostree-live</code></dt>
<dd> Build a live pxe boot squashfs image of Atomic Host </dd>
<dt><code>--iso ISO</code></dt>
<dd> Anaconda installation .iso path to use for virt-install </dd>
<dt><code>--disk-image DISK_IMAGE</code></dt>
<dd> Path to disk image to use for creating final image </dd>
<dt><code>--fs-image FS_IMAGE</code></dt>
<dd> Path to existing filesystem image to use for creating final image. </dd>
<dt><code>--qcow2</code></dt>
<dd> Create qcow2 image instead of raw sparse image when making disk images. </dd>
<dt><code>--qcow2-arg</code></dt>
<dd> Arguments to pass to qemu-img. Pass once for each argument &gt;&gt;&gt;&gt;&gt;&gt;&gt; d04a99e&#8230; livemedia-creator: Add support for making tarfiles </dd>
<dt><code>--compression</code></dt>
<dd> Compression binary for make-tar. xz, lzma, gzip, and bzip2 are supported. xz is the default. </dd>
<dt><code>--compress-arg</code></dt>
<dd> Arguments to pass to compression. Pass once for each argument </dd>
<dt><code>--ks KS</code></dt>
<dd> Kickstart file defining the install. </dd>
<dt><code>--image-name IMAGE_NAME</code></dt>
<dd> Name of fs/disk image to create. Default is a random name. </dd>
<dt><code>--image-only</code></dt>
<dd> Exit after creating fs/disk image. </dd>
<dt><code>--keep-image</code></dt>
<dd> Keep raw disk image after .iso creation </dd>
<dt><code>--no-virt</code></dt>
<dd> Use Anaconda&#8217;s image install instead of virt-install </dd>
<dt><code>--proxy PROXY</code></dt>
<dd> proxy URL to use for the install </dd>
<dt><code>--anaconda-arg ANACONDA_ARGS</code></dt>
<dd> Additional argument to pass to anaconda (no-virt mode). Pass once for eachargument </dd>
<dt><code>--armplatform ARMPLATFORM</code></dt>
<dd> the platform to use when creating images for ARM, i.e., highbank, mvebu, omap,tegra, etc. </dd>
<dt><code>--location LOCATION</code></dt>
<dd> location of iso directory tree with initrd.img and vmlinuz. Used to run virt-install with a newer initrd than the iso. </dd>
<dt><code>--logfile LOGFILE</code></dt>
<dd> Path to logfile </dd>
<dt><code>--lorax-templates LORAX_TEMPLATES</code></dt>
<dd> Path to mako templates for lorax </dd>
<dt><code>--tmp TMP</code></dt>
<dd> Top level temporary directory </dd>
<dt><code>--resultdir RESULT_DIR</code></dt>
<dd> Directory to copy the resulting images and iso into. Defaults to the temporaryworking directory </dd>
<dt><code>--title TITLE</code></dt>
<dd> Substituted for @TITLE@ in bootloader config files </dd>
<dt><code>--project PROJECT</code></dt>
<dd> substituted for @PROJECT@ in bootloader config files </dd>
<dt><code>--releasever RELEASEVER</code></dt>
<dd> substituted for @VERSION@ in bootloader config files </dd>
<dt><code>--volid VOLID</code></dt>
<dd> volume id </dd>
<dt><code>--squashfs_args SQUASHFS_ARGS</code></dt>
<dd> additional squashfs args </dd>
</dl>
<h2>APPLIANCE ARGUMENTS:</h2>
<dl>
<dt><code>--app-name APP_NAME</code></dt>
<dd> Name of appliance to pass to template </dd>
<dt><code>--app-template APP_TEMPLATE</code></dt>
<dd> Path to template to use for appliance data. </dd>
<dt><code>--app-file APP_FILE</code></dt>
<dd> Appliance template results file. </dd>
</dl>
<h2>PXE-LIVE ARGUMENTS:</h2>
<dl>
<dt><code>--live-rootfs-size</code></dt>
<dd> Size of root filesystem of live image in GiB. By default approximate size of space used in root filesystem is used. </dd>
<dt><code>--live-rootfs-keep-size</code></dt>
<dd> Keep the size of original root filesystem (rounded down to GiB) in live image </dd>
</dl>
<h2>VIRT-INSTALL ARGUMENTS:</h2>
<dl>
<dt><code>--ram MEMORY</code></dt>
<dd> Memory to allocate for installer in megabytes. </dd>
<dt><code>--vcpus VCPUS</code></dt>
<dd> Passed to --vcpus command </dd>
<dt><code>--vnc VNC</code></dt>
<dd> Passed to --graphics command </dd>
<dt><code>--arch ARCH</code></dt>
<dd> Passed to --arch command </dd>
<dt><code>--kernel-args KERNEL_ARGS</code></dt>
<dd> Additional argument to pass to the installation kernel </dd>
</dl>
<h2>DRACUT ARGUMENTS:</h2>
<dl>
<dt><code>--dracut-arg DRACUT_ARGS</code></dt>
<dd> Argument to pass to dracut when rebuilding the initramfs. Pass this once foreach argument. NOTE: this overrides the default. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> Documentation in /usr/share/docs/lorax/README.livemedia-creator </p>
<h2>AUTHOR</h2>
<pre>
Brian C. Lane
</pre>

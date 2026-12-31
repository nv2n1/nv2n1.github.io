---

title: "wimlib-imagex-unmount(1)"
name: "wimlib-imagex-unmount"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-unmount/"
description: "wimmount, wimmountrw, wimunmount – Mount or unmount a WIM image"
---

<p>wimmount, wimmountrw, wimunmount – Mount or unmount a WIM image</p> <h2>SYNOPSIS</h2>
<pre><code>wimmount WIMFILE [IMAGE] DIRECTORY [OPTION...]
wimmountrw WIMFILE [IMAGE] DIRECTORY [OPTION...]
wimunmount DIRECTORY [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>On Linux, the <b>wimmount</b> (equivalently: <b>wimlib-imagex mount</b>) and <b>wimmountrw</b> (equivalently: <b>wimlib-imagex mountrw</b>) commands mount the specified <i>IMAGE</i> in the Windows Imaging (WIM) archive <i>WIMFILE</i> on the directory <i>DIRECTORY</i> using FUSE (Filesystem in Userspace). <b>wimmount</b> will mount the image read-only, while <b>wimmountrw</b> will mount the image read-write.</p>
<p><i>IMAGE</i> specifies the image in <i>WIMFILE</i> to mount. It may be the 1-based index of an image or the name of an image. It may be omitted if <i>WIMFILE</i> contains only one image. You can use <b>wiminfo</b>(1) to list the images contained in <i>WIMFILE</i>.</p>
<p>The WIM image can be unmounted using <b>wimunmount</b> (equivalently: <b>wimlib-imagex unmount</b>). Changes made to an image mounted read-write will be discarded unless the <b>--commit</b> flag is provided to <b>wimunmount</b>.</p> <h2>DATA AND METADATA SUPPORT</h2>
<p>WIM images can contain a variety of types of files and file metadata, some of which is Windows-specific. Currently, the mount feature can translate some, but not all, Windows concepts to Linux equivalents. Briefly, the following features are <i>supported</i> (read/write):</p>
<dl> 
<dt>•</dt> 
<dd>Hard links</dd> 
<dt>•</dt> 
<dd>Symbolic links. Native Windows symbolic links and junctions in a mounted WIM image will automatically be translated into UNIX symbolic links, potentially with their targets fixed to be valid given the actual mountpoint directory. UNIX symbolic links created in a read-write mounted WIM image will automatically be translated into native Windows symbolic links.</dd> 
<dt>•</dt> 
<dd>Named data streams (mostly). See the <b>--streams-interface</b> option.</dd>
</dl>
<p>In addition, standard UNIX file permissions (owner, group, and mode) and special files are supported if the <b>--unix-data</b> option is used.</p>
<p>However, the following features are <i>unsupported</i> and not exposed in mounted images:</p>
<dl> 
<dt>•</dt> 
<dd>Windows security descriptors. New files are not given security descriptors.</dd> 
<dt>•</dt> 
<dd>DOS names (8.3 names) (short names). New files are not given DOS names.</dd> 
<dt>•</dt> 
<dd>Windows file attributes. New files are assigned default attributes based on the UNIX file mode bits.</dd> 
<dt>•</dt> 
<dd>Object IDs. New files are not given object IDs.</dd> 
<dt>•</dt> 
<dd>EFS-encrypted files. The files themselves will be visible in mounted WIM images but their data will not be available.</dd> 
<dt>•</dt> 
<dd>Extended attributes. Although wimlib supports WIM images containing extended attributes, these are not yet exposed in mounted WIM images. (This may be implemented in the future, though it would conflict with the use of extended attributes to expose Windows concepts like named data streams.)</dd>
</dl> <h2>SPLIT WIMS</h2>
<p>You may use <b>wimmount</b> to mount an image from a split WIM read-only. However, you may not mount an image from a split WIM read-write.</p>
<p>The <i>WIMFILE</i> argument must specify the first part of the split WIM, while the additional parts of the split WIM must be specified in one or more <b>--ref</b>=&quot;<i>GLOB</i>&quot; options. Since globbing is built into the <b>--ref</b> option, typically only one <b>--ref</b> option is necessary. For example, the names for the split WIM parts usually go something like:</p>
 <pre>mywim.swm
mywim2.swm
mywim3.swm
mywim4.swm
mywim5.swm</pre> <pre>To mount the first image of this split WIM to the directory &quot;dir&quot;, run:</pre>
 <pre>wimmount mywim.swm 1 dir --ref=&quot;mywim*.swm&quot;</pre> <h2>NOTES</h2>
<p><i>Availability</i>: Mounting WIM images is only supported on Linux-based systems. These commands will not work on other platforms. Furthermore, the library cannot have been configured <b>--without-fuse</b>.</p>
<p><i>Multiple mounts</i>: You are free to mount many WIM images at the same time, provided that there are not two images mounted read-write from the same file at the same time.</p>
<p><i>Appends vs. rebuilds</i>: By default, changes to a read-write WIM are made in-place by appending to the WIM. This is nice for big WIM files, since the entire file doesn't have to be rebuilt to make a small change. But, if you are making many changes to a read-write mounted WIM, especially deleting large files, it is suggested to provide the <b>--rebuild</b> option to <b>wimunmount</b> to force the WIM to be rebuilt, or else run <b>wimoptimize</b> afterwards.</p>
<p><i>ESD files (solid WIMs)</i>: You can mount version 3584 WIMs, which usually contain LZMS-compressed solid resources and may carry the <i>.esd</i> file extension rather than <i>.wim</i>. However, such files are not designed for random access, so reading data from them when mounted may be very slow. In addition, <i>.esd</i> files downloaded directly by the Windows 8 web downloader have encrypted segments, and wimlib cannot mount such files until they are first decrypted.</p> <h2>MOUNT OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before mounting the WIM image, verify the integrity of the WIM if it contains extra integrity information.</dd> 
<dt><b>--streams-interface</b>=<i>INTERFACE</i></dt> 
<dd>This option is inspired by the <b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8) filesystem driver. It controls how named data streams (also called &quot;alternate data streams&quot;) in WIM files are made available.</dd>
<dd>If &quot;none&quot;, it will be impossible to read or write the named data streams.</dd> 
 
<dd>If &quot;xattr&quot; (default), named data streams will be accessible through extended file attributes, unless this support was disabled when compiling wimlib. The named data streams may be accessed through extended attributes named &quot;user.*&quot;, where the * is the name of the named data stream. See <b><a href="/docs/linux/man/1-setfattr/">setfattr</a></b>(1) and <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1). Note that this is not an ideal interface, since named data streams may be larger than the maximum allowed extended attribute size.</dd> 
 
<dd>If &quot;windows&quot;, the named data streams will be accessible by specifying the filename, then a colon, then the name of the named data stream; for example, &quot;myfile:mystream&quot;.</dd></dl>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Turn on debugging information printed by the FUSE library, and do not fork into the background.</dd> 
<dt><b>--ref</b>=&quot;<i>GLOB</i>&quot;</dt> 
<dd>File glob of additional WIMs or split WIM parts to reference resources from. See <b>SPLIT_WIMS</b>. This option can be specified multiple times. Note: <i>GLOB</i> is listed in quotes because it is interpreted by <b>wimlib-imagex</b> and may need to be quoted to protect against shell expansion.</dd> 
<dt><b>--staging-dir</b>=<i>DIR</i></dt> 
<dd>Store temporary staging files in a subdirectory of the directory <i>DIR</i>. Only valid for <b>wimmountrw</b>.</dd> 
<dt><b>--unix-data</b></dt> 
<dd>Honor UNIX-specific metadata that was captured by <b>wimcapture</b> with the <b>--unix-data option</b>. By default, <b>wimmount</b> (and <b>wimmountrw</b>) will ignore both Windows-style security descriptors and UNIX-specific metadata. In this default mode, all files will simply be owned by the user running <b>wimmount</b> and will have mode 0777. (They will still not be accessible to other users unless you also specify <b>--allow-other</b>.) If you instead provide the <b>--unix-data</b> option, these default permissions will be overridden on a per-file basis with the UNIX-specific metadata from the WIM image when available, and in the case of <b>wimmountrw</b> it will also be possible to change the UNIX permissions on files in the mounted image using the standard UNIX tools and functions, and (if appropriately privileged) create UNIX special files such as device nodes.</dd> 
<dt><b>--allow-other</b></dt> 
<dd>Pass the <b>allow_other</b> option to the FUSE mount. See <b>mount.fuse</b> (8). Note: to do this as a non-root user, <b>user_allow_other</b> needs to be specified in /etc/fuse.conf.</dd>
</dl> <h2>UNMOUNT OPTIONS</h2>
<dl> 
<dt><b>--commit</b></dt> 
<dd>Update the WIM file with the changes that have been made. Has no effect if the mount is read-only.</dd> 
<dt><b>--force</b></dt> 
<dd>In combination with <b>--commit</b>, force the WIM image to be committed even if there are open file descriptors to the WIM image. Any such file descriptors will be immediately closed, and the WIM image will be committed and unmounted.</dd> 
<dt><b>--check</b></dt> 
<dd>If committing changes to the WIM, include extra integrity information, even if it was not present before.</dd> 
<dt><b>--rebuild</b></dt> 
<dd>Rebuild the entire WIM rather than appending any new data to the end of it. Rebuilding the WIM is slower, but will save a little bit of space that would otherwise be left as a hole in the WIM. Even more space will be saved if the read-write mount resulted in streams being deleted from the WIM. Also see</dd> 
<dt><b>--new-image</b></dt> 
<dd>In combination with <b>--commit</b> for a read-write mounted image, causes the modified image to be committed as a new, unnamed image appended to the WIM archive. The original image will be unmodified.</dd>
</dl> <h2>IMPLEMENTATION DETAILS</h2>
<p>Since a WIM is an archive and not a filesystem per se, <b>wimmountrw</b> creates a temporary staging directory to contain files that are created or modified. This directory is located in the same directory as <i>WIMFILE</i> by default, but the location can be set using the <b>--staging-dir</b> option. When the filesystem is unmounted with <b>--commit</b>, the WIM is modified in-place (or rebuilt completely with <b>--rebuild</b>), merging in the staging files as needed. Then, the temporary staging directory is deleted.</p>
<p><b>wimunmount</b> runs in a separate process from the process that previously ran <b>wimmount</b>. When unmounting a read-write mounted WIM image with <b>--commit</b>, these two processes communicate using a POSIX message queue so that the unmount process can track the progress of the mount process. See <i>src/mount_image.c</i> in the source code for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1)</p>

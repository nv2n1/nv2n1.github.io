---
title: "lfs-mirror-split(1)"
name: "lfs-mirror-split"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-split/"
description: "lfs-mirror-split – split a specified mirror from an existing mirrored file"
---

<p>lfs-mirror-split – split a specified mirror from an existing mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror split</code></td> <td>{<b>--mirror-id</b> <i>MIRROR_ID</i> | <b>--component-id</b>|<b>--comp-id</b>|<b>-I</b> <i>COMP_ID</i> | <b>--pool</b> <i>POOL</i>} [<b>--destroy</b>|<b>-d</b>] [<b>-f</b> <i>NEW_FILE</i>] <i>MIRRORED_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command splits a mirror with mirror ID <i>MIRROR_ID</i> or containing a component with <i>COMP_ID</i> or containing a component on <i>POOL</i> out of a mirrored file specified by the path name <i>MIRRORED_FILE</i>. By default, the layout of the split mirror will be stored into a new file named <i>MIRRORED_FILE</i>.mirror~<i>MIRROR_ID</i>. If <b>-f</b> <i>NEW_FILE</i> option is specified, then the layout of the split mirror will be stored into the named file. If <i>MIRRORED_FILE</i> has only one mirror existing after split, it will be converted to a regular non-mirrored file.</p>
<p>If the original <i>MIRRORED_FILE</i> is not a mirrored file, then the command will return an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mirror-id</b><i> MIRROR_ID</i></dt> 
<dd>The numerical unique identifier for a mirror. The mirror ID is unique within a mirrored file and is automatically assigned at file creation or extension time. It can be fetched by <b>lfs getstripe</b> command (see <b>lfs</b>(1)).</dd> 
<dt><b>--comp-id</b><i> COMP_ID</i></dt> 
<dd>The numerical unique identifier for a component contained within a mirror.</dd> 
<dt><b>--pool</b><i> POOL</i></dt> 
<dd>The pool storing a component contained within a mirror.</dd> 
<dt><b>-d</b>, <b>--destroy</b></dt> 
<dd>This option indicates the split mirror will be destroyed.</dd>
</dl>
<p>This option is mandatory on encrypted files when the encryption key is not available. Otherwise operation results in <b>-ENOKEY</b>.</p>
<dl> 
<dt><b>-f</b><i> NEW_FILE</i></dt> 
<dd>This option indicates the layout of the split mirror will be stored into <i>NEW_FILE</i>.</dd>
</dl>
<p>This option cannot be used on encrypted files when the encryption key is not available. It will result in <b>-ENOKEY</b>.</p> <h2>EXAMPLES</h2>
<p>Split a mirror with ID 1 out of /mnt/lustre/file1 and store it into /mnt/lustre/file1.mirror~1:</p> <pre><b># lfs mirror split --mirror-id 1 /mnt/lustre/file1</b>
</pre> <p>Split a mirror with ID 2 out of /mnt/lustre/file1 and destroy it:</p> <pre><b># lfs mirror split --mirror-id 2 -d /mnt/lustre/file1</b>
</pre> <p>Split a mirror with ID 3 out of /mnt/lustre/file1 and store it into /mnt/lustre/file2:</p> <pre><b># lfs mirror split --mirror-id 3 -f /mnt/lustre/file2 /mnt/lustre/file1</b>
</pre> <p>Split a mirror containing the component with ID 65537 out of /mnt/lustre/file1 and destroy it:</p> <pre><b># lfs mirror split --comp-id 65537 -d /mnt/lustre/file1</b>
</pre> <p>Split a mirror on pool lustre-nvme out of /mnt/lustre/file1 and destroy it:</p> <pre><b># lfs mirror split --pool lustre-nvme -d /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror split</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.11.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-delete</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>

---
title: "lfs-mirror-delete(1)"
name: "lfs-mirror-delete"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-mirror-delete/"
description: "lfs-mirror-delete – delete a specified mirror from an existing mirrored file"
---

<p>lfs-mirror-delete – delete a specified mirror from an existing mirrored file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs mirror delete</code></td> <td>{<b>--mirror-id</b> <i>MIRROR_ID</i> | <b>--component-id</b>|<b>--comp-id</b>|<b>-I</b> <i>COMP_ID</i> | <b>--pool</b> <i>POOL</i>} <i>MIRRORED_FILE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command deletes a mirror with mirror ID <i>MIRROR_ID</i> or containing a component with <i>COMP_ID</i> or containing a component on <i>POOL</i> out of a mirrored file specified by the path name <i>MIRRORED_FILE</i>.</p>
<p>If <i>MIRRORED_FILE</i> has only one mirror existing after split, it will be converted to a regular non-mirrored file.</p>
<p>If the original <i>MIRRORED_FILE</i> is not a mirrored file, then the command will return an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--mirror-id</b><i> MIRROR_ID</i></dt> 
<dd>The numerical unique identifier for a mirror. The mirror ID is unique within a mirrored file and is automatically assigned at file creation or extension time. It can be fetched by <b>lfs getstripe</b> command (see <b>lfs</b>(1)).</dd> 
<dt><b>-I</b>, <b>--comp-id</b> <i>COMP_ID</i></dt> 
<dd>The numerical unique identifier for a component contained within a mirror.</dd> 
<dt><b>--pool</b><i> POOL</i></dt> 
<dd>The pool storing a component contained within a mirror.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Delete the mirror with ID 2 of /mnt/lustre/file1:</p> <pre><b># lfs mirror delete --mirror-id 2 /mnt/lustre/file1</b>
</pre> <p>Delete the mirror containing the component with ID 65537 of /mnt/lustre/file1:</p> <pre><b># lfs mirror delete --comp-id 65537 /mnt/lustre/file1</b>
</pre> <p>Split a mirror on pool ssd out of /mnt/lustre/file1 and destroy it:</p> <pre><b># lfs mirror delete --pool ssd /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs mirror delete</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-mirror-create</b>(1), <b>lfs-mirror-extend</b>(1), <b>lfs-mirror-resync</b>(1), <b>lfs-mirror-split</b>(1), <b>lfs-mirror-verify</b>(1), <b>lfs-setstripe</b>(1)</p>

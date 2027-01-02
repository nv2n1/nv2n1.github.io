---
title: "fusefile(8)"
name: "fusefile"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fusefile/"
description: "fusefile, fusedisk – FUSE file mount for combining file fragments"
---

<p>fusefile, fusedisk – FUSE file mount for combining file fragments</p>
 <h2>SYNOPSIS</h2>
<pre><code>fusefile [fuse-opts] mountpoint [overlay] filename/from-to ...
fusefile -dump [fuse-opts] mountpoint [overlay] filename/from-to ...
fusefile -push [fuse-opts] mountpoint [overlay] filename/from-to ...
fusedisk [fuse-opts] mountpoint [overlay] filename/from-to ...</code></pre><h2>DESCRIPTION</h2>
<p><b>fusefile</b> is a FUSE <i>file mount</i> that presents a series of fragments of other files as a contiguous concatenation. Technically it bind mounts a driver on top of the filename mountpoint to provide access to the given file fragments as if in a single, contiguous file.</p>
<p><b>fusefile</b> accepts over-writing on the fused file (i.e. the mountpoint) which gets distributed accordingly to the fragments. But neither the fused file nor the fragments can change size; any writing thus merely over-writes content without truncating fragments. All fragment files are held open while <b>fusefile</b> is active.</p>
<p>By using the optional <b>-overlay:</b><i>filename</i> argument between the mount point and the fragments, an overlay file may be set up. The overlay file will then be used by <b>fusefile</b> for capturing writes to the fused file (i.e. the mountpoint). The overlay file will contain any new written fused file regions followed by meta data to distinguish between new, written content and old content that comes from the fragments.</p>
<p>By instead using the <b>-overlay:</b><i>list</i> argument where <i>list</i> is a colon-separated list of filenames, <b>fusefile</b> will use those as an ordered stack of overlays and &quot;inject&quot; them as fragments on top of each other.</p>
<p>The option <b>-dump</b> as first argument together with a fusefile setup will print the setup to standard output rather than establishing a fusefile mount. This is of most use with a prior overlay setup where then the printout includes the portions of updates that have been captured in the overlay. The printout is the series of fusefile fragment argments to give in order to intersperse the captured overlay portions according to the overlay table.</p>
<p>The option <b>-push</b> as first argument together with a fusefile setup will push the overlay into the sources (except for write-protected fragments). This is only of use with a prior overlay setup where then the updates that have been captured in the overlay get pushed into the fragments.</p>
<p><b>fusedisk</b> is a helper script to set up a <b>fusefile</b> as a block device (via <i>fuseblk</i>) by using the device mapper (<b>dmsetup</b>) to manage an empty block device mapping where content is handled at the mountpoint via <b>fusefile</b>. (Note that the same thing may be done with the device manager directly, but then all fragments need to be in sectors of N*512 bytes whereas with <b>fusedisk</b>, only the fused file as a whole is &quot;clipped&quot; at nearest N*512 bytes below actual size)</p>
 <h2>FRAGMENT ARGUMENTS</h2>
<p>The fragment arguments include the filename of a source file, and optionally start and end byte positions. All in all there five variations:</p>

<dl> 
<dt><i>filename</i> or <i>filename/</i></dt> 
<dd>include all of the file. A pathname that includes &quot;/&quot; must be ended with an extra &quot;/&quot; since that last &quot;/&quot; separates the filename from the range detail.  </dd> 
<dt><i>filename/start:end</i></dt> 
<dd>include the range from the given start to end. Either &quot;start&quot; or &quot;end&quot; or both may be omitted, to mean the beginning and end of the file respectively. If &quot;start&quot; or &quot;end&quot; are less than 0 then it means relative to the end of the file.  </dd> 
<dt><i>filename/start+length</i></dt> 
<dd>include &quot;length&quot; bytes from the given start. A negative &quot;start&quot; means relative to the end of the file. If &quot;length&quot; is negative or omitted it means that position relative to the end.  </dd> 
<dt><i>filename/start</i> include bytes from the given start. This is the</dt> 
<dd>same as &quot;/start+&quot;  </dd>
</dl>
<p>Note that a negative start position is clipped to 0 and a too large end position is clipped to the end of the file.</p>

<p>Character devices are treated as being of any given finite size, but have size 0 by default. For example, &quot;/dev/zero/:100&quot; means a fragment of 100 NUL bytes.</p>
 <h2>OPTIONS</h2>
<p>This section enumerates the most interesting options to use with <b>fuesfile</b>. See &quot;man fuse&quot; and &quot;man mount&quot; for more options.</p>

<dl> 
<dt><b>-dump</b></dt> 
<dd> <p>The <b>-dump</b> &quot;option&quot; tells <b>fusefile</b> to print out the applicable fragment sequence for the current setup, including the overlay table, if any. The printout is done instead of setting up a mount point.</p>  </dd> 
<dt><b>-o</b><i>allow_other</i><b></b></dt> 
<dd> <p>The fuse option <i>-oallow_other</i> is needed for sharing the fused file with other users who otherwise will not have access to it (including &quot;root&quot;). Note however that this must first be enabled in <i>/etc/fuse.conf</i>.</p>  </dd> 
<dt><b>-o</b><i>nonempty</i></dt> 
<dd> <p>The fuse option <i>-ononempty</i> may need to be used when reusing an existing file as mountpoint.</p>  </dd> 
<dt><b>-o</b><i>uid=...</i> and <b>-o</b><i>gid=...</i>,</dt> 
<dd> <p>These mount options, where <i>...</i> is a user or group id respectively, are useful for root when using <b>fusedisk</b> and thereby give user or group ownership for the mount to the nominated user or group.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>This section illustrates uses of <b>fusefile</b>.</p>
 <h3>Exanple 1.</h3>
<p>Insert a file &quot;y&quot; into a file &quot;x&quot; at position 1200.</p>
<p><b>$ fusefile -ononempty x x/:1200 y x/1200:</b></p><p>This also shadows the original file &quot;x&quot; and presents the fused file instead.</p> <h3>Example 2.</h3>
<p>Make fused file y be a swap of the beginning and end of file &quot;x&quot;, at position 2442.</p>
<p><b>$ fusefile y x/2442: x/:2442</b></p>
 <h3>Example 3.</h3>
<p>Replace partition 2 of an image file, <i>A</i>, with a different file, <i>X</i>. For this example the partition table looks as follows.</p>
<p><b>$ partx -oNR,START,SECTORS </b><i>A</i>
<br/> NR START SECTORS
<br/> 1 2048 2097152
<br/> 2 2099200 409600
<br/> 3 2508800 14268383</p><p><br/>
As each sector is 512 bytes the clipping points around partition 2 are 1074790400 and 1284505600 and the insertion size is 209715200 bytes. The <b>fusefile</b> comman will therefore be as follows.</p><p><b>$ fusefile -ononempty </b><i>A</i><b> </b><i>A</i><b>/:1074790400 </b><i>X</i><b>/:209715200 </b><i>A</i><b>/1284505600</b></p><p>Note that the fused file shadows the original file <i>A</i>.</p> <h3>Example 4.</h3>
<p>Protect raw disk image file with an overlay:</p>
<p><b>$ fusefile -ononempty disk.raw -overlay:today disk.raw</b></p><p>By that set up, the overlay file, &quot;today&quot;, will protect the disk image file, &quot;disk.raw&quot; from changes, and also override the pathname &quot;disk.raw&quot; to be the fused file.</p> <h3>Example 5.</h3>
<p>A fusefile mount with an <i>overlay file</i> is writable regardless of the fused fragments, but all updates are written to the overlay file instead of to the fragments.</p>

<p><b>$ fusefile -ononempty </b><i>A</i> <b>-overlay:</b><i>B</i><b> </b><i>A</i></p>
<p>The overlay file, <i>B</i> in the example, contains all changes to the shadowed original file, <i>A</i>. The overlay file contains only the newly written regions and content is otherwise obtained from the original file.</p>
<p>To that end, the overlay file also contains a &quot;marker table&quot; at the end as if appended to the fused file. That part of the file is outside of the fused file; and it's simply an element count followed by pairs of byte addresses that tell which regions of the fused file have been captured into the overlay file. (The marker table is of course maintained so that adjoining regions are collapsed)</p>
<p>Thus, an overlay file may be reused to later re-establish the same fused file with overlay as previously, to continue capturing more changes.</p>
 <h3>Example 6.</h3>
<p>As final example, we set up a fused block device <i>y</i> as a swap of the beginning and end of file &quot;x&quot;, at position 2442:</p>
<p><b>$ sudo fusedisk -ouid=1000 y x/2442: x/:2442</b></p><p>Note the use of <b>sudo</b> for becoming <i>root</i>, which is required for block device handling, and also the <b>-ouid=1000</b> option so as to make the block device <i>y</i> be owned by the user with id 1000.</p> <h2>NOTES</h2>
<p><b>fusefile</b> opens the nominated source files before any bind mounting. With the fuse option <i>-ononempty</i> it will bind over an non-empty file, which may be useful. The source files remain open, but the source fragments are not recomputed. If a source file changes the fused file will present the new content. If a source is reduced in size, access will be inconsistent.</p>
<p>If the mountpoint file doesn't exist, then <b>fusefile</b> creates it.</p>
<p>Unmounting is done with &quot;<b>fusermount -u</b> <i>mountpoint</i>&quot; as usual. A <b>fusedisk</b> mount is unmounted by <i>root</i> using <b>umount</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>fuse, fusermount, mount, dmsetup</b></p>
 <h2>AUTHOR</h2>
<p>Ralph Rönnquist &lt;ralph.ronnquist@gmail.com&gt;.</p>

---

title: "git-multi-pack-index(1)"
name: "git-multi-pack-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-multi-pack-index/"
description: "git-multi-pack-index – Write and verify multi-pack-indexes"
---

<p>git-multi-pack-index – Write and verify multi-pack-indexes</p> <h2>SYNOPSIS</h2>
<pre><code>git multi-pack-index [&lt;options&gt;] write [--preferred-pack=&lt;pack&gt;]
                         [--[no-]bitmap] [--[no-]incremental] [--[no-]stdin-packs]
                         [--refs-snapshot=&lt;path&gt;] [--[no-]write-chain-file]
                         [--base=&lt;checksum&gt;]
git multi-pack-index [&lt;options&gt;] compact [--[no-]incremental]
                         [--[no-]bitmap] [--base=&lt;checksum&gt;] [--[no-]write-chain-file]
                         &lt;from&gt; &lt;to&gt;
git multi-pack-index [&lt;options&gt;] verify
git multi-pack-index [&lt;options&gt;] expire
git multi-pack-index [&lt;options&gt;] repack [--batch-size=&lt;size&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Write or verify a multi-pack-index (MIDX) file.</p> <h2>OPTIONS</h2>
<p>The following command-line options are applicable to all sub-commands:</p>
<p>--object-dir=&lt;dir&gt;</p>
<p>Use given directory for the location of Git objects. We check <i>&lt;dir&gt;</i><b>/packs/multi-pack-index</b> for the current MIDX file, and <i>&lt;dir&gt;</i><b>/packs</b> for the pack-files to index.</p><p><i>&lt;dir&gt;</i> must be an alternate of the current repository.</p> <p>--progress, --no-progress</p>
<p>Turn progress on/off explicitly. If neither is specified, progress is shown if standard error is connected to a terminal. Supported by sub-commands <b>write</b>, <b>verify</b>, <b>expire</b>, and <b>repack</b>.</p>
<p>The following subcommands are available:</p>
<p>write</p>
<p>Write a new MIDX file. The following options are available for the <b>write</b> sub-command:</p><p>--preferred-pack=&lt;pack&gt;</p>
<p>When specified, break ties in favor of this pack when there are additional copies of its objects in other packs. Ties for objects not found in the preferred pack are always resolved in favor of the copy in the pack with the highest mtime. If unspecified, the pack with the lowest mtime is used by default. The preferred pack must have at least one object.</p>
<p>--[no-]bitmap</p>
<p>Control whether or not a multi-pack bitmap is written.</p>
<p>--stdin-packs</p>
<p>Write a multi-pack index containing only the set of line-delimited pack index basenames provided over stdin.</p>
<p>--refs-snapshot=&lt;path&gt;</p>
<p>With <b>--bitmap</b>, optionally specify a file which contains a &quot;refs snapshot&quot; taken prior to repacking.</p><p>A reference snapshot is composed of line-delimited OIDs corresponding to the reference tips, usually taken by <b>git</b> <b>repack</b> prior to generating a new pack. A line may optionally start with a <b>+</b> character to indicate that the reference which corresponds to that OID is &quot;preferred&quot; (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)'s <b>pack.preferBitmapTips</b>.)</p>
<p>The file given at <i>&lt;path&gt;</i> is expected to be readable, and can contain duplicates. (If a given OID is given more than once, it is marked as preferred if at least one instance of it begins with the special <b>+</b> marker).</p> <p>--incremental</p>
<p>Write an incremental MIDX file containing only objects and packs not present in an existing MIDX layer. Migrates non-incremental MIDXs to incremental ones when necessary.</p>
<p>--[no-]write-chain-file</p>
<p>When used with <b>--incremental</b>, write a new MIDX layer but do not update the multi-pack-index-chain file. The checksum of the new layer is printed to standard output, allowing the caller to assemble and write the chain itself. Requires <b>--incremental</b>.</p>
<p>--base=&lt;checksum&gt;</p>
<p>Specify the checksum of an existing MIDX layer to use as the base when writing a new incremental layer. The special value <b>none</b> indicates that the new layer should have no base (i.e., it becomes a root layer). Requires <b>--no-write-chain-file</b>.</p> <p>compact</p>
<p>Write a new MIDX layer containing only objects and packs present in the range <i>&lt;from&gt;</i> to <i>&lt;to&gt;</i>, where both arguments are checksums of existing layers in the MIDX chain.</p><p>--incremental</p>
<p>Write the result to a MIDX chain instead of writing a stand-alone MIDX.</p>
<p>--[no-]bitmap</p>
<p>Control whether or not a multi-pack bitmap is written.</p>
<p>--[no-]write-chain-file</p>
<p>When used with <b>--incremental</b>, write a new compacted MIDX layer but do not update the multi-pack-index-chain file. The checksum of the new layer is printed to standard output. Requires <b>--incremental</b>.</p>
<p>--base=&lt;checksum&gt;</p>
<p>Specify the checksum of an existing MIDX layer to use as the base for the compacted result, instead of using the immediate parent of <i>&lt;from&gt;</i>. The special value <b>none</b> indicates that the result should have no base.</p>
<p>Note that the compact command requires writing a version-2 midx that cannot be read by versions of Git prior to v2.54.</p> <p>verify</p>
<p>Verify the contents of the MIDX file.</p>
<p>expire</p>
<p>Delete the pack-files that are tracked by the MIDX file, but have no objects referenced by the MIDX (with the exception of <b>.keep</b> packs and cruft packs). Rewrite the MIDX file afterward to remove all references to these pack-files.</p>
<p><br/>
<b>Note</b>
<br/>
this mode is incompatible with incremental MIDX files.</p> <p>repack</p>
<p>Create a new pack-file containing objects in small pack-files referenced by the multi-pack-index. If the size given by the <b>--batch-size=</b><i>&lt;size&gt;</i> argument is zero, then create a pack containing all objects referenced by the multi-pack-index. For a non-zero batch size, Select the pack-files by examining packs from oldest-to-newest, computing the &quot;expected size&quot; by counting the number of objects in the pack referenced by the multi-pack-index, then divide by the total number of objects in the pack and multiply by the pack size. We select packs with expected size below the batch size until the set of packs have total expected size at least the batch size, or all pack-files are considered. If only one pack-file is selected, then do nothing. If a new pack-file is created, rewrite the multi-pack-index to reference the new pack-file. A later run of <i>git multi-pack-index expire</i> will delete the pack-files that were part of this batch.</p><p>If <b>repack.packKeptObjects</b> is <b>false</b>, then any pack-files with an associated <b>.keep</b> file will not be selected for the batch to repack.</p>

<p><br/>
<b>Note</b>
<br/>
this mode is incompatible with incremental MIDX files.</p> <h2>EXAMPLES</h2>
<p>•Write a MIDX file for the packfiles in the current <b>.git</b> directory.</p> <pre>$ git multi-pack-index write</pre>  
<p>•Write a MIDX file for the packfiles in the current <b>.git</b> directory with a corresponding bitmap.</p> <pre>$ git multi-pack-index write --preferred-pack=&lt;pack&gt; --bitmap</pre>  
<p>•Write a MIDX file for the packfiles in an alternate object store.</p> <pre>$ git multi-pack-index --object-dir &lt;alt&gt; write</pre>  
<p>•Verify the MIDX file for the packfiles in the current <b>.git</b> directory.</p> <pre>$ git multi-pack-index verify</pre>  <h2>SEE ALSO</h2>
<p>See <b>The Multi-Pack-Index Design Document</b>[1] and <b>gitformat-pack</b>(5) for more information on the multi-pack-index feature and its file format.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The Multi-Pack-Index Design Document</dd>
</dl>
<p>file:///usr/share/doc/git/html/technical/multi-pack-index.html</p>

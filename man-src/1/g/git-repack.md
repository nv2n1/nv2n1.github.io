---

title: "git-repack(1)"
name: "git-repack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-repack/"
description: "git-repack – Pack unpacked objects in a repository"
---

<p>git-repack – Pack unpacked objects in a repository</p> <h2>SYNOPSIS</h2>
<pre><code>git repack [-a] [-A] [-d] [-f] [-F] [-l] [-n] [-q] [-b] [-m]
        [--window=&lt;n&gt;] [--depth=&lt;n&gt;] [--threads=&lt;n&gt;] [--keep-pack=&lt;pack-name&gt;]
        [--write-midx[=&lt;mode&gt;]] [--name-hash-version=&lt;n&gt;] [--path-walk]</code></pre><h2>DESCRIPTION</h2>
<p>This command is used to combine all objects that do not currently reside in a &quot;pack&quot;, into a pack. It can also be used to re-organize existing packs into a single, more efficient pack.</p>
<p>A pack is a collection of objects, individually compressed, with delta compression applied, stored in a single file, with an associated index file.</p>
<p>Packs are used to reduce the load on mirror systems, backup engines, disk storage, etc.</p> <h2>OPTIONS</h2>
<p>-a</p>
<p>Instead of incrementally packing the unpacked objects, pack everything referenced into a single pack. Especially useful when packing a repository that is used for private development. Use with <b>-d</b>. This will clean up the objects that <b>git</b> <b>prune</b> leaves behind, but <b>git</b> <b>fsck</b> <b>--full</b> <b>--dangling</b> shows as dangling.</p><p>Note that users fetching over dumb protocols will have to fetch the whole new pack in order to get any contained object, no matter how many other objects in that pack they already have locally.</p>
<p>Promisor packfiles are repacked separately: if there are packfiles that have an associated &quot;.promisor&quot; file, these packfiles will be repacked into another separate pack, and an empty &quot;.promisor&quot; file corresponding to the new separate pack will be written.</p> <p>-A</p>
<p>Same as <b>-a</b>, unless <b>-d</b> is used. Then any unreachable objects in a previous pack become loose, unpacked objects, instead of being left in the old pack. Unreachable objects are never intentionally added to a pack, even when repacking. This option prevents unreachable objects from being immediately deleted by way of being left in the old pack and then removed. Instead, the loose unreachable objects will be pruned according to normal expiry rules with the next <i>git gc</i> invocation. See <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1).</p>
<p>-d</p>
<p>After packing, if the newly created packs make some existing packs redundant, remove the redundant packs. Also run <i>git prune-packed</i> to remove redundant loose object files.</p>
<p>--cruft</p>
<p>Same as <b>-a</b>, unless <b>-d</b> is used. Then any unreachable objects are packed into a separate cruft pack. Unreachable objects can be pruned using the normal expiry rules with the next <b>git</b> <b>gc</b> invocation (see <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1)). Incompatible with <b>-k</b>.</p>
<p>--cruft-expiration=&lt;approxidate&gt;</p>
<p>Expire unreachable objects older than <i>&lt;approxidate&gt;</i> immediately instead of waiting for the next <b>git</b> <b>gc</b> invocation. Only useful with <b>--cruft</b> <b>-d</b>.</p>
<p>--max-cruft-size=&lt;n&gt;</p>
<p>Override <b>--max-pack-size</b> for cruft packs. Inherits the value of <b>--max-pack-size</b> (if any) by default. See the documentation for <b>--max-pack-size</b> for more details.</p>
<p>--combine-cruft-below-size=&lt;n&gt;</p>
<p>When generating cruft packs without pruning, only repack existing cruft packs whose size is strictly less than <i>&lt;n&gt;</i> bytes, which can optionally be suffixed with &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;. Cruft packs whose size is greater than or equal to <i>&lt;n&gt;</i> are left as-is and not repacked. Useful when you want to avoid repacking large cruft pack(s) in repositories that have many and/or large unreachable objects.</p>
<p>--expire-to=&lt;dir&gt;</p>
<p>Write a cruft pack containing pruned objects (if any) to the directory <i>&lt;dir&gt;</i>. This option is useful for keeping a copy of any pruned objects in a separate directory as a backup. Only useful with <b>--cruft</b> <b>-d</b>.</p>
<p>-l</p>
<p>Pass the <b>--local</b> option to <i>git pack-objects</i>. See <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>-f</p>
<p>Pass the <b>--no-reuse-delta</b> option to <b>git-pack-objects</b>, see <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>-F</p>
<p>Pass the <b>--no-reuse-object</b> option to <b>git-pack-objects</b>, see <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>-q, --quiet</p>
<p>Show no progress over the standard error stream and pass the <b>-q</b> option to <i>git pack-objects</i>. See <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>-n</p>
<p>Do not update the server information with <i>git update-server-info</i>. This option skips updating local catalog files needed to publish this repository (or a direct copy of it) over HTTP or FTP. See <b>git-update-server-info</b>(1).</p>
<p>--window=&lt;n&gt;, --depth=&lt;n&gt;</p>
<p>These two options affect how the objects contained in the pack are stored using delta compression. The objects are first internally sorted by type, size and optionally names and compared against the other objects within <b>--window</b> to see if using delta compression saves space. <b>--depth</b> limits the maximum delta depth; making it too deep affects the performance on the unpacker side, because delta data needs to be applied that many times to get to the necessary object.</p><p>The default value for --window is 10 and --depth is 50. The maximum depth is 4095.</p> <p>--threads=&lt;n&gt;</p>
<p>This option is passed through to <b>git</b> <b>pack-objects</b>.</p>
<p>--window-memory=&lt;n&gt;</p>
<p>This option provides an additional limit on top of <b>--window</b>; the window size will dynamically scale down so as to not take up more than <i>&lt;n&gt;</i> bytes in memory. This is useful in repositories with a mix of large and small objects to not run out of memory with a large window, but still be able to take advantage of the large window for the smaller objects. The size can be suffixed with &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;. <b>--window-memory=0</b> makes memory usage unlimited. The default is taken from the <b>pack.windowMemory</b> configuration variable. Note that the actual memory usage will be the limit multiplied by the number of threads used by <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>--max-pack-size=&lt;n&gt;</p>
<p>Maximum size of each output pack file. The size can be suffixed with &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;. The minimum size allowed is limited to 1 MiB. If specified, multiple packfiles may be created, which also prevents the creation of a bitmap index. The default is unlimited, unless the config variable <b>pack.packSizeLimit</b> is set. Note that this option may result in a larger and slower repository; see the discussion in <b>pack.packSizeLimit</b>.</p>
<p>--filter=&lt;filter-spec&gt;</p>
<p>Remove objects matching the filter specification from the resulting packfile and put them into a separate packfile. Note that objects used in the working directory are not filtered out. So for the split to fully work, it’s best to perform it in a bare repo and to use the <b>-a</b> and <b>-d</b> options along with this option. Also <b>--no-write-bitmap-index</b> (or the <b>repack.writebitmaps</b> config option set to <b>false</b>) should be used otherwise writing bitmap index will fail, as it supposes a single packfile containing all the objects. See <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) for valid <i>&lt;filter-spec&gt;</i> forms.</p>
<p>--filter-to=&lt;dir&gt;</p>
<p>Write the pack containing filtered out objects to the directory <i>&lt;dir&gt;</i>. Only useful with <b>--filter</b>. This can be used for putting the pack on a separate object directory that is accessed through the Git alternates mechanism. <b>WARNING:</b> If the packfile containing the filtered out objects is not accessible, the repo can become corrupt as it might not be possible to access the objects in that packfile. See the <b>objects</b> and <b>objects/info/alternates</b> sections of <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5).</p>
<p>-b, --write-bitmap-index</p>
<p>Write a reachability bitmap index as part of the repack. This only makes sense when used with <b>-a</b>, <b>-A</b> or <b>-m</b>, as the bitmaps must be able to refer to all reachable objects. This option overrides the setting of <b>repack.writeBitmaps</b>. This option has no effect if multiple packfiles are created, unless writing a MIDX (in which case a multi-pack bitmap is created).</p>
<p>--pack-kept-objects</p>
<p>Include objects in <b>.keep</b> files when repacking. Note that we still do not delete <b>.keep</b> packs after <b>pack-objects</b> finishes. This means that we may duplicate objects, but this makes the option safe to use when there are concurrent pushes or fetches. This option is generally only useful if you are writing bitmaps with <b>-b</b> or <b>repack.writeBitmaps</b>, as it ensures that the bitmapped packfile has the necessary objects.</p>
<p>--keep-pack=&lt;pack-name&gt;</p>
<p>Exclude the given pack from repacking. This is the equivalent of having <b>.keep</b> file on the pack. <i>&lt;pack-name&gt;</i> is the pack file name without leading directory (e.g. <b>pack-123.pack</b>). The option can be specified multiple times to keep multiple packs.</p>
<p>--unpack-unreachable=&lt;when&gt;</p>
<p>When loosening unreachable objects, do not bother loosening any objects older than <i>&lt;when&gt;</i>. This can be used to optimize out the write of any objects that would be immediately pruned by a follow-up <b>git</b> <b>prune</b>.</p>
<p>-k, --keep-unreachable</p>
<p>When used with <b>-ad</b>, any unreachable objects from existing packs will be appended to the end of the packfile instead of being removed. In addition, any unreachable loose objects will be packed (and their loose counterparts removed).</p>
<p>-i, --delta-islands</p>
<p>Pass the <b>--delta-islands</b> option to <b>git-pack-objects</b>, see <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1).</p>
<p>-g&lt;factor&gt;, --geometric=&lt;factor&gt;</p>
<p>Arrange resulting pack structure so that each successive pack contains at least <i>&lt;factor&gt;</i> times the number of objects as the next-largest pack.</p><p><b>git</b> <b>repack</b> ensures this by determining a &quot;cut&quot; of packfiles that need to be repacked into one in order to ensure a geometric progression. It picks the smallest set of packfiles such that as many of the larger packfiles (by count of objects contained in that pack) may be left intact.</p>
<p>Unlike other repack modes, the set of objects to pack is determined uniquely by the set of packs being &quot;rolled-up&quot;; in other words, the packs determined to need to be combined in order to restore a geometric progression.</p>
<p>Loose objects are implicitly included in this &quot;roll-up&quot;, without respect to their reachability. This is subject to change in the future.</p>
<p>When writing a multi-pack bitmap, <b>git</b> <b>repack</b> selects the largest resulting pack as the preferred pack for object selection by the MIDX (see <b><a href="/docs/linux/man/1-git-multi-pack-index/">git-multi-pack-index</a></b>(1)).</p> <p>-m, --write-midx[=&lt;mode&gt;]</p>
<p>Write a multi-pack index (see <b><a href="/docs/linux/man/1-git-multi-pack-index/">git-multi-pack-index</a></b>(1)) containing the non-redundant packs. The following modes are available:</p><p><b>default</b></p>
<p>Write a single MIDX covering all packs. This is the default when <b>--write-midx</b> is given without an explicit mode.</p>
<p><b>incremental</b></p>
<p>Write an incremental MIDX chain instead of a single flat MIDX.</p><p>Without <b>--geometric</b>, a new MIDX layer is appended to the existing chain (or a new chain is started) containing whatever packs were written by the repack. Existing layers are preserved as-is.</p>
<p>When combined with <b>--geometric</b>, the incremental mode maintains a chain of MIDX layers that is compacted over time using a geometric merging strategy. Each repack creates a new tip layer containing the newly written pack(s). Adjacent layers are then merged whenever the newer layer’s object count exceeds <b>1/repack.midxSplitFactor</b> of the next deeper layer’s count. Layers that do not meet this condition are retained as-is.</p>
<p>The result is that newer (tip) layers tend to contain many small packs with relatively few objects, while older (deeper) layers contain fewer, larger packs covering more objects. Because compaction is driven by the tip of the chain, newer layers are also rewritten more frequently than older ones, which are only touched when enough objects have accumulated to justify merging into them. This keeps the total number of layers logarithmic relative to the total number of objects.</p>
<p>Only packs in the tip MIDX layer are considered as candidates for the geometric repack; packs in deeper layers are left untouched. If the tip layer contains fewer packs than <b>repack.midxNewLayerThreshold</b>, those packs are excluded from the geometry entirely, and a new layer is created for any new pack(s) without disturbing the existing chain.</p> <p>--name-hash-version=&lt;n&gt;</p>
<p>Provide this argument to the underlying <b>git</b> <b>pack-objects</b> process. See <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) for full details.</p>
<p>--path-walk</p>
<p>Pass the <b>--path-walk</b> option to the underlying <b>git</b> <b>pack-objects</b> process. See <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) for full details.</p> <h2>CONFIGURATION</h2>
<p>Various configuration variables affect packing, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) (search for &quot;pack&quot; and &quot;delta&quot;).</p>
<p>By default, the command passes <b>--delta-base-offset</b> option to <i>git pack-objects</i>; this typically results in slightly smaller packs, but the generated packs are incompatible with versions of Git older than version 1.4.4. If you need to share your repository with such ancient Git versions, either directly or via the dumb http protocol, then you need to set the configuration variable <b>repack.UseDeltaBaseOffset</b> to &quot;false&quot; and repack. Access from old Git versions over the native protocol is unaffected by this option as the conversion is performed on the fly as needed in that case.</p>
<p>Delta compression is not used on objects larger than the <b>core.bigFileThreshold</b> configuration variable and on files with the attribute <b>delta</b> set to false.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) <b><a href="/docs/linux/man/1-git-prune-packed/">git-prune-packed</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

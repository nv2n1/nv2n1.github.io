---

title: "git-pack-objects(1)"
name: "git-pack-objects"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pack-objects/"
description: "git-pack-objects – Create a packed archive of objects"
---

<p>git-pack-objects – Create a packed archive of objects</p> <h2>SYNOPSIS</h2>
<pre><code>git pack-objects [-q | --progress | --all-progress] [--all-progress-implied]
                   [--no-reuse-delta] [--delta-base-offset] [--non-empty]
                   [--local] [--incremental] [--window=&lt;n&gt;] [--depth=&lt;n&gt;]
                   [--revs [--unpacked | --all]] [--keep-pack=&lt;pack-name&gt;]
                   [--cruft] [--cruft-expiration=&lt;time&gt;]
                   [--stdout [--filter=&lt;filter-spec&gt;] | &lt;base-name&gt;]
                   [--shallow] [--keep-true-parents] [--[no-]sparse]
                   [--name-hash-version=&lt;n&gt;] [--path-walk] &lt; &lt;object-list&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Reads list of objects from the standard input, and writes either one or more packed archives with the specified base-name to disk, or a packed archive to the standard output.</p>
<p>A packed archive is an efficient way to transfer a set of objects between two repositories as well as an access efficient archival format. In a packed archive, an object is either stored as a compressed whole or as a difference from some other object. The latter is often called a delta.</p>
<p>The packed archive format (.pack) is designed to be self-contained so that it can be unpacked without any further information. Therefore, each object that a delta depends upon must be present within the pack.</p>
<p>A pack index file (.idx) is generated for fast, random access to the objects in the pack. Placing both the index file (.idx) and the packed archive (.pack) in the pack/ subdirectory of $GIT_OBJECT_DIRECTORY (or any of the directories on $GIT_ALTERNATE_OBJECT_DIRECTORIES) enables Git to read from the pack archive.</p>
<p>The <i>git unpack-objects</i> command can read the packed archive and expand the objects contained in the pack into &quot;one-file one-object&quot; format; this is typically done by the smart-pull commands when a pack is created on-the-fly for efficient network transport by their peers.</p> <h2>OPTIONS</h2>
<p>base-name</p>
<p>Write into pairs of files (.pack and .idx), using &lt;base-name&gt; to determine the name of the created file. When this option is used, the two files in a pair are written in &lt;base-name&gt;-&lt;SHA-1&gt;.{pack,idx} files. &lt;SHA-1&gt; is a hash based on the pack content and is written to the standard output of the command.</p>
<p>--stdout</p>
<p>Write the pack contents (what would have been written to .pack file) out to the standard output.</p>
<p>--revs</p>
<p>Read the revision arguments from the standard input, instead of individual object names. The revision arguments are processed the same way as <i>git rev-list</i> with the <b>--objects</b> flag uses its <b>commit</b> arguments to build the list of objects it outputs. The objects on the resulting list are packed. Besides revisions, <b>--not</b> or <b>--shallow</b> <i>&lt;SHA-1&gt;</i> lines are also accepted.</p>
<p>--unpacked</p>
<p>This implies <b>--revs</b>. When processing the list of revision arguments read from the standard input, limit the objects packed to those that are not already packed.</p>
<p>--all</p>
<p>This implies <b>--revs</b>. In addition to the list of revision arguments read from the standard input, pretend as if all refs under <b>refs/</b> are specified to be included.</p>
<p>--include-tag</p>
<p>Include unasked-for annotated tags if the object they reference was included in the resulting packfile. This can be useful to send new tags to native Git clients.</p>
<p>--stdin-packs[=&lt;mode&gt;]</p>
<p>Read the basenames of packfiles (e.g., <b>pack-1234abcd.pack</b>) from the standard input, instead of object names or revision arguments. The resulting pack contains all objects listed in the included packs (those not beginning with <b>^</b>), excluding any objects listed in the excluded packs (beginning with <b>^</b>).</p><p>When <b>mode</b> is &quot;follow&quot; packs may additionally be prefixed with !, indicating that they are excluded but not necessarily closed under reachability. In addition to objects in included packs, the resulting pack may include additional objects based on the following:</p>

<p>•If any packs are marked with !, then objects reachable from such packs or included ones via objects outside of excluded-closed packs will be included. In this case, all <b>^</b> packs are treated as closed under reachability.</p>

<p>•Otherwise (if there are no ! packs), objects within unlisted packs will be included if those objects are (1) reachable from the included packs, and (2) not found in any excluded packs.</p>
<p>This mode is useful, for example, to resurrect once-unreachable objects found in cruft packs to generate packs which are closed under reachability up to the boundary set by the excluded packs.</p>
<p>Incompatible with <b>--revs</b>, or options that imply <b>--revs</b> (such as <b>--all</b>), with the exception of <b>--unpacked</b>, which is compatible.</p> <p>--cruft</p>
<p>Packs unreachable objects into a separate &quot;cruft&quot; pack, denoted by the existence of a <b>.mtimes</b> file. Typically used by <b>git</b> <b>repack</b> <b>--cruft</b>. Callers provide a list of pack names and indicate which packs will remain in the repository, along with which packs will be deleted (indicated by the <b>-</b> prefix). The contents of the cruft pack are all objects not contained in the surviving packs which have not exceeded the grace period (see <b>--cruft-expiration</b> below), or which have exceeded the grace period, but are reachable from an other object which hasn’t.</p><p>When the input lists a pack containing all reachable objects (and lists all other packs as pending deletion), the corresponding cruft pack will contain all unreachable objects (with mtime newer than the <b>--cruft-expiration</b>) along with any unreachable objects whose mtime is older than the <b>--cruft-expiration</b>, but are reachable from an unreachable object whose mtime is newer than the <b>--cruft-expiration</b>).</p>
<p>Incompatible with <b>--unpack-unreachable</b>, <b>--keep-unreachable</b>, <b>--pack-loose-unreachable</b>, <b>--stdin-packs</b>, as well as any other options which imply <b>--revs</b>.</p> <p>--cruft-expiration=&lt;approxidate&gt;</p>
<p>If specified, objects are eliminated from the cruft pack if they have an mtime older than <i>&lt;approxidate&gt;</i>. If unspecified (and given <b>--cruft</b>), then no objects are eliminated.</p>
<p>--window=&lt;n&gt;, --depth=&lt;n&gt;</p>
<p>These two options affect how the objects contained in the pack are stored using delta compression. The objects are first internally sorted by type, size and optionally names and compared against the other objects within --window to see if using delta compression saves space. --depth limits the maximum delta depth; making it too deep affects the performance on the unpacker side, because delta data needs to be applied that many times to get to the necessary object.</p><p>The default value for --window is 10 and --depth is 50. The maximum depth is 4095.</p> <p>--window-memory=&lt;n&gt;</p>
<p>This option provides an additional limit on top of <b>--window</b>; the window size will dynamically scale down so as to not take up more than <i>&lt;n&gt;</i> bytes in memory. This is useful in repositories with a mix of large and small objects to not run out of memory with a large window, but still be able to take advantage of the large window for the smaller objects. The size can be suffixed with &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;. <b>--window-memory=0</b> makes memory usage unlimited. The default is taken from the <b>pack.windowMemory</b> configuration variable.</p>
<p>--max-pack-size=&lt;n&gt;</p>
<p>In unusual scenarios, you may not be able to create files larger than a certain size on your filesystem, and this option can be used to tell the command to split the output packfile into multiple independent packfiles, each not larger than the given size. The size can be suffixed with &quot;k&quot;, &quot;m&quot;, or &quot;g&quot;. The minimum size allowed is limited to 1 MiB. The default is unlimited, unless the config variable <b>pack.packSizeLimit</b> is set. Note that this option may result in a larger and slower repository; see the discussion in <b>pack.packSizeLimit</b>.</p>
<p>--honor-pack-keep</p>
<p>This flag causes an object already in a local pack that has a .keep file to be ignored, even if it would have otherwise been packed.</p>
<p>--keep-pack=&lt;pack-name&gt;</p>
<p>This flag causes an object already in the given pack to be ignored, even if it would have otherwise been packed. <i>&lt;pack-name&gt;</i> is the pack file name without leading directory (e.g. <b>pack-123.pack</b>). The option could be specified multiple times to keep multiple packs.</p>
<p>--incremental</p>
<p>This flag causes an object already in a pack to be ignored even if it would have otherwise been packed.</p>
<p>--local</p>
<p>This flag causes an object that is borrowed from an alternate object store to be ignored even if it would have otherwise been packed.</p>
<p>--non-empty</p>
<p>Only create a packed archive if it would contain at least one object.</p>
<p>--progress</p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless -q is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.</p>
<p>--all-progress</p>
<p>When --stdout is specified then progress report is displayed during the object count and compression phases but inhibited during the write-out phase. The reason is that in some cases the output stream is directly linked to another command which may wish to display progress status of its own as it processes incoming pack data. This flag is like --progress except that it forces progress report for the write-out phase as well even if --stdout is used.</p>
<p>--all-progress-implied</p>
<p>This is used to imply --all-progress whenever progress display is activated. Unlike --all-progress this flag doesn’t actually force any progress display by itself.</p>
<p>-q</p>
<p>This flag makes the command not to report its progress on the standard error stream.</p>
<p>--no-reuse-delta</p>
<p>When creating a packed archive in a repository that has existing packs, the command reuses existing deltas. This sometimes results in a slightly suboptimal pack. This flag tells the command not to reuse existing deltas but compute them from scratch.</p>
<p>--no-reuse-object</p>
<p>This flag tells the command not to reuse existing object data at all, including non deltified object, forcing recompression of everything. This implies --no-reuse-delta. Useful only in the obscure case where wholesale enforcement of a different compression level on the packed data is desired.</p>
<p>--compression=&lt;n&gt;</p>
<p>Specifies compression level for newly-compressed data in the generated pack. If not specified, pack compression level is determined first by pack.compression, then by core.compression, and defaults to -1, the zlib default, if neither is set. Add --no-reuse-object if you want to force a uniform compression level on all data no matter the source.</p>
<p>--sparse, --no-sparse</p>
<p>Toggle the &quot;sparse&quot; algorithm to determine which objects to include in the pack, when combined with the &quot;--revs&quot; option. This algorithm only walks trees that appear in paths that introduce new objects. This can have significant performance benefits when computing a pack to send a small change. However, it is possible that extra objects are added to the pack-file if the included commits contain certain types of direct renames. If this option is not included, it defaults to the value of <b>pack.useSparse</b>, which is true unless otherwise specified.</p>
<p>--thin</p>
<p>Create a &quot;thin&quot; pack by omitting the common objects between a sender and a receiver in order to reduce network transfer. This option only makes sense in conjunction with --stdout.</p><p>Note: A thin pack violates the packed archive format by omitting required objects and is thus unusable by Git without making it self-contained. Use <b>git</b> <b>index-pack</b> <b>--fix-thin</b> (see <b><a href="/docs/linux/man/1-git-index-pack/">git-index-pack</a></b>(1)) to restore the self-contained property.</p> <p>--shallow</p>
<p>Optimize a pack that will be provided to a client with a shallow repository. This option, combined with --thin, can result in a smaller pack at the cost of speed.</p>
<p>--delta-base-offset</p>
<p>A packed archive can express the base object of a delta as either a 20-byte object name or as an offset in the stream, but ancient versions of Git don’t understand the latter. By default, <i>git pack-objects</i> only uses the former format for better compatibility. This option allows the command to use the latter format for compactness. Depending on the average delta chain length, this option typically shrinks the resulting packfile by 3-5 per-cent.</p><p>Note: Porcelain commands such as <b>git</b> <b>gc</b> (see <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1)), <b>git</b> <b>repack</b> (see <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1)) pass this option by default in modern Git when they put objects in your repository into pack files. So does <b>git</b> <b>bundle</b> (see <b><a href="/docs/linux/man/1-git-bundle/">git-bundle</a></b>(1)) when it creates a bundle.</p> <p>--threads=&lt;n&gt;</p>
<p>Specifies the number of threads to spawn when searching for best delta matches. This requires that pack-objects be compiled with pthreads otherwise this option is ignored with a warning. This is meant to reduce packing time on multiprocessor machines. The required amount of memory for the delta search window is however multiplied by the number of threads. Specifying 0 will cause Git to auto-detect the number of CPU’s and set the number of threads accordingly.</p>
<p>--index-version=&lt;version&gt;[,&lt;offset&gt;]</p>
<p>This is intended to be used by the test suite only. It allows to force the version for the generated pack index, and to force 64-bit index entries on objects located above the given offset.</p>
<p>--keep-true-parents</p>
<p>With this option, parents that are hidden by grafts are packed nevertheless.</p>
<p>--filter=&lt;filter-spec&gt;</p>
<p>Omits certain objects (usually blobs) from the resulting packfile. See <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) for valid <i>&lt;filter-spec&gt;</i> forms.</p>
<p>--no-filter</p>
<p>Turns off any previous <b>--filter=</b> argument.</p>
<p>--missing=&lt;missing-action&gt;</p>
<p>A debug option to help with future &quot;partial clone&quot; development. This option specifies how missing objects are handled.</p><p>The form <i>--missing=error</i> requests that pack-objects stop with an error if a missing object is encountered. If the repository is a partial clone, an attempt to fetch missing objects will be made before declaring them missing. This is the default action.</p>
<p>The form <i>--missing=allow-any</i> will allow object traversal to continue if a missing object is encountered. No fetch of a missing object will occur. Missing objects will silently be omitted from the results.</p>
<p>The form <i>--missing=allow-promisor</i> is like <i>allow-any</i>, but will only allow object traversal to continue for EXPECTED promisor missing objects. No fetch of a missing object will occur. An unexpected missing object will raise an error.</p> <p>--exclude-promisor-objects</p>
<p>Omit objects that are known to be in the promisor remote. (This option has the purpose of operating only on locally created objects, so that when we repack, we still maintain a distinction between locally created objects [without .promisor] and objects from the promisor remote [with .promisor].) This is used with partial clone.</p>
<p>--keep-unreachable</p>
<p>Objects unreachable from the refs in packs named with --unpacked= option are added to the resulting pack, in addition to the reachable objects that are not in packs marked with *.keep files. This implies <b>--revs</b>.</p>
<p>--pack-loose-unreachable</p>
<p>Pack unreachable loose objects (and their loose counterparts removed). This implies <b>--revs</b>.</p>
<p>--unpack-unreachable</p>
<p>Keep unreachable objects in loose form. This implies <b>--revs</b>.</p>
<p>--delta-islands</p>
<p>Restrict delta matches based on &quot;islands&quot;. See DELTA ISLANDS below.</p>
<p>--name-hash-version=&lt;n&gt;</p>
<p>While performing delta compression, Git groups objects that may be similar based on heuristics using the path to that object. While grouping objects by an exact path match is good for paths with many versions, there are benefits for finding delta pairs across different full paths. Git collects objects by type and then by a &quot;name hash&quot; of the path and then by size, hoping to group objects that will compress well together.</p><p>The default name hash version is <b>1</b>, which prioritizes hash locality by considering the final bytes of the path as providing the maximum magnitude to the hash function. This version excels at distinguishing short paths and finding renames across directories. However, the hash function depends primarily on the final 16 bytes of the path. If there are many paths in the repo that have the same final 16 bytes and differ only by parent directory, then this name-hash may lead to too many collisions and cause poor results. At the moment, this version is required when writing reachability bitmap files with <b>--write-bitmap-index</b>.</p>
<p>The name hash version <b>2</b> has similar locality features as version <b>1</b>, except it considers each path component separately and overlays the hashes with a shift. This still prioritizes the final bytes of the path, but also &quot;salts&quot; the lower bits of the hash using the parent directory names. This method allows for some of the locality benefits of version <b>1</b> while breaking most of the collisions from a similarly-named file appearing in many different directories. At the moment, this version is not allowed when writing reachability bitmap files with <b>--write-bitmap-index</b> and it will be automatically changed to version <b>1</b>.</p> <p>--path-walk</p>
<p>Perform compression by first organizing objects by path, then a second pass that compresses across paths as normal. This has the potential to improve delta compression especially in the presence of filenames that cause collisions in Git’s default name-hash algorithm.</p><p>Incompatible with <b>--delta-islands</b>. The <b>--use-bitmap-index</b> option is ignored in the presence of <b>--path-walk</b>. The <b>--path-walk</b> option supports the <b>--filter=</b><i>&lt;spec&gt;</i> forms <b>blob:none</b>, <b>blob:limit=</b><i>&lt;n&gt;</i>, <b>tree:0</b>, <b>object:type=</b><i>&lt;type&gt;</i>, and <b>sparse:</b><i>&lt;oid&gt;</i>. These supported filter types can be combined with the <b>combine:</b><i>&lt;spec&gt;</i><b>+</b><i>&lt;spec&gt;</i> form.</p> <h2>DELTA ISLANDS</h2>
<p>When possible, <b>pack-objects</b> tries to reuse existing on-disk deltas to avoid having to search for new ones on the fly. This is an important optimization for serving fetches, because it means the server can avoid inflating most objects at all and just send the bytes directly from disk. This optimization can’t work when an object is stored as a delta against a base which the receiver does not have (and which we are not already sending). In that case the server &quot;breaks&quot; the delta and has to find a new one, which has a high CPU cost. Therefore it’s important for performance that the set of objects in on-disk delta relationships match what a client would fetch.</p>
<p>In a normal repository, this tends to work automatically. The objects are mostly reachable from the branches and tags, and that’s what clients fetch. Any deltas we find on the server are likely to be between objects the client has or will have.</p>
<p>But in some repository setups, you may have several related but separate groups of ref tips, with clients tending to fetch those groups independently. For example, imagine that you are hosting several &quot;forks&quot; of a repository in a single shared object store, and letting clients view them as separate repositories through <b>GIT_NAMESPACE</b> or separate repos using the alternates mechanism. A naive repack may find that the optimal delta for an object is against a base that is only found in another fork. But when a client fetches, they will not have the base object, and we’ll have to find a new delta on the fly.</p>
<p>A similar situation may exist if you have many refs outside of <b>refs/heads/</b> and <b>refs/tags/</b> that point to related objects (e.g., <b>refs/pull</b> or <b>refs/changes</b> used by some hosting providers). By default, clients fetch only heads and tags, and deltas against objects found only in those other groups cannot be sent as-is.</p>
<p>Delta islands solve this problem by allowing you to group your refs into distinct &quot;islands&quot;. Pack-objects computes which objects are reachable from which islands, and refuses to make a delta from an object <b>A</b> against a base which is not present in all of <b>A</b>'s islands. This results in slightly larger packs (because we miss some delta opportunities), but guarantees that a fetch of one island will not have to recompute deltas on the fly due to crossing island boundaries.</p>
<p>When repacking with delta islands the delta window tends to get clogged with candidates that are forbidden by the config. Repacking with a big --window helps (and doesn’t take as long as it otherwise might because we can reject some object pairs based on islands before doing any computation on the content).</p>
<p>Islands are configured via the <b>pack.island</b> option, which can be specified multiple times. Each value is a left-anchored regular expressions matching refnames. For example:</p>
 <pre>[pack]
island = refs/heads/
island = refs/tags/</pre> 
<p>puts heads and tags into an island (whose name is the empty string; see below for more on naming). Any refs which do not match those regular expressions (e.g., <b>refs/pull/123</b>) is not in any island. Any object which is reachable only from <b>refs/pull/</b> (but not heads or tags) is therefore not a candidate to be used as a base for <b>refs/heads/</b>.</p>
<p>Refs are grouped into islands based on their &quot;names&quot;, and two regexes that produce the same name are considered to be in the same island. The names are computed from the regexes by concatenating any capture groups from the regex, with a <i>-</i> dash in between. (And if there are no capture groups, then the name is the empty string, as in the above example.) This allows you to create arbitrary numbers of islands. Only up to 14 such capture groups are supported though.</p>
<p>For example, imagine you store the refs for each fork in <b>refs/virtual/ID</b>, where <b>ID</b> is a numeric identifier. You might then configure:</p>
 <pre>[pack]
island = refs/virtual/([0-9]+)/heads/
island = refs/virtual/([0-9]+)/tags/
island = refs/virtual/([0-9]+)/(pull)/</pre> 
<p>That puts the heads and tags for each fork in their own island (named &quot;1234&quot; or similar), and the pull refs for each go into their own &quot;1234-pull&quot;.</p>
<p>Note that we pick a single island for each regex to go into, using &quot;last one wins&quot; ordering (which allows repo-specific config to take precedence over user-wide config, and so forth).</p> <h2>CONFIGURATION</h2>
<p>Various configuration variables affect packing, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) (search for &quot;pack&quot; and &quot;delta&quot;).</p>
<p>Notably, delta compression is not used on objects larger than the <b>core.bigFileThreshold</b> configuration variable and on files with the attribute <b>delta</b> set to false.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1) <b><a href="/docs/linux/man/1-git-repack/">git-repack</a></b>(1) <b><a href="/docs/linux/man/1-git-prune-packed/">git-prune-packed</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

---

title: "git-index-pack(1)"
name: "git-index-pack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-index-pack/"
description: "git-index-pack – Build pack index file for an existing packed archive"
---

<p>git-index-pack – Build pack index file for an existing packed archive</p> <h2>SYNOPSIS</h2>
<pre><code>git index-pack [-v] [-o &lt;index-file&gt;] [--[no-]rev-index] &lt;pack-file&gt;
git index-pack --stdin [--fix-thin] [--keep] [-v] [-o &lt;index-file&gt;]
                  [--[no-]rev-index] [&lt;pack-file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Reads a packed archive (.pack) from the specified file, builds a pack index file (.idx) for it, and optionally writes a reverse-index (.rev) for the specified pack. The packed archive, together with the pack index, can then be placed in the objects/pack/ directory of a Git repository.</p> <h2>OPTIONS</h2>
<p>-v</p>
<p>Be verbose about what is going on, including progress status.</p>
<p>-o &lt;index-file&gt;</p>
<p>Write the generated pack index into the specified file. Without this option the name of pack index file is constructed from the name of packed archive file by replacing .pack with .idx (and the program fails if the name of packed archive does not end with .pack).</p>
<p>--rev-index, --no-rev-index</p>
<p>When this flag is provided, generate a reverse index (a <b>.rev</b> file) corresponding to the given pack. If <b>--verify</b> is given, ensure that the existing reverse index is correct. Takes precedence over <b>pack.writeReverseIndex</b>.</p>
<p>--stdin</p>
<p>When this flag is provided, the pack is read from stdin instead and a copy is then written to &lt;pack-file&gt;. If &lt;pack-file&gt; is not specified, the pack is written to objects/pack/ directory of the current Git repository with a default name determined from the pack content. If &lt;pack-file&gt; is not specified consider using --keep to prevent a race condition between this process and <i>git repack</i>.</p>
<p>--fix-thin</p>
<p>Fix a &quot;thin&quot; pack produced by <b>git</b> <b>pack-objects</b> <b>--thin</b> (see <b><a href="/docs/linux/man/1-git-pack-objects/">git-pack-objects</a></b>(1) for details) by adding the excluded objects the deltified objects are based on to the pack. This option only makes sense in conjunction with --stdin.</p>
<p>--keep</p>
<p>Before moving the index into its final destination create an empty .keep file for the associated pack file. This option is usually necessary with --stdin to prevent a simultaneous <i>git repack</i> process from deleting the newly constructed pack and index before refs can be updated to use objects contained in the pack.</p>
<p>--keep=&lt;msg&gt;</p>
<p>Like --keep, create a .keep file before moving the index into its final destination. However, instead of creating an empty file place <i>&lt;msg&gt;</i> followed by an LF into the .keep file. The <i>&lt;msg&gt;</i> message can later be searched for within all .keep files to locate any which have outlived their usefulness.</p>
<p>--index-version=&lt;version&gt;[,&lt;offset&gt;]</p>
<p>This is intended to be used by the test suite only. It allows to force the version for the generated pack index, and to force 64-bit index entries on objects located above the given offset.</p>
<p>--strict[=&lt;msg-id&gt;=&lt;severity&gt;...]</p>
<p>Die, if the pack contains broken objects or links. An optional comma-separated list of <i>&lt;msg-id&gt;</i><b>=</b><i>&lt;severity&gt;</i> can be passed to change the severity of some possible issues, e.g., <b>--strict=</b>&quot;missingEmail=ignore,badTagName=error&quot;. See the entry for the <b>fsck.</b><i>&lt;msg-id&gt;</i> configuration options in <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1) for more information on the possible values of <i>&lt;msg-id&gt;</i> and <i>&lt;severity&gt;</i>.</p>
<p>--progress-title</p>
<p>For internal use only.</p><p>Set the title of the progress bar. The title is &quot;Receiving objects&quot; by default and &quot;Indexing objects&quot; when <b>--stdin</b> is specified.</p> <p>--check-self-contained-and-connected</p>
<p>Die if the pack contains broken links. For internal use only.</p>
<p>--fsck-objects[=&lt;msg-id&gt;=&lt;severity&gt;...]</p>
<p>Die if the pack contains broken objects, but unlike <b>--strict</b>, don’t choke on broken links. If the pack contains a tree pointing to a .gitmodules blob that does not exist, prints the hash of that blob (for the caller to check) after the hash that goes into the name of the pack/idx file (see &quot;Notes&quot;).</p><p>An optional comma-separated list of <i>&lt;msg-id&gt;</i><b>=</b><i>&lt;severity&gt;</i> can be passed to change the severity of some possible issues, e.g., <b>--fsck-objects=</b>&quot;missingEmail=ignore,badTagName=ignore&quot;. See the entry for the <b>fsck.</b><i>&lt;msg-id&gt;</i> configuration options in <b><a href="/docs/linux/man/1-git-fsck/">git-fsck</a></b>(1) for more information on the possible values of <i>&lt;msg-id&gt;</i> and <i>&lt;severity&gt;</i>.</p> <p>--threads=&lt;n&gt;</p>
<p>Specifies the number of threads to spawn when resolving deltas. This requires that index-pack be compiled with pthreads otherwise this option is ignored with a warning. This is meant to reduce packing time on multiprocessor machines. The required amount of memory for the delta search window is however multiplied by the number of threads. Specifying 0 will cause Git to auto-detect the number of CPU’s and use maximum 3 threads.</p>
<p>--max-input-size=&lt;size&gt;</p>
<p>Die, if the pack is larger than &lt;size&gt;.</p>
<p>--object-format=&lt;hash-algorithm&gt;</p>
<p>Specify the given object format (hash algorithm) for the pack. The valid values are <i>sha1</i> and (if enabled) <i>sha256</i>. The default is the algorithm for the current repository (set by <b>extensions.objectFormat</b>), or <i>sha1</i> if no value is set or outside a repository.</p><p>This option cannot be used with --stdin.</p>
<p>Note: At present, there is no interoperability between SHA-256 repositories and SHA-1 repositories.</p> <p>Historically, we warned that SHA-256 repositories may later need backward incompatible changes when we introduce such interoperability features. Today, we only expect compatible changes. Furthermore, if such changes prove to be necessary, it can be expected that SHA-256 repositories created with today’s Git will be usable by future versions of Git without data loss.</p>
<p>--promisor[=&lt;message&gt;]</p>
<p>Before committing the pack-index, create a .promisor file for this pack. Particularly helpful when writing a promisor pack with --fix-thin since the name of the pack is not final until the pack has been fully written. If a <i>&lt;message&gt;</i> is provided, then that content will be written to the .promisor file for future reference. See <b>partial clone</b>[1] for more information.</p><p>Also, if there are objects in the given pack that references non-promisor objects (in the repo), repacks those non-promisor objects into a promisor pack. This avoids a situation in which a repo has non-promisor objects that are accessible through promisor objects.</p>
<p>Requires &lt;pack-file&gt; to not be specified.</p> <h2>NOTES</h2>
<p>Once the index has been created, the hash that goes into the name of the pack/idx file is printed to stdout. If --stdin was also used then this is prefixed by either &quot;pack\t&quot;, or &quot;keep\t&quot; if a new .keep file was successfully created. This is useful to remove a .keep file used as a lock to prevent the race with <i>git repack</i> mentioned above.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>partial clone</dd>
</dl>
<p>file:///usr/share/doc/git/html/technical/partial-clone.html</p>

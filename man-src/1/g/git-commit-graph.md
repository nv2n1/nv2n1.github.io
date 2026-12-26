---

title: "git-commit-graph(1)"
name: "git-commit-graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-commit-graph/"
description: "git-commit-graph – Write and verify Git commit-graph files"
---

<p>git-commit-graph – Write and verify Git commit-graph files</p> <h2>SYNOPSIS</h2>
<pre><code>git commit-graph verify [--object-dir &lt;dir&gt;] [--shallow] [--[no-]progress]
git commit-graph write [--object-dir &lt;dir&gt;] [--append]
                        [--split[=&lt;strategy&gt;]] [--reachable | --stdin-packs | --stdin-commits]
                        [--changed-paths] [--[no-]max-new-filters &lt;n&gt;] [--[no-]progress]
                        &lt;split-options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Manage the serialized commit-graph file.</p> <h2>OPTIONS</h2>
<p>--object-dir</p>
<p>Use given directory for the location of packfiles and commit-graph file. This parameter exists to specify the location of an alternate that only has the objects directory, not a full <b>.git</b> directory. The commit-graph file is expected to be in the <i>&lt;dir&gt;</i><b>/info</b> directory and the packfiles are expected to be in <i>&lt;dir&gt;</i><b>/pack</b>. If the directory could not be made into an absolute path, or does not match any known object directory, <b>git</b> <b>commit-graph</b> ... will exit with non-zero status.</p>
<p>--progress, --no-progress</p>
<p>Turn progress on/off explicitly. If neither is specified, progress is shown if standard error is connected to a terminal.</p> <h2>COMMANDS</h2>
<p><i>write</i></p>
<p>Write a commit-graph file based on the commits found in packfiles. If the config option <b>core.commitGraph</b> is disabled, then this command will output a warning, then return success without writing a commit-graph file.</p><p>With the <b>--stdin-packs</b> option, generate the new commit graph by walking objects only in the specified pack-indexes. (Cannot be combined with <b>--stdin-commits</b> or <b>--reachable</b>.)</p>
<p>With the <b>--stdin-commits</b> option, generate the new commit graph by walking commits starting at the commits specified in stdin as a list of OIDs in hex, one OID per line. OIDs that resolve to non-commits (either directly, or by peeling tags) are silently ignored. OIDs that are malformed, or do not exist generate an error. (Cannot be combined with <b>--stdin-packs</b> or <b>--reachable</b>.)</p>
<p>With the <b>--reachable</b> option, generate the new commit graph by walking commits starting at all refs. (Cannot be combined with <b>--stdin-commits</b> or <b>--stdin-packs</b>.)</p>
<p>With the <b>--append</b> option, include all commits that are present in the existing commit-graph file.</p>
<p>With the <b>--changed-paths</b> option, compute and write information about the paths changed between a commit and its first parent. This operation can take a while on large repositories. It provides significant performance gains for getting history of a directory or a file with <b>git</b> <b>log</b> <b>--</b> <i>&lt;path&gt;</i>. If this option is given, future commit-graph writes will automatically assume that this option was intended. Use <b>--no-changed-paths</b> to stop storing this data. <b>--changed-paths</b> is implied by config <b>commitGraph.changedPaths=true</b>.</p>
<p>With the <b>--max-new-filters=</b><i>&lt;n&gt;</i> option, generate at most <b>n</b> new Bloom filters (if <b>--changed-paths</b> is specified). If <b>n</b> is <b>-1</b>, no limit is enforced. Only commits present in the new layer count against this limit. To retroactively compute Bloom filters over earlier layers, it is advised to use <b>--split=replace</b>. Overrides the <b>commitGraph.maxNewFilters</b> configuration.</p>
<p>With the <b>--split</b>[<b>=</b><i>&lt;strategy&gt;</i>] option, write the commit-graph as a chain of multiple commit-graph files stored in <i>&lt;dir&gt;</i><b>/info/commit-graphs</b>. Commit-graph layers are merged based on the strategy and other splitting options. The new commits not already in the commit-graph are added in a new &quot;tip&quot; file. This file is merged with the existing file if the following merge conditions are met:</p>

<p>•If <b>--split=no-merge</b> is specified, a merge is never performed, and the remaining options are ignored. <b>--split=replace</b> overwrites the existing chain with a new one. A bare <b>--split</b> defers to the remaining options. (Note that merging a chain of commit graphs replaces the existing chain with a length-1 chain where the first and only incremental holds the entire graph).</p>

<p>•If <b>--size-multiple=</b><i>&lt;X&gt;</i> is not specified, let <b>X</b> equal 2. If the new tip file would have <b>N</b> commits and the previous tip has <b>M</b> commits and <b>X</b> times <b>N</b> is greater than <b>M</b>, instead merge the two files into a single file.</p>

<p>•If <b>--max-commits=</b><i>&lt;M&gt;</i> is specified with <b>M</b> a positive integer, and the new tip file would have more than <b>M</b> commits, then instead merge the new tip with the previous tip.</p><p>Finally, if <b>--expire-time=</b><i>&lt;datetime&gt;</i> is not specified, let <b>datetime</b> be the current time. After writing the split commit-graph, delete all unused commit-graph whose modified times are older than <b>datetime</b>.</p> <p><i>verify</i></p>
<p>Read the commit-graph file and verify its contents against the object database. Used to check for corrupted data.</p><p>With the <b>--shallow</b> option, only check the tip commit-graph file in a chain of split commit-graphs.</p> <h2>EXAMPLES</h2>
<p>•Write a commit-graph file for the packed commits in your local <b>.git</b> directory.</p> <pre>$ git commit-graph write</pre>  
<p>•Write a commit-graph file, extending the current commit-graph file using commits in <i>&lt;pack-index&gt;</i>.</p> <pre>$ echo &lt;pack-index&gt; | git commit-graph write --stdin-packs</pre>  
<p>•Write a commit-graph file containing all reachable commits.</p> <pre>$ git show-ref -s | git commit-graph write --stdin-commits</pre>  
<p>•Write a commit-graph file containing all commits in the current commit-graph file along with those reachable from <b>HEAD</b>.</p> <pre>$ git rev-parse HEAD | git commit-graph write --stdin-commits --append</pre>  <h2>CAVEATS</h2>
<p>The existence of replace objects or commit grafts turns off reading or writing to the commit-graph. See <b><a href="/docs/linux/man/1-git-replace/">git-replace</a></b>(1).</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>commitGraph.generationVersion</p>
<p>Specifies the type of generation number version to use when writing or reading the commit-graph file. If version 1 is specified, then the corrected commit dates will not be written or read. Defaults to 2.</p>
<p>commitGraph.maxNewFilters</p>
<p>Specifies the default value for the <b>--max-new-filters</b> option of <b>git</b> <b>commit-graph</b> <b>write</b> (c.f., <b><a href="/docs/linux/man/1-git-commit-graph/">git-commit-graph</a></b>(1)).</p>
<p>commitGraph.changedPaths</p>
<p>If true, then <b>git</b> <b>commit-graph</b> <b>write</b> will compute and write changed-path Bloom filters by default, equivalent to passing <b>--changed-paths</b>. If false or unset, changed-paths Bloom filters will be written during <b>git</b> <b>commit-graph</b> <b>write</b> only if the filters already exist in the current commit-graph file. This matches the default behavior of <b>git</b> <b>commit-graph</b> <b>write</b> without any <b>--</b>[<b>no-</b>]<b>changed-paths</b> option. To rewrite a commit-graph file without any filters, use the <b>--no-changed-paths</b> option. Command-line option <b>--</b>[<b>no-</b>]<b>changed-paths</b> always takes precedence over this configuration. Defaults to unset.</p>
<p>commitGraph.readChangedPaths</p>
<p>Deprecated. Equivalent to commitGraph.changedPathsVersion=-1 if true, and commitGraph.changedPathsVersion=0 if false. (If commitGraph.changedPathVersion is also set, commitGraph.changedPathsVersion takes precedence.)</p>
<p>commitGraph.changedPathsVersion</p>
<p>Specifies the version of the changed-path Bloom filters that Git will read and write. May be -1, 0, 1, or 2. Note that values greater than 1 may be incompatible with older versions of Git which do not yet understand those versions. Use caution when operating in a mixed-version environment.</p><p>Defaults to -1.</p>
<p>If -1, Git will use the version of the changed-path Bloom filters in the repository, defaulting to 1 if there are none.</p>
<p>If 0, Git will not read any Bloom filters, and will write version 1 Bloom filters when instructed to write.</p>
<p>If 1, Git will only read version 1 Bloom filters, and will write version 1 Bloom filters.</p>
<p>If 2, Git will only read version 2 Bloom filters, and will write version 2 Bloom filters.</p>
<p>See <b><a href="/docs/linux/man/1-git-commit-graph/">git-commit-graph</a></b>(1) for more information.</p> <h2>FILE FORMAT</h2>
<p>see <b>gitformat-commit-graph</b>(5).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

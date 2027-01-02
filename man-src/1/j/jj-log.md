---
title: "jj-log(1)"
name: "jj-log"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-log/"
description: "jj-log – Show revision history"
---

<p>jj-log – Show revision history</p> <h2>SYNOPSIS</h2>
<pre><code>jj log [-r|--revision] [-R|--repository] [--ignore-working-copy] [-n|--limit] [--no-integrate-operation] [--reversed] [-G|--no-graph] [--ignore-immutable] [--at-operation] [-T|--template] [--debug] [-p|--patch] [--color] [--count] [--quiet] [-s|--summary] [--no-pager] [--stat] [--config] [--types] [--config-file] [--name-only] [--git] [--color-words] [--tool] [--context] [--ignore-all-space] [--ignore-space-change] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Show revision history</p>
<p>Renders a graphical view of the project's history, ordered with children before parents. By default, the output only includes mutable revisions, along with some additional revisions for context. Use `jj log -r ::` to see all revisions. See [`jj help -k revsets`] for information about the syntax.</p>
<p>[`jj help -k revsets`]: https://docs.jj-vcs.dev/latest/revsets/</p>
<p>Spans of revisions that are not included in the graph per `--revisions` are rendered as a synthetic node labeled &quot;(elided revisions)&quot;.</p>
<p>The working-copy commit is indicated by a `@` symbol in the graph. [Immutable revisions] have a `◆` symbol. Other commits have a `○` symbol. All of these symbols can be [customized].</p>
<p>[Immutable revisions]: https://docs.jj-vcs.dev/latest/config/#set-of-immutable-commits</p>
<p>[customized]: https://docs.jj-vcs.dev/latest/config/#node-style</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Which revisions to show <p>If no paths nor revisions are specified, this defaults to the `revsets.log` setting.</p> </dd> 
<dt><b>-n</b>, <b>--limit</b> <i>&lt;LIMIT&gt;</i></dt> 
<dd>Limit number of revisions to show <p>Applied after revisions are filtered and reordered topologically, but before being reversed.</p> </dd> 
<dt><b>--reversed</b></dt> 
<dd>Show revisions in the opposite order (older revisions first)</dd> 
<dt><b>-G</b>, <b>--no-graph</b></dt> 
<dd>Don't show the graph, show a flat list of revisions</dd> 
<dt><b>-T</b>, <b>--template</b> <i>&lt;TEMPLATE&gt;</i></dt> 
<dd>Render each revision using the given template <p>Run `jj log -T` to list the built-in templates.</p> <p>You can also specify arbitrary template expressions using the [built-in keywords]. See [`jj help -k templates`] for more information.</p> <p>If not specified, this defaults to the `templates.log` setting.</p> <p>[built-in keywords]: https://docs.jj-vcs.dev/latest/templates/#commit-keywords</p> <p>[`jj help -k templates`]: https://docs.jj-vcs.dev/latest/templates/</p> </dd> 
<dt><b>-p</b>, <b>--patch</b></dt> 
<dd>Show patch</dd> 
<dt><b>--count</b></dt> 
<dd>Print the number of commits instead of showing them</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Show revisions modifying the given paths</dd>
</dl> <h2>DIFF FORMATTING OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--summary</b></dt> 
<dd>For each path, show only whether it was modified, added, or deleted</dd> 
<dt><b>--stat</b></dt> 
<dd>Show a histogram of the changes</dd> 
<dt><b>--types</b></dt> 
<dd>For each path, show only its type before and after <p>The diff is shown as two letters. The first letter indicates the type before and the second letter indicates the type after. '-' indicates that the path was not present, 'F' represents a regular file, `L' represents a symlink, 'C' represents a conflict, and 'G' represents a Git submodule.</p> </dd> 
<dt><b>--name-only</b></dt> 
<dd>For each path, show only its path <p>Typically useful for shell commands like: `jj diff -r @- --name-only | xargs perl -pi -e's/OLD/NEW/g`</p> </dd> 
<dt><b>--git</b></dt> 
<dd>Show a Git-format diff</dd> 
<dt><b>--color-words</b></dt> 
<dd>Show a word-level diff with changes indicated only by color</dd> 
<dt><b>--tool</b> <i>&lt;TOOL&gt;</i></dt> 
<dd>Generate diff by external command <p>A builtin format can also be specified as `:&lt;name&gt;`. For example, `--tool=:git` is equivalent to `--git`.</p> </dd> 
<dt><b>--context</b> <i>&lt;CONTEXT&gt;</i></dt> 
<dd>Number of lines of context to show</dd> 
<dt><b>--ignore-all-space</b></dt> 
<dd>Ignore whitespace when comparing lines</dd> 
<dt><b>--ignore-space-change</b></dt> 
<dd>Ignore changes in amount of whitespace when comparing lines</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repository</b> <i>&lt;REPOSITORY&gt;</i></dt> 
<dd>Path to repository to operate on <p>By default, Jujutsu searches for the closest .jj/ directory in an ancestor of the current working directory.</p> </dd> 
<dt><b>--ignore-working-copy</b></dt> 
<dd>Don't snapshot the working copy, and don't update it <p>By default, Jujutsu snapshots the working copy at the beginning of every command. The working copy is also updated at the end of the command, if the command modified the working-copy commit (`@`). If you want to avoid snapshotting the working copy and instead see a possibly stale working-copy commit, you can use `--ignore-working-copy`. This may be useful e.g. in a command prompt, especially if you have another process that commits the working copy.</p> <p>Loading the repository at a specific operation with `--at-operation` implies `--ignore-working-copy`.</p> </dd> 
<dt><b>--no-integrate-operation</b></dt> 
<dd>Run the command as usual but don't integrate any operations <p>When this option is given, the operations will still be created as usual but they will not be integrated to the operation log. The working copy will also not be updated.</p> <p>The command will print the resulting operation ID. You can pass that to e.g. `jj --at-op` to inspect the resulting repo state, or you can pass it to `jj op restore` to restore the repo to that state. You can also pass the ID to `jj op integrate` to integrate the operation.</p> <p>Note that this does *not* prevent side effects outside the repo. For example, `jj git push --no-integrate-operation` will still perform the push.</p> </dd> 
<dt><b>--ignore-immutable</b></dt> 
<dd>Allow rewriting immutable commits <p>By default, Jujutsu prevents rewriting commits in the configured set of immutable commits. This option disables that check and lets you rewrite any commit but the root commit.</p> <p>This option only affects the check. It does not affect the `immutable_heads()` revset or the `immutable` template keyword.</p> </dd> 
<dt><b>--at-operation</b> <i>&lt;AT_OPERATION&gt;</i></dt> 
<dd>Operation to load the repo at <p>Operation to load the repo at. By default, Jujutsu loads the repo at the most recent operation, or at the merge of the divergent operations if any.</p> <p>You can use `--at-op=&lt;operation ID&gt;` to see what the repo looked like at an earlier operation. For example `jj --at-op=&lt;operation ID&gt; st` will show you what `jj st` would have shown you when the given operation had just finished. `--at-op=@` is pretty much the same as the default except that divergent operations will never be merged.</p> <p>Use `jj op log` to find the operation ID you want. Any unambiguous prefix of the operation ID is enough.</p> <p>When loading the repo at an earlier operation, the working copy will be ignored, as if `--ignore-working-copy` had been specified.</p> <p>It is possible to run mutating commands when loading the repo at an earlier operation. Doing that is equivalent to having run concurrent commands starting at the earlier operation. There's rarely a reason to do that, but it is possible.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug logging</dd> 
<dt><b>--color</b> <i>&lt;WHEN&gt;</i></dt> 
<dd>When to colorize output <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>always</li> <li>never</li> <li>debug</li> <li>auto</li>
</ul> <dl> 
<dt><b>--quiet</b></dt> 
<dd>Silence non-primary command output <p>For example, `jj file list` will still list files, but it won't tell you if the working copy was snapshotted or if descendants were rebased.</p> <p>Warnings and errors will still be printed.</p> </dd> 
<dt><b>--no-pager</b></dt> 
<dd>Disable the pager</dd> 
<dt><b>--config</b> <i>&lt;NAME=VALUE&gt;</i></dt> 
<dd>Additional configuration options (can be repeated) <p>The name should be specified as TOML dotted keys. The value should be specified as a TOML expression. If string value isn't enclosed by any TOML constructs (such as array notation), quotes can be omitted.</p> </dd> 
<dt><b>--config-file</b> <i>&lt;PATH&gt;</i></dt> 
<dd>Additional configuration files (can be repeated)</dd>
</dl>

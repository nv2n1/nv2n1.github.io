---
title: "jj-diff(1)"
name: "jj-diff"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-diff/"
description: "jj-diff – Compare file contents between two revisions"
---

<p>jj-diff – Compare file contents between two revisions</p> <h2>SYNOPSIS</h2>
<pre><code>jj diff [-r|--revisions] [-R|--repository] [-f|--from] [--ignore-working-copy] [--no-integrate-operation] [-t|--to] [--ignore-immutable] [-T|--template] [--at-operation] [-s|--summary] [--debug] [--stat] [--color] [--types] [--name-only] [--quiet] [--git] [--no-pager] [--color-words] [--config] [--config-file] [--tool] [--context] [-w|--ignore-all-space] [-b|--ignore-space-change] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Compare file contents between two revisions</p>
<p>With the `-r` option, shows the changes compared to the parent revision. If there are several parent revisions (i.e., the given revision is a merge), then they will be merged and the changes from the result to the given revision will be shown.</p>
<p>With the `--from` and/or `--to` options, shows the difference from/to the given revisions. If either is left out, it defaults to the working-copy commit. For example, `jj diff --from main` shows the changes from &quot;main&quot; (perhaps a bookmark name) to the working-copy commit.</p>
<p>If no option is specified, it defaults to `-r @`.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--revisions</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Show changes in these revisions <p>If there are multiple revisions, then the total diff for all of them will be shown. For example, if you have a linear chain of revisions A..D, then `jj diff -r B::D` equals `jj diff --from A --to D`. Multiple heads and/or roots are supported, but gaps in the revset are not supported (e.g. `jj diff -r 'A|C'` in a linear chain A..C).</p> <p>If a revision is a merge commit, this shows changes *from* the automatic merge of the contents of all of its parents *to* the contents of the revision itself.</p> <p>If none of `-r`, `-f`, or `-t` is provided, then the default is `-r @`.</p> </dd> 
<dt><b>-f</b>, <b>--from</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Show changes from this revision <p>If none of `-r`, `-f`, or `-t` is provided, then the default is `-r @`.</p> </dd> 
<dt><b>-t</b>, <b>--to</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Show changes to this revision <p>If none of `-r`, `-f`, or `-t` is provided, then the default is `-r @`.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Restrict the diff to these paths</dd>
</dl> <h2>DIFF FORMATTING OPTIONS</h2>
<dl> 
<dt><b>-T</b>, <b>--template</b> <i>&lt;TEMPLATE&gt;</i></dt> 
<dd>Render each file diff entry using the given template <p>All 0-argument methods of the [`TreeDiffEntry` type] are available as keywords in the template expression. See [`jj help -k templates`] for more information.</p> <p>[`TreeDiffEntry` type]: https://docs.jj-vcs.dev/latest/templates/#treediffentry-type</p> <p>[`jj help -k templates`]: https://docs.jj-vcs.dev/latest/templates/</p> </dd> 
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
<dt><b>-w</b>, <b>--ignore-all-space</b></dt> 
<dd>Ignore whitespace when comparing lines</dd> 
<dt><b>-b</b>, <b>--ignore-space-change</b></dt> 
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

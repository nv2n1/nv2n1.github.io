---
title: "jj-restore(1)"
name: "jj-restore"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-restore/"
description: "jj-restore – Restore paths from another revision"
---

<p>jj-restore – Restore paths from another revision</p> <h2>SYNOPSIS</h2>
<pre><code>jj restore [-f|--from] [-R|--repository] [--ignore-working-copy] [-t|--into] [-c|--changes-in] [--no-integrate-operation] [--ignore-immutable] [--at-operation] [-i|--interactive] [--debug] [--tool] [--color] [--restore-descendants] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Restore paths from another revision</p>
<p>That means that the paths get the same content in the destination (`--into`) as they had in the source (`--from`). This is typically used for undoing changes to some paths in the working copy (`jj restore &lt;paths&gt;`).</p>
<p>If only one of `--from` or `--into` is specified, the other one defaults to the working copy.</p>
<p>When neither `--from` nor `--into` is specified, the command restores into the working copy from its parent(s). `jj restore` without arguments is similar to `jj abandon`, except that it leaves an empty revision with its description and other metadata preserved.</p>
<p>See `jj diffedit` if you'd like to restore portions of files rather than entire files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--from</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Revision to restore from (source)</dd> 
<dt><b>-t</b>, <b>--into</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Revision to restore into (destination)</dd> 
<dt><b>-c</b>, <b>--changes-in</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Undo the changes in a revision as compared to the merge of its parents. <p>This undoes the changes that can be seen with `jj diff -r REVSET`. If `REVSET` only has a single parent, this option is equivalent to `jj restore --into REVSET --from REVSET-`.</p> <p>The default behavior of `jj restore` is equivalent to `jj restore --changes-in @`.</p> </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactively choose which parts to restore</dd> 
<dt><b>--tool</b> <i>&lt;NAME&gt;</i></dt> 
<dd>Specify diff editor to be used (implies --interactive)</dd> 
<dt><b>--restore-descendants</b></dt> 
<dd>Preserve the content (not the diff) when rebasing descendants</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Restore only these paths (instead of all paths)</dd>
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

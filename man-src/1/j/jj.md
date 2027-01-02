---
title: "jj(1)"
name: "jj"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj/"
description: "jj – Jujutsu (An experimental VCS)"
---

<p>jj – Jujutsu (An experimental VCS)</p> <h2>SYNOPSIS</h2>
<pre><code>jj [-R|--repository] [--ignore-working-copy] [--no-integrate-operation] [--ignore-immutable] [--at-operation] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [-V|--version] [subcommands]</code></pre><h2>DESCRIPTION</h2>
<p>Jujutsu (An experimental VCS)</p>
<p>To get started, see the tutorial [`jj help -k tutorial`].</p>
<p>[`jj help -k tutorial`]: https://docs.jj-vcs.dev/latest/tutorial/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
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
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>jj-abandon(1)</dt> 
<dd>Abandon a revision</dd> 
<dt>jj-absorb(1)</dt> 
<dd>Move changes from a revision into the stack of mutable revisions</dd> 
<dt>jj-arrange(1)</dt> 
<dd>Interactively arrange the commit graph</dd> 
<dt>jj-bisect(1)</dt> 
<dd>Find a bad revision by bisection</dd> 
<dt>jj-bookmark(1)</dt> 
<dd>Manage bookmarks [default alias: b]</dd> 
<dt>jj-commit(1)</dt> 
<dd>Update the description and create a new change on top [default alias: ci]</dd> 
<dt>jj-config(1)</dt> 
<dd>Manage config options</dd> 
<dt>jj-describe(1)</dt> 
<dd>Update the change description or other metadata [default alias: desc]</dd> 
<dt>jj-diff(1)</dt> 
<dd>Compare file contents between two revisions</dd> 
<dt>jj-diffedit(1)</dt> 
<dd>Touch up the content changes in a revision with a diff editor</dd> 
<dt>jj-duplicate(1)</dt> 
<dd>Create new changes with the same content as existing ones</dd> 
<dt>jj-edit(1)</dt> 
<dd>Sets the specified revision as the working-copy revision</dd> 
<dt>jj-evolog(1)</dt> 
<dd>Show how a change has evolved over time</dd> 
<dt>jj-file(1)</dt> 
<dd>File operations</dd> 
<dt>jj-fix(1)</dt> 
<dd>Update files with formatting fixes or other changes</dd> 
<dt>jj-gerrit(1)</dt> 
<dd>Interact with Gerrit Code Review</dd> 
<dt>jj-git(1)</dt> 
<dd>Commands for working with Git remotes and the underlying Git repo</dd> 
<dt>jj-help(1)</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd> 
<dt>jj-interdiff(1)</dt> 
<dd>Show differences between the diffs of two revisions</dd> 
<dt>jj-log(1)</dt> 
<dd>Show revision history</dd> 
<dt>jj-metaedit(1)</dt> 
<dd>Modify the metadata of a revision without changing its content</dd> 
<dt>jj-new(1)</dt> 
<dd>Create a new, empty change and (by default) edit it in the working copy</dd> 
<dt>jj-next(1)</dt> 
<dd>Move the working-copy commit to the child revision</dd> 
<dt>jj-operation(1)</dt> 
<dd>Commands for working with the operation log</dd> 
<dt>jj-parallelize(1)</dt> 
<dd>Parallelize revisions by making them siblings</dd> 
<dt>jj-prev(1)</dt> 
<dd>Change the working copy revision relative to the parent revision</dd> 
<dt>jj-rebase(1)</dt> 
<dd>Move revisions to different parent(s)</dd> 
<dt>jj-redo(1)</dt> 
<dd>Redo the most recently undone operation</dd> 
<dt>jj-resolve(1)</dt> 
<dd>Resolve conflicted files with an external merge tool</dd> 
<dt>jj-restore(1)</dt> 
<dd>Restore paths from another revision</dd> 
<dt>jj-revert(1)</dt> 
<dd>Apply the reverse of the given revision(s)</dd> 
<dt>jj-root(1)</dt> 
<dd>Show the current workspace root directory (shortcut for `jj workspace root`)</dd> 
<dt>jj-run(1)</dt> 
<dd>Run a command across a set of revisions.</dd> 
<dt>jj-show(1)</dt> 
<dd>Show revision metadata and diff</dd> 
<dt>jj-sign(1)</dt> 
<dd>Cryptographically sign a revision</dd> 
<dt>jj-simplify-parents(1)</dt> 
<dd>Simplify parent edges for the specified revision(s)</dd> 
<dt>jj-sparse(1)</dt> 
<dd>Manage which paths from the working-copy commit are present in the working copy</dd> 
<dt>jj-split(1)</dt> 
<dd>Split a revision in two</dd> 
<dt>jj-squash(1)</dt> 
<dd>Move changes from a revision into another revision</dd> 
<dt>jj-status(1)</dt> 
<dd>Show high-level repo status [default alias: st]</dd> 
<dt>jj-tag(1)</dt> 
<dd>Manage tags</dd> 
<dt>jj-undo(1)</dt> 
<dd>Undo the last operation</dd> 
<dt>jj-unsign(1)</dt> 
<dd>Drop a cryptographic signature</dd> 
<dt>jj-util(1)</dt> 
<dd>Infrequently used commands such as for generating shell completions</dd> 
<dt>jj-version(1)</dt> 
<dd>Display version information</dd> 
<dt>jj-workspace(1)</dt> 
<dd>Commands for working with workspaces</dd>
</dl> <h2>EXTRA</h2>
<p>'jj help --help' lists available keywords. Use 'jj help -k' to show help for one of these keywords.</p> <h2>VERSION</h2>
<p>v0.44.0</p>

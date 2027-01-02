---
title: "jj-git-push(1)"
name: "jj-git-push"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-git-push/"
description: "jj-git-push – Push to a Git remote"
---

<p>jj-git-push – Push to a Git remote</p> <h2>SYNOPSIS</h2>
<pre><code>jj git push [-R|--repository] [--remote] [-b|--bookmark] [--ignore-working-copy] [--no-integrate-operation] [-t|--tag] [--all] [--ignore-immutable] [--at-operation] [--tracked] [--debug] [--deleted] [--allow-empty-description] [--color] [--allow-private] [--quiet] [--allow-conflicts] [--no-pager] [--config] [-r|--revision] [-c|--change] [--config-file] [--named] [--dry-run] [-o|--option] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Push to a Git remote</p>
<p>By default, pushes tracking bookmarks and tags pointing to `remote_bookmarks(remote=&lt;remote&gt;)..@`. Use `--bookmark`/`--tag` to push specific bookmarks or tags. Use `--all` to push all bookmarks and tags. Use `--change` to generate bookmark names based on the change IDs of specific commits.</p>
<p>When pushing a bookmark or tag, the command pushes all commits in the range from the remote's current position up to and including its target commit. Any descendant commits beyond the reference are not pushed.</p>
<p>If the local reference has changed from the last fetch, push will update the remote reference to the new position after passing safety checks. This is similar to `git push --force-with-lease` - the remote is updated only if its current state matches what Jujutsu last fetched.</p>
<p>Unlike in Git, the remote to push to is not derived from the tracked remote bookmarks. Use `--remote` to select the remote Git repository by name. There is no option to push to multiple remotes.</p>
<p>Before the command actually moves, creates, or deletes a remote bookmark, it makes several [safety checks]. If there is a problem, you may need to run `jj git fetch --remote &lt;remote name&gt;` and/or resolve some [bookmark conflicts].</p>
<p>[safety checks]: https://docs.jj-vcs.dev/latest/bookmarks/#pushing-bookmarks-safety-checks</p>
<p>[bookmark conflicts]: https://docs.jj-vcs.dev/latest/bookmarks/#conflicts</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--remote</b> <i>&lt;REMOTE&gt;</i></dt> 
<dd>The remote to push to (only named remotes are supported) <p>This defaults to the `git.push` setting. If that is not configured, and if there are multiple remotes, the remote named &quot;origin&quot; will be used.</p> </dd> 
<dt><b>-b</b>, <b>--bookmark</b> <i>&lt;BOOKMARK&gt;</i></dt> 
<dd>Push only this bookmark, or bookmarks matching a pattern (can be repeated) <p>If a bookmark isn't tracking anything yet, the remote bookmark will be tracked automatically.</p> <p>By default, the specified pattern matches bookmark names with glob syntax. You can also use other [string pattern syntax].</p> <p>[string pattern syntax]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>-t</b>, <b>--tag</b> <i>&lt;TAG&gt;</i></dt> 
<dd>Push only this tag, or tags matching a pattern (can be repeated) <p>If a tag isn't tracking anything yet, the remote tag will be tracked automatically.</p> <p>By default, the specified pattern matches tag names with glob syntax. You can also use other [string pattern syntax].</p> <p>[string pattern syntax]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>--all</b></dt> 
<dd>Push all bookmarks and tags (including new ones)</dd> 
<dt><b>--tracked</b></dt> 
<dd>Push all tracked bookmarks and tags <p>This usually means that the bookmark or tag was already pushed to or fetched from the [relevant remote].</p> <p>[relevant remote]: https://docs.jj-vcs.dev/latest/bookmarks#remotes-and-tracked-bookmarks</p> </dd> 
<dt><b>--deleted</b></dt> 
<dd>Push all deleted bookmarks and tags <p>Only tracked bookmarks and tags can be successfully deleted on the remote. A warning will be printed if any untracked bookmarks or tags on the remote correspond to missing local bookmarks or tags.</p> </dd> 
<dt><b>--allow-empty-description</b></dt> 
<dd>Allow pushing commits with empty descriptions</dd> 
<dt><b>--allow-private</b></dt> 
<dd>Allow pushing commits that are private <p>The set of private commits can be configured by the `git.private-commits` setting. The default is `none()`, meaning all commits are eligible to be pushed.</p> </dd> 
<dt><b>--allow-conflicts</b></dt> 
<dd>Allow pushing commits that contain conflicts</dd> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Push bookmarks and tags pointing to these commits (can be repeated)</dd> 
<dt><b>-c</b>, <b>--change</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Push this commit by creating a bookmark (can be repeated) <p>The created bookmark will be tracked automatically. Use the `templates.git_push_bookmark` setting to customize the generated bookmark name. The default is `&quot;push-&quot; ++ change_id.short()`.</p> </dd> 
<dt><b>--named</b> <i>&lt;NAME=REVISION&gt;</i></dt> 
<dd>Specify a new bookmark name and a revision to push under that name, e.g. '--named myfeature=@' <p>Automatically tracks the bookmark if it is new.</p> </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Only display what will change on the remote</dd> 
<dt><b>-o</b>, <b>--option</b> <i>&lt;OPTION&gt;</i></dt> 
<dd>Git push options</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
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

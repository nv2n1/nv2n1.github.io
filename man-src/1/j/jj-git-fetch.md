---
title: "jj-git-fetch(1)"
name: "jj-git-fetch"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-git-fetch/"
description: "jj-git-fetch – Fetch from a Git remote"
---

<p>jj-git-fetch – Fetch from a Git remote</p> <h2>SYNOPSIS</h2>
<pre><code>jj git fetch [-b|--branch] [-R|--repository] [--ignore-working-copy] [-t|--tag] [--no-integrate-operation] [--tracked] [--ignore-immutable] [--remote] [--all-remotes] [--at-operation] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Fetch from a Git remote</p>
<p>If no remotes are specified, fetches the remotes specified by the `git.fetch` setting. If that is not configured and there are multiple remotes, the remote named &quot;origin&quot; will be used.</p>
<p>If no branches nor tags are specified, fetches bookmarks and tags specified by the `remotes.&lt;name&gt;.fetch-bookmarks`/`fetch-tags` settings. If `remotes.&lt;name&gt;.fetch-bookmarks` is not configured, the default fetch refspecs for the selected remotes are read from the Git configuration.</p>
<p>Commits that are no longer reachable from any branch on the remote will be considered abandoned by the remote, and will be abandoned in the local repo to match the remote. Set `git.abandon-unreachable-commits` to `false` to disable this behavior.</p>
<p>If a working-copy commit gets abandoned, it will be given a new, empty commit. This is true in general; it is not specific to this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <i>&lt;BRANCH&gt;</i></dt> 
<dd>Name of the branch to fetch (can be repeated) <p>By default, the specified pattern matches branch names with glob syntax, but only `*` is expanded. Other wildcard characters such as `?` are *not* supported. Patterns can be repeated or combined with [logical operators] to specify multiple branches, but only union and negative intersection are supported.</p> <p>Examples: `push-*`, `(push-* | foo/*) ~ foo/unwanted`</p> <p>[logical operators]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>-t</b>, <b>--tag</b> <i>&lt;TAG&gt;</i></dt> 
<dd>Fetch only some of the tags (can be repeated) <p>By default, the specified pattern matches tag names with glob syntax, but only `*` is expanded. Other wildcard characters such as `?` are *not* supported. Patterns can be repeated or combined with [logical operators] to specify multiple tags, but only union and negative intersection are supported.</p> <p>[logical operators]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>--tracked</b></dt> 
<dd>Fetch only tracked bookmarks and tags <p>This fetches only bookmarks and tags that are already tracked from the specified remote(s).</p> </dd> 
<dt><b>--remote</b> <i>&lt;REMOTE&gt;</i></dt> 
<dd>The remote to fetch from (only named remotes are supported, can be repeated) <p>By default, the specified pattern matches remote names with glob syntax, e.g. `--remote '*'`. You can also use other [string pattern syntax].</p> <p>[string pattern syntax]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>--all-remotes</b></dt> 
<dd>Fetch from all remotes</dd> 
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

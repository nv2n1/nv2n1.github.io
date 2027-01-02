---
title: "jj-tag-list(1)"
name: "jj-tag-list"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-tag-list/"
description: "jj-tag-list – List tags and their targets"
---

<p>jj-tag-list – List tags and their targets</p> <h2>SYNOPSIS</h2>
<pre><code>jj tag list [-a|--all-remotes] [-R|--repository] [--ignore-working-copy] [--remote] [--no-integrate-operation] [-t|--tracked] [-c|--conflicted] [--ignore-immutable] [--at-operation] [-r|--revision] [--debug] [-T|--template] [--color] [--sort] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [NAMES]</code></pre><h2>DESCRIPTION</h2>
<p>List tags and their targets</p>
<p>By default, a tracked remote tag will be included only if its target is different from the local tag. An untracked remote tag won't be listed. For a conflicted tag (both local and remote), old target revisions are preceded by a &quot;-&quot; and new target revisions are preceded by a &quot;+&quot;.</p>
<p>The `-r` flag combined with revset expressions can be used for filtering. For example:</p>
<p>* `jj tag list -r 'REV::'` shows tags whose targets are descendants of REV (similar to `git tag --contains REV`).</p>
<p>* `jj tag list -r '::REV'` shows tags whose targets are ancestors of REV (similar to `git tag --merged REV`).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all-remotes</b></dt> 
<dd>Show all tracked and untracked remote tags including the ones whose targets are synchronized with the local tags</dd> 
<dt><b>--remote</b> <i>&lt;REMOTE&gt;</i></dt> 
<dd>Show all tracked and untracked remote tags belonging to this remote <p>Can be combined with `--tracked` or `--conflicted` to filter the tags shown (can be repeated.)</p> <p>By default, the specified pattern matches remote names with glob syntax. You can also use other [string pattern syntax].</p> <p>[string pattern syntax]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd> 
<dt><b>-t</b>, <b>--tracked</b></dt> 
<dd>Show tracked remote tags only <p>This omits local Git-tracking tags by default.</p> </dd> 
<dt><b>-c</b>, <b>--conflicted</b></dt> 
<dd>Show conflicted tags only</dd> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Show tags whose local targets are in the given revisions <p>Note that `-r deleted_tag` will not work since `deleted_tag` wouldn't have a local target.</p> </dd> 
<dt><b>-T</b>, <b>--template</b> <i>&lt;TEMPLATE&gt;</i></dt> 
<dd>Render each tag using the given template <p>All 0-argument methods of the [`CommitRef` type] are available as keywords in the template expression. See [`jj help -k templates`] for more information.</p> <p>The default template can be set by the `templates.tag_list` setting.</p> <p>[`CommitRef` type]: https://docs.jj-vcs.dev/latest/templates/#commitref-type</p> <p>[`jj help -k templates`]: https://docs.jj-vcs.dev/latest/templates/</p> </dd> 
<dt><b>--sort</b> <i>&lt;SORT_KEY&gt;</i></dt> 
<dd>Sort tags based on the given key (or multiple keys) <p>Suffix the key with `-` to sort in descending order of the value (e.g. `--sort name-`). Note that when using multiple keys, the first key is the most significant.</p> <p>This defaults to the `ui.tag-list-sort-keys` setting.</p> <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>name</li> <li>name-</li> <li>author-name</li> <li>author-name-</li> <li>author-email</li> <li>author-email-</li> <li>author-date</li> <li>author-date-</li> <li>committer-name</li> <li>committer-name-</li> <li>committer-email</li> <li>committer-email-</li> <li>committer-date</li> <li>committer-date-</li>
</ul> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>NAMES</i>]</dt> 
<dd>Show tags whose local name matches <p>By default, the specified pattern matches tag names with glob syntax. You can also use other [string pattern syntax].</p> <p>[string pattern syntax]: https://docs.jj-vcs.dev/latest/revsets/#string-patterns</p> </dd>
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

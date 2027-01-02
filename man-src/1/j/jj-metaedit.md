---
title: "jj-metaedit(1)"
name: "jj-metaedit"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-metaedit/"
description: "jj-metaedit – Modify the metadata of a revision without changing its content"
---

<p>jj-metaedit – Modify the metadata of a revision without changing its content</p> <h2>SYNOPSIS</h2>
<pre><code>jj metaedit [-R|--repository] [--ignore-working-copy] [--update-change-id] [-m|--message] [--no-integrate-operation] [--ignore-immutable] [--update-author-timestamp] [--at-operation] [--update-author] [--author] [--debug] [--author-timestamp] [--color] [--force-rewrite] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [REVSETS]</code></pre><h2>DESCRIPTION</h2>
<p>Modify the metadata of a revision without changing its content</p>
<p>Whenever any metadata is updated, the committer name, email, and timestamp are also updated for all rebased commits. The name and email may come from the `JJ_USER` and `JJ_EMAIL` environment variables, as well as by passing `--config user.name` and `--config user.email`.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--update-change-id</b></dt> 
<dd>Generate a new change-id <p>This generates a new change-id for the revision.</p> </dd> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>Update the change description <p>This updates the change description, without opening the editor.</p> <p>Use `jj describe` if you want to use an editor.</p> </dd> 
<dt><b>--update-author-timestamp</b></dt> 
<dd>Update the author timestamp <p>This updates the author date to the current time, without modifying the author.</p> </dd> 
<dt><b>--update-author</b></dt> 
<dd>Update the author to the configured user <p>This updates the author name and email. The author timestamp is not modified – use --update-author-timestamp to update the author timestamp.</p> <p>You can use it in combination with the JJ_USER and JJ_EMAIL environment variables to set a different author:</p> <p>$ JJ_USER='Foo Bar' JJ_EMAIL=foo@bar.com jj metaedit --update-author</p> </dd> 
<dt><b>--author</b> <i>&lt;AUTHOR&gt;</i></dt> 
<dd>Set author to the provided string <p>This changes author name and email while retaining author timestamp for non-discardable commits.</p> <p>```shell $ jj metaedit --author &quot;Foo Bar &lt;foo@bar.com&gt;&quot; ```</p> </dd> 
<dt><b>--author-timestamp</b> <i>&lt;AUTHOR_TIMESTAMP&gt;</i></dt> 
<dd>Set the author date to the given date <p>The date can either be human readable ([RFC2822], eg 'Sun, 23 Jan 2000 01:23:45 PST') or a time stamp ([RFC3339], eg '2000-01-23T01:23:45-08:00').</p> <p>[RFC2822]: https://datatracker.ietf.org/doc/html/rfc2822</p> <p>[RFC3339]: https://datatracker.ietf.org/doc/html/rfc3339</p> </dd> 
<dt><b>--force-rewrite</b></dt> 
<dd>Rewrite the commit, even if no other metadata changed <p>This updates the committer timestamp to the current time, as well as the committer name and email.</p> <p>Even if this option is not passed, the committer name, email, and timestamp will be updated if other metadata is updated. This option just forces every commit to be rewritten whether or not there are other changes.</p> <p>You can use it in combination with the `JJ_USER` and `JJ_EMAIL` environment variables to set a different committer:</p> <p>$ JJ_USER='Foo Bar' JJ_EMAIL=foo@bar.com jj metaedit --force-rewrite</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>REVSETS</i>]</dt> 
<dd>The revision(s) to modify (default: @) [aliases: -r]</dd>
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

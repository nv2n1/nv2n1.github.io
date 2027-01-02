---
title: "jj-bisect-run(1)"
name: "jj-bisect-run"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-bisect-run/"
description: "jj-bisect-run – Run a given command to find the first bad revision"
---

<p>jj-bisect-run – Run a given command to find the first bad revision</p> <h2>SYNOPSIS</h2>
<pre><code>jj bisect run &lt;-r|--range&gt; [-R|--repository] [--ignore-working-copy] [--find-good] [--no-integrate-operation] [--ignore-immutable] [--at-operation] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [COMMAND] [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>Run a given command to find the first bad revision</p>
<p>Uses binary search to find the first &quot;bad&quot; revision. Revisions are evaluated by running the given command (see the documentation for `&lt;COMMAND&gt;` for details).</p>
<p>It is assumed that if a given revision is &quot;bad&quot;, then all its descendants in the input range are also &quot;bad&quot;.</p>
<p>The target of the bisection can be inverted to look for the first &quot;good&quot; revision by passing `--find-good`.</p>
<p>Hint: You can pass your shell as the command, then run manual tests in a script. When you're done, make sure to exit the shell with an appropriate error code depending on the desired outcome (e.g., `exit 0` to mark the revision as &quot;good&quot;).</p>
<p>Example: To run `cargo test` with the changes from revision `xyz` applied: ```shell jj bisect run --range v1.0..main -- bash -c &quot;jj duplicate xyz -B @ &amp;&amp; cargo test&quot; ```</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--range</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Range of revisions to bisect (can be repeated) <p>This is typically a range like `v1.0..main`. The heads of the range are assumed to be bad. Ancestors of the range that are not also in the range are assumed to be good.</p> <p>The union of all given ranges are used as the input for the bisection.</p> </dd> 
<dt><b>--find-good</b></dt> 
<dd>Find the first good revision instead <p>The interpretation of exit statuses will be inverted (excluding special exit statuses), so status 0 means bad and other non-zero statuses mean good.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>COMMAND</i>]</dt> 
<dd>Command to run to determine the status of a revision <p>Each revision being checked will be directly edited (will become the current working copy) before running this command. The exit status of the command will be used to mark revisions as &quot;good&quot; or &quot;bad&quot;: status 0 means &quot;good&quot;, 125 means to skip the revision, 127 (command not found) will abort the bisection, and any other non-zero exit status means the revision is &quot;bad&quot;.</p> <p>The target's commit ID is available to the command in the `$JJ_BISECT_TARGET` environment variable.</p> </dd> 
<dt>[<i>ARGS</i>]</dt> 
<dd>Arguments to pass to the command <p>Hint: Use a `--` separator to allow passing arguments starting with `-`. For example: `jj bisect run --range=... -- test -f some-file`.</p> </dd>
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

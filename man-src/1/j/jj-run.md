---
title: "jj-run(1)"
name: "jj-run"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-run/"
description: "jj-run – Run a command across a set of revisions."
---

<p>jj-run – Run a command across a set of revisions.</p> <h2>SYNOPSIS</h2>
<pre><code>jj run [-r|--revision] [-R|--repository] [--ignore-working-copy] [-j|--jobs] [--no-integrate-operation] [--ignore-immutable] [--root] [--at-operation] [--clean] [--debug] [--restore-descendants] [--color] [--passthrough] [--ignore-changes] [--quiet] [--ignore-errors] [--no-pager] [--config] [--config-file] [-h|--help] &lt;COMMAND&gt; [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p>Run a command across a set of revisions.</p>
<p>Checks out each revision in an isolated working copy, runs the command, then amends the revision with the resulting working copy. By default, descendants are rebased on top of the amended revisions, propagating the diff. Use `--restore-descendants` to keep descendants' content unchanged instead, or `--ignore-changes` to run the command without rewriting any commits.</p>
<p>The command is executed with the following environment variables set:</p>
<p>- JJ_CHANGE_ID - JJ_COMMIT_ID - JJ_WORKSPACE_ROOT</p>
<p>### Example</p>
<p>```shell # Run pre-commit on your local work $ jj run -j 4 -- pre-commit run .github/pre-commit.yaml ```</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revisions to change</dd> 
<dt><b>-j</b>, <b>--jobs</b> <i>&lt;JOBS&gt;</i></dt> 
<dd>How many processes should run in parallel <p>Overrides the `run.jobs` config setting. Defaults to 1 if neither is set.</p> </dd> 
<dt><b>--root</b></dt> 
<dd>Run the command from the working-copy root in each commit instead of from the subdirectory `jj run` was invoked from</dd> 
<dt><b>--clean</b></dt> 
<dd>Delete each working copy before running the command <p>By default `jj run` reuses working copies between invocations so build artifacts are preserved. With `--clean`, every commit starts from a freshly checked-out tree.</p> </dd> 
<dt><b>--restore-descendants</b></dt> 
<dd>Preserve the content (not the diff) when rebasing descendants</dd> 
<dt><b>--passthrough</b></dt> 
<dd>Pass through stdout and stderr directly to the terminal <p>The command's stdout and stderr are connected directly to the terminal (instead of being captured), so programs that behave differently on a TTY (e.g. colored output, progress bars) work as expected. Stdin is not inherited. Only one job is allowed since parallel jobs would interleave their output.</p> </dd> 
<dt><b>--ignore-changes</b></dt> 
<dd>Run the command without rewriting any commits. <p>Each revision is checked out and the command is executed, but changes made to the working copy are discarded. Useful for read-only checks (tests, linters).</p> <p>This option permits running on immutable commits without passing `--ignore-immutable`.</p> </dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Continue with remaining revisions when a command's exit code indicates failure <p>Any changes made by a failed command will not be saved, but changes from successful commands are still applied atomically at the end.</p> <p>The exit code from any failed command will not impact the exit code of `jj run` itself.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>&lt;<i>COMMAND</i>&gt;</dt> 
<dd>Command to run across all selected revisions</dd> 
<dt>[<i>ARGS</i>]</dt> 
<dd>Arguments to pass to the command <p>Hint: Use a `--` separator to allow passing arguments starting with `-`. For example `jj run --revisions=... -- cargo build --release`.</p> </dd>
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

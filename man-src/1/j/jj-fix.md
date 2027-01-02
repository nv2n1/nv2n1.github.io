---
title: "jj-fix(1)"
name: "jj-fix"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-fix/"
description: "jj-fix – Update files with formatting fixes or other changes"
---

<p>jj-fix – Update files with formatting fixes or other changes</p> <h2>SYNOPSIS</h2>
<pre><code>jj fix [-R|--repository] [-s|--source] [--ignore-working-copy] [--include-unchanged-files] [-a|--all-lines] [--no-integrate-operation] [--ignore-immutable] [--at-operation] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Update files with formatting fixes or other changes</p>
<p>The primary use case for this command is to apply the results of automatic code formatting tools to revisions that may not be properly formatted yet. It can also be used to modify files with other tools like `sed` or `sort`.</p>
<p>The modification made by `jj fix` can be reviewed by `jj op show -p`.</p>
<p>### How it works</p>
<p>The changed files in the given revisions will be updated with any fixes determined by passing their file content through any external tools the user has configured for those files. Descendants will also be updated by passing their versions of the same files through the same tools, which will ensure that the fixes are not lost. This will never result in new conflicts. Files with existing conflicts will be updated on all sides of the conflict, which can potentially increase or decrease the number of conflict markers.</p>
<p>### Deduplication</p>
<p>When fixing multiple commits, if the same file content appears at the same path in different commits, the tool is run only once and the result is reused. This means that tools used with `jj fix` must produce deterministic output.</p>
<p>### Configuration</p>
<p>See `jj help -k config` chapter `Code formatting and other file content transformations` to understand how to configure your tools.</p>
<p>### Execution Example</p>
<p>Let's consider the following configuration is set. We have two code formatters (`clang-format` and `black`), which apply to three different file extensions (`.cc`, `.h`, and `.py`):</p>
<p>```toml [fix.tools.clang-format] command = [&quot;/usr/bin/clang-format&quot;, &quot;--assume-filename=$path&quot;] patterns = [&quot;glob:'**/*.cc'&quot;, <br/> &quot;glob:'**/*.h'&quot;]</p>
<p>[fix.tools.black] command = [&quot;/usr/bin/black&quot;, &quot;-&quot;, &quot;--stdin-filename=$path&quot;] patterns = [&quot;glob:'**/*.py'&quot;] ```</p>
<p>Now, let's see what would happen to the following history, when executing `jj fix`.</p>
<p>```text C (mutable) | Modifies file: foo.py | B @ (working copy - mutable) | Modifies file: README.md | A (mutable) | Modifies files: src/bar.cc and src/bar.h | X (immutable) ```</p>
<p>By default, `jj fix` will modify revisions that matches the revset `reachable(@, mutable())` (see `jj help -k revsets`) which corresponds to the revisions `A`, `B` and `C` here.</p>
<p>The following operations will then happen:</p>
<p>- For revision `A`, content from this revision for files `src/bar.cc` and <br/> `src/bar.h` will each be provided to `clang-format` and the result output <br/> will be used to recreate revision `A` which we will call `A'`. All other <br/> files are untouched. - For revision `B`, same thing happen for files `src/bar.cc` and `src/bar.h` <br/> Their content from revision `B` will go through `clang-format`. The file <br/> `README.md` as any other files, are untouched as no pattern matches it. We <br/> obtain revision `B'`. - For revision `C`, `src/bar.cc` and `src/bar.h` goes through `clang-format` <br/> and file `foo.py` is fixed using `black`. Any other file is untouched. We <br/> obtain revision `C'`.</p>
<p>```text C (mutable) /-&gt; C' | src/bar.cc -&gt; clang-format -| | | src/bar.h --&gt; clang-format -| | | foo.py -----&gt; black --------| | | * --------------------------/ | | | B @ (working copy - mutable) /-&gt; B' @ | src/bar.cc -&gt; clang-format -| | | src/bar.h --&gt; clang-format -| | | * --------------------------| | | | A (mutable) /-&gt; A' | src/bar.cc -&gt; clang-format -| | | src/bar.h --&gt; clang-format -| | | * --------------------------/ | | | X (immutable) X ```</p>
<p>The revisions are now all correctly formatted according to the configuration.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--source</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Fix files in the specified revision(s) and their descendants. If no revisions are specified, this defaults to the `revsets.fix` setting, or `reachable(@, mutable())` if it is not set</dd> 
<dt><b>--include-unchanged-files</b></dt> 
<dd>Fix unchanged files in addition to changed ones. If no paths are specified, all files in the repo will be fixed</dd> 
<dt><b>-a</b>, <b>--all-lines</b></dt> 
<dd>Format all lines instead of only modified lines. <p>If the formatter doesn't support formatting only modified lines, then this option has no effect since the formatter always formats all lines.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Fix only these paths</dd>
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

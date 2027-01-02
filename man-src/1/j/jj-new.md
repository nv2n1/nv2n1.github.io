---
title: "jj-new(1)"
name: "jj-new"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-new/"
description: "jj-new – Create a new, empty change and (by default) edit it in the working copy"
---

<p>jj-new – Create a new, empty change and (by default) edit it in the working copy</p> <h2>SYNOPSIS</h2>
<pre><code>jj new [-R|--repository] [--ignore-working-copy] [-m|--message] [--no-edit] [--no-integrate-operation] [--ignore-immutable] [-A|--insert-after] [--at-operation] [-B|--insert-before] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [REVSETS]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new, empty change and (by default) edit it in the working copy</p>
<p>By default, `jj` will edit the new change, making the [working copy] represent the new commit. This can be avoided with `--no-edit`.</p>
<p>Note that you can create a merge commit by specifying multiple revisions as argument. For example, `jj new @ main` will create a new commit with the working copy and the `main` bookmark as parents.</p>
<p>[working copy]: https://docs.jj-vcs.dev/latest/working-copy/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>The change description to use</dd> 
<dt><b>--no-edit</b></dt> 
<dd>Do not edit the newly created change</dd> 
<dt><b>-A</b>, <b>--insert-after</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Insert the new change after the given commit(s) <p>Example: `jj new --insert-after A` creates a new change between `A` and its children:</p> <p>```text <br/> B C <br/> \ / <br/> B C =&gt; @ <br/> \ / | <br/> A A ```</p> <p>Specifying `--insert-after` multiple times will relocate all children of the given commits.</p> <p>Example: `jj new --insert-after A --insert-after X` creates a change with `A` and `X` as parents, and rebases all children on top of the new change:</p> <p>```text <br/> B Y <br/> \ / <br/> B Y =&gt; @ <br/> | | / \ <br/> A X A X ```</p> </dd> 
<dt><b>-B</b>, <b>--insert-before</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Insert the new change before the given commit(s) <p>Example: `jj new --insert-before C` creates a new change between `C` and its parents:</p> <p>```text <br/> C <br/> | <br/> C =&gt; @ <br/> / \ / \ <br/> A B A B ```</p> <p>`--insert-after` and `--insert-before` can be combined.</p> <p>Example: `jj new --insert-after A --insert-before D`:</p> <p>```text <br/> D D <br/> | / \ <br/> C | C <br/> | =&gt; @ | <br/> B | B <br/> | \ / <br/> A A ```</p> <p>Similar to `--insert-after`, you can specify `--insert-before` multiple times.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>REVSETS</i>]</dt> 
<dd>Parent(s) of the new change [default: @] [aliases: -o, -r]</dd>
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

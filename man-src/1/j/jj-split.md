---
title: "jj-split(1)"
name: "jj-split"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-split/"
description: "jj-split – Split a revision in two"
---

<p>jj-split – Split a revision in two</p> <h2>SYNOPSIS</h2>
<pre><code>jj split [-i|--interactive] [-R|--repository] [--ignore-working-copy] [--tool] [--no-integrate-operation] [-r|--revision] [--ignore-immutable] [-o|--onto] [-A|--insert-after] [--at-operation] [-B|--insert-before] [--debug] [--color] [-m|--message] [--editor] [--quiet] [--no-pager] [-p|--parallel] [--config] [--config-file] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Split a revision in two</p>
<p>Starts a [diff editor] on the changes in the revision. Edit the right side of the diff until it has the content you want in the first commit. Once you close the editor, your revision will be split into two commits.</p>
<p>[diff editor]: <br/> https://docs.jj-vcs.dev/latest/config/#editing-diffs</p>
<p>By default, the selected changes stay in the original commit, and the remaining changes go into a new child commit:</p>
<p>```text L L' | | K (split) =&gt; K&quot; (remaining) | | J K' (selected) <br/> | <br/> J ```</p>
<p>With `--parallel/-p`, the two parts become sibling commits instead of parent and child:</p>
<p>```text <br/> L' L / \ | K' | (selected) K (split) =&gt; | K&quot; (remaining) | \ / J J ```</p>
<p>With `-o`, `-A`, or `-B`, the selected changes are extracted into a new commit at the specified location, while the remaining changes stay in place:</p>
<p>```text M M' | | L L' | | K (split) =&gt; K' (remaining, stays here) | | J J' <br/> | <br/> K&quot; (selected, inserted before J with -B J) ```</p>
<p>If the change you split had a description, you will be asked to enter a change description for each commit. If the change did not have a description, the second commit will not get a description, and you will be asked for a description only for the first commit.</p>
<p>Splitting an empty commit is not supported because the same effect can be achieved with `jj new`.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactively choose which parts to split <p>This is the default if no filesets are provided.</p> </dd> 
<dt><b>--tool</b> <i>&lt;NAME&gt;</i></dt> 
<dd>Specify diff editor to be used (implies --interactive)</dd> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSET&gt;</i> [default: @]</dt> 
<dd>The revision to split</dd> 
<dt><b>-o</b>, <b>--onto</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to rebase the selected changes onto (can be repeated to create a merge commit) <p>Extracts the selected changes into a new commit based on the given revision(s). The remaining changes stay in the original commit's location.</p> </dd> 
<dt><b>-A</b>, <b>--insert-after</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to insert after (can be repeated to create a merge commit) <p>Extracts the selected changes into a new commit inserted after the given revision(s). The remaining changes stay in the original commit's location.</p> </dd> 
<dt><b>-B</b>, <b>--insert-before</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to insert before (can be repeated to create a merge commit) <p>Extracts the selected changes into a new commit inserted before the given revision(s). The remaining changes stay in the original commit's location.</p> </dd> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>The change description to use for the selected changes (don't open editor) <p>Sets the description for the revision containing the selected changes. The other revision will keep its original description, if any.</p> </dd> 
<dt><b>--editor</b></dt> 
<dd>Open an editor to edit the change description(s) <p>Forces an editor to open when using `--message` to allow the message to be edited afterward.</p> </dd> 
<dt><b>-p</b>, <b>--parallel</b></dt> 
<dd>Split the revision into two parallel revisions instead of a parent and child</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Files matching any of these filesets are put in the selected changes</dd>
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

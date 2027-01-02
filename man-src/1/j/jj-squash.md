---
title: "jj-squash(1)"
name: "jj-squash"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-squash/"
description: "jj-squash – Move changes from a revision into another revision"
---

<p>jj-squash – Move changes from a revision into another revision</p> <h2>SYNOPSIS</h2>
<pre><code>jj squash [-r|--revision] [-R|--repository] [-f|--from] [--ignore-working-copy] [--no-integrate-operation] [-t|--into] [--ignore-immutable] [-o|--onto] [-A|--insert-after] [--at-operation] [-B|--insert-before] [--debug] [--color] [-m|--message] [--quiet] [-u|--use-destination-message] [--editor] [--no-pager] [--config] [-i|--interactive] [--config-file] [--tool] [-k|--keep-emptied] [-h|--help] [FILESETS]</code></pre><h2>DESCRIPTION</h2>
<p>Move changes from a revision into another revision</p>
<p>Without any options, moves the changes from the working-copy revision to the parent revision.</p>
<p>With the `-r` option, moves the changes from the specified revision to the parent revision. Fails if there are several parent revisions (i.e., the given revision is a merge).</p>
<p>With the `--from` and/or `--into` options, moves changes from/to the given revisions. If either is left out, it defaults to the working-copy commit. For example, `jj squash --into @--` moves changes from the working-copy commit to the grandparent.</p>
<p>If, after moving changes out, the source revision is empty compared to its parent(s), and `--keep-emptied` is not set, it will be abandoned. Without `--interactive` or paths, the source revision will always be empty.</p>
<p>If the source was abandoned and both the source and destination had a non-empty description, you will be asked for the combined description. If either was empty, then the other one will be used.</p>
<p>If a working-copy commit gets abandoned, it will be given a new, empty commit. This is true in general; it is not specific to this command.</p>
<p>The name &quot;squash&quot; comes from the idea of combining (squashing) the changes from multiple revisions together.</p>
<p>EXPERIMENTAL FEATURES</p>
<p>An alternative squashing UI is available via the `-o`, `-A`, and `-B` options. Using any of these options creates a new commit. They can be used together with one or more `--from` options (if no `--from` is specified, `--from @` is assumed).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Revision to squash into its parent (default: @). Incompatible with the experimental `-o`/`-A`/`-B` options</dd> 
<dt><b>-f</b>, <b>--from</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Revision(s) to squash from (default: @)</dd> 
<dt><b>-t</b>, <b>--into</b> <i>&lt;REVSET&gt;</i></dt> 
<dd>Revision to squash into (default: @)</dd> 
<dt><b>-o</b>, <b>--onto</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>(Experimental) The revision(s) to use as parent for the new commit (can be repeated to create a merge commit)</dd> 
<dt><b>-A</b>, <b>--insert-after</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>(Experimental) The revision(s) to insert the new commit after (can be repeated to create a merge commit)</dd> 
<dt><b>-B</b>, <b>--insert-before</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>(Experimental) The revision(s) to insert the new commit before (can be repeated to create a merge commit)</dd> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>The description to use for squashed revision (don't open editor)</dd> 
<dt><b>-u</b>, <b>--use-destination-message</b></dt> 
<dd>Use the description of the destination revision and discard the description(s) of the source revision(s)</dd> 
<dt><b>--editor</b></dt> 
<dd>Open an editor to edit the change description <p>Forces an editor to open when using `--message` to allow the message to be edited afterwards.</p> </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Interactively choose which parts to squash</dd> 
<dt><b>--tool</b> <i>&lt;NAME&gt;</i></dt> 
<dd>Specify diff editor to be used (implies --interactive)</dd> 
<dt><b>-k</b>, <b>--keep-emptied</b></dt> 
<dd>The source revision will not be abandoned</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>FILESETS</i>]</dt> 
<dd>Move only changes to these paths (instead of all paths)</dd>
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

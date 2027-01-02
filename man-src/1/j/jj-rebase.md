---
title: "jj-rebase(1)"
name: "jj-rebase"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-rebase/"
description: "jj-rebase – Move revisions to different parent(s)"
---

<p>jj-rebase – Move revisions to different parent(s)</p> <h2>SYNOPSIS</h2>
<pre><code>jj rebase [-b|--branch] [-R|--repository] [--ignore-working-copy] [-s|--source] [--no-integrate-operation] [-r|--revision] [--ignore-immutable] [-o|--onto] [-A|--insert-after] [--at-operation] [-B|--insert-before] [--debug] [--color] [--skip-emptied] [--keep-divergent] [--quiet] [--no-pager] [--simplify-parents] [--config] [--config-file] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Move revisions to different parent(s)</p>
<p>This command moves revisions to different parent(s) while preserving the changes (diff) in the revisions.</p>
<p>There are three different ways of specifying which revisions to rebase:</p>
<p>* `--source/-s` to rebase a revision and its descendants * `--branch/-b` to rebase a whole branch, relative to the destination * `--revisions/-r` to rebase the specified revisions without their <br/> descendants</p>
<p>If no option is specified, it defaults to `-b @`.</p>
<p>There are three different ways of specifying where the revisions should be rebased to:</p>
<p>* `--onto/-o` to rebase the revisions onto the specified targets * `--insert-after/-A` to rebase the revisions onto the specified targets and <br/> to rebase the targets' descendants onto the rebased revisions * `--insert-before/-B` to rebase the revisions onto the specified targets' <br/> parents and to rebase the targets and their descendants onto the rebased <br/> revisions</p>
<p>See the sections below for details about the different ways of specifying which revisions to rebase where.</p>
<p>If a working-copy revision gets abandoned, it will be given a new, empty revision. This is true in general; it is not specific to this command.</p>
<p>### Specifying which revisions to rebase</p>
<p>With `--source/-s`, the command rebases the specified revision and its descendants to the destination. For example, `jj rebase -s M -o O` would transform your history like this (letters followed by an apostrophe are post-rebase versions):</p>
<p>```text O N' | | | N M' | | | | M O | | =&gt; | | | L | L | |/ | | | K | K |/ |/ J J ```</p>
<p>Each revision passed to `-s` will become a direct child of the destination, so if you instead run `jj rebase -s M -s N -o O` (or `jj rebase -s 'M|N' -o O`) in the example above, then N' would instead be a direct child of O.</p>
<p>With `--branch/-b`, the command rebases the whole &quot;branch&quot; containing the specified revision. A &quot;branch&quot; is the set of revisions that includes:</p>
<p>* the specified revision and ancestors that are not also ancestors of the <br/> destination * all descendants of those revisions</p>
<p>In other words, `jj rebase -b X -o Y` rebases revisions in the revset `(Y..X)::` (which is equivalent to `jj rebase -s 'roots(Y..X)' -o Y` for a single root). For example, either `jj rebase -b L -o O` or `jj rebase -b M -o O` would transform your history like this (because `L` and `M` are on the same &quot;branch&quot;, relative to the destination):</p>
<p>```text O N' | | | N M' | | | | M | L' | | =&gt; |/ | | L K' | |/ | | K O |/ | J J ```</p>
<p>With `--revisions/-r`, the command rebases only the specified revisions to the destination. Any &quot;hole&quot; left behind will be filled by rebasing descendants onto the specified revisions' parent(s). For example, `jj rebase -r K -o M` would transform your history like this:</p>
<p>```text M K' | | | L M | | =&gt; | | K | L' |/ |/ J J ```</p>
<p>Multiple revisions can be specified, and any dependencies (graph edges) within the set will be preserved. For example, `jj rebase -r 'K|N' -o O` would transform your history like this:</p>
<p>```text O N' | | | N K' | | | | M O | | =&gt; | | | L | M' | |/ |/ | K | L' |/ |/ J J ```</p>
<p>`jj rebase -s X` is similar to `jj rebase -r X::` and will behave the same if X is a single revision. However, if X is a set of multiple revisions, or if you passed multiple `-s` arguments, then `jj rebase -s` will make each of the specified revisions an immediate child of the destination, while `jj rebase -r` will preserve dependencies within the set.</p>
<p>Note that you can create a merge revision by repeating the `-o` argument. For example, if you realize that revision L actually depends on revision M in order to work (in addition to its current parent K), you can run `jj rebase -s L -o K -o M`:</p>
<p>```text M L' | |\ | L M | | | =&gt; | | | K | K |/ |/ J J ```</p>
<p>### Specifying where to rebase the revisions</p>
<p>With `--onto/-o`, the command rebases the selected revisions onto the targets. Existing descendants of the targets will not be affected. See the section above for examples.</p>
<p>With `--insert-after/-A`, the selected revisions will be inserted after the targets. This is similar to `-o`, but if the targets have any existing descendants, then those will be rebased onto the rebased selected revisions.</p>
<p>For example, `jj rebase -r K -A L` will rewrite history like this: ```text N N' | | | M | M' |/ |/ L =&gt; K' | | | K L |/ | J J ```</p>
<p>The `-A` (and `-B`) argument can also be used for reordering revisions. For example, `jj rebase -r M -A J` will rewrite history like this: ```text M L' | | L K' | =&gt; | K M' | | J J ```</p>
<p>With `--insert-before/-B`, the selected revisions will be inserted before the targets. This is achieved by rebasing the selected revisions onto the target revisions' parents, and then rebasing the target revisions and their descendants onto the rebased revisions.</p>
<p>For example, `jj rebase -r K -B L` will rewrite history like this: ```text N N' | | | M | M' |/ |/ L =&gt; L' | | | K K' |/ | J J ```</p>
<p>The `-A` and `-B` arguments can also be combined, which can be useful around merges. For example, you can use `jj rebase -r K -A J -B M` to create a new merge (but `jj rebase -r M -o L -o K` might be simpler in this particular case): ```text M M' | |\ L L | | =&gt; | | | K | K' |/ |/ J J ```</p>
<p>To insert a commit inside an existing merge with `jj rebase -r O -A K -B M`: ```text O N' | |\ N | M' |\ | |\ | M | O'| | | =&gt; |/ / | L | L | | | | K | K | |/ |/ J J ```</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Rebase the whole branch relative to destination's ancestors (can be repeated) <p>`jj rebase -b=br -o=dst` is equivalent to `jj rebase '-s=roots(dst..br)' -o=dst`.</p> <p>If none of `-b`, `-s`, or `-r` is provided, then the default is `-b @`.</p> </dd> 
<dt><b>-s</b>, <b>--source</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Rebase specified revision(s) together with their trees of descendants (can be repeated) <p>Each specified revision will become a direct child of the destination revision(s), even if some of the source revisions are descendants of others.</p> <p>If none of `-b`, `-s`, or `-r` is provided, then the default is `-b @`.</p> </dd> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>Rebase the given revisions, rebasing descendants onto this revision's parent(s) <p>Unlike `-s` or `-b`, you may `jj rebase -r` a revision `A` onto a descendant of `A`.</p> <p>If none of `-b`, `-s`, or `-r` is provided, then the default is `-b @`.</p> </dd> 
<dt><b>-o</b>, <b>--onto</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to rebase onto (can be repeated to create a merge commit)</dd> 
<dt><b>-A</b>, <b>--insert-after</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to insert after (can be repeated to create a merge commit)</dd> 
<dt><b>-B</b>, <b>--insert-before</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revision(s) to insert before (can be repeated to create a merge commit)</dd> 
<dt><b>--skip-emptied</b></dt> 
<dd>If true, when rebasing would produce an empty commit, the commit is abandoned. It will not be abandoned if it was already empty before the rebase. Will never skip merge commits with multiple non-empty parents</dd> 
<dt><b>--keep-divergent</b></dt> 
<dd>Keep divergent commits while rebasing <p>Without this flag, divergent commits are abandoned while rebasing if another commit with the same change ID is already present in the destination with identical changes.</p> </dd> 
<dt><b>--simplify-parents</b></dt> 
<dd>Simplify parents of rebased commits, like `jj simplify-parents`, while rebasing them. Any parents that are ancestors of other parents will be removed</dd> 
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

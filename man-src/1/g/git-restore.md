---

title: "git-restore(1)"
name: "git-restore"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-restore/"
description: "git-restore – Restore working tree files"
---

<p>git-restore – Restore working tree files</p> <h2>SYNOPSIS</h2>
<pre><code>git restore [&lt;options&gt;] [--source=&lt;tree&gt;] [--staged] [--worktree] [--] &lt;pathspec&gt;...
git restore [&lt;options&gt;] [--source=&lt;tree&gt;] [--staged] [--worktree] --pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]
git restore (-p|--patch) [&lt;options&gt;] [--source=&lt;tree&gt;] [--staged] [--worktree] [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Restore specified paths in the working tree with some contents from a restore source. If a path is tracked but does not exist in the restore source, it will be removed to match the source.</p>
<p>The command can also be used to restore the content in the index with <b>--staged</b>, or restore both the working tree and the index with <b>--staged</b> <b>--worktree</b>.</p>
<p>By default, if <b>--staged</b> is given, the contents are restored from <b>HEAD</b>, otherwise from the index. Use <b>--source</b> to restore from a different commit.</p>
<p>See &quot;Reset, restore and revert&quot; in <b><a href="/docs/linux/man/1-git/">git</a></b>(1) for the differences between the three commands.</p> <h2>OPTIONS</h2>
<p><b>-s</b> <i>&lt;tree&gt;</i>, <b>--source=</b><i>&lt;tree&gt;</i></p>
<p>Restore the working tree files with the content from the given tree. It is common to specify the source tree by naming a commit, branch or tag associated with it.</p><p>If not specified, the contents are restored from <b>HEAD</b> if <b>--staged</b> is given, otherwise from the index.</p>
<p>As a special case, you may use &quot;<i>&lt;rev-A&gt;</i><b>...</b><i>&lt;rev-B&gt;</i>&quot; as a shortcut for the merge base of <i>&lt;rev-A&gt;</i> and <i>&lt;rev-B&gt;</i> if there is exactly one merge base. You can leave out at most one of <i>&lt;rev-A&gt;</i> and <i>&lt;rev-B&gt;</i>, in which case it defaults to <b>HEAD</b>.</p> <p><b>-p</b>, <b>--patch</b></p>
<p>Interactively select hunks in the difference between the restore source and the restore location. See the &quot;Interactive Mode&quot; section of <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1) to learn how to operate the <b>--patch</b> mode.</p>
<p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident).</p>
<p><b>--inter-hunk-context=</b><i>&lt;n&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>-W</b>, <b>--worktree</b>, <b>-S</b>, <b>--staged</b></p>
<p>Specify the restore location. If neither option is specified, by default the working tree is restored. Specifying <b>--staged</b> will only restore the index. Specifying both restores both.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet, suppress feedback messages. Implies <b>--no-progress</b>.</p>
<p><b>--progress</b>, <b>--no-progress</b></p>
<p>Progress status is reported on the standard error stream by default when it is attached to a terminal, unless <b>--quiet</b> is specified. This flag enables progress reporting even if not attached to a terminal, regardless of <b>--quiet</b>.</p>
<p><b>--ours</b>, <b>--theirs</b></p>
<p>When restoring files in the working tree from the index, use stage #2 (<b>ours</b>) or #3 (<b>theirs</b>) for unmerged paths. This option cannot be used when checking out paths from a tree-ish (i.e. with the <b>--source</b> option).</p><p>Note that during <b>git</b> <b>rebase</b> and <b>git</b> <b>pull</b> <b>--rebase</b>, <b>ours</b> and <b>theirs</b> may appear swapped. See the explanation of the same options in <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1) for details.</p> <p><b>-m</b>, <b>--merge</b></p>
<p>When restoring files on the working tree from the index, recreate the conflicted merge in the unmerged paths. This option cannot be used when checking out paths from a tree-ish (i.e. with the <b>--source</b> option).</p>
<p><b>--conflict=</b><i>&lt;style&gt;</i></p>
<p>The same as <b>--merge</b> option above, but changes the way the conflicting hunks are presented, overriding the <b>merge.conflictStyle</b> configuration variable. Possible values are <b>merge</b> (default), <b>diff3</b>, and <b>zdiff3</b>.</p>
<p><b>--ignore-unmerged</b></p>
<p>When restoring files on the working tree from the index, do not abort the operation if there are unmerged entries and neither <b>--ours</b>, <b>--theirs</b>, <b>--merge</b> or <b>--conflict</b> is specified. Unmerged paths on the working tree are left alone.</p>
<p><b>--ignore-skip-worktree-bits</b></p>
<p>In sparse checkout mode, the default is to only update entries matched by <i>&lt;pathspec&gt;</i> and sparse patterns in <b>$GIT_DIR/info/sparse-checkout</b>. This option ignores the sparse patterns and unconditionally restores any files in <i>&lt;pathspec&gt;</i>.</p>
<p><b>--recurse-submodules</b>, <b>--no-recurse-submodules</b></p>
<p>If <i>&lt;pathspec&gt;</i> names an active submodule and the restore location includes the working tree, the submodule will only be updated if this option is given, in which case its working tree will be restored to the commit recorded in the superproject, and any local modifications overwritten. If nothing (or <b>--no-recurse-submodules</b>) is used, submodules working trees will not be updated. Just like <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1), this will detach <b>HEAD</b> of the submodule.</p>
<p><b>--overlay</b>, <b>--no-overlay</b></p>
<p>In overlay mode, never remove files when restoring. In no-overlay mode, remove tracked files that do not appear in the <i>&lt;tree&gt;</i> of <b>--source=</b><i>&lt;tree&gt;</i>, to make them match <i>&lt;tree&gt;</i> exactly. The default is no-overlay mode.</p>
<p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>Pathspec is passed in <i>&lt;file&gt;</i> instead of commandline args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by <i>LF</i> or <i>CR</i>/<i>LF</i>. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p>
<p><b>--pathspec-file-nul</b></p>
<p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with <i>NUL</i> character and all other characters are taken literally (including newlines and quotes).</p>
<p><b>--</b></p>
<p>Do not interpret any more arguments as options.</p>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>Limits the paths affected by the operation.</p><p>For more details, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>EXAMPLES</h2>
<p>The following sequence switches to the <b>master</b> branch, reverts the <b>Makefile</b> to two revisions back, deletes <b>hello.c</b> by mistake, and gets it back from the index.</p>
 <pre>$ git switch master
$ git restore --source master~2 Makefile  <b>(1)</b>
$ rm -f hello.c
$ git restore hello.c                     <b>(2)</b></pre> 
<table> <tr> <td style="text-align: right;"><b>1.</b></td> <td>take a file out of another commit</td> </tr> <tr> <td style="text-align: right;"><b>2.</b></td> <td>restore <b>hello.c</b> from the index</td> </tr>
</table>
<p>If you want to restore <i>all</i> C source files to match the version in the index, you can say</p>
 <pre>$ git restore '*.c'</pre> 
<p>Note the quotes around <b>*.c</b>. The file <b>hello.c</b> will also be restored, even though it is no longer in the working tree, because the file globbing is used to match entries in the index (not in the working tree by the shell).</p>
<p>To restore all files in the current directory</p>
 <pre>$ git restore .</pre> 
<p>or to restore all working tree files with <i>top</i> pathspec magic (see <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7))</p>
 <pre>$ git restore :/</pre> 
<p>To restore a file in the index to match the version in <b>HEAD</b> (this is the same as using <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1))</p>
 <pre>$ git restore --staged hello.c</pre> 
<p>or you can restore both the index and the working tree (this is the same as using <b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1))</p>
 <pre>$ git restore --source=HEAD --staged --worktree hello.c</pre> 
<p>or the short form which is more practical but less readable:</p>
 <pre>$ git restore -s@ -SW hello.c</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-checkout/">git-checkout</a></b>(1), <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

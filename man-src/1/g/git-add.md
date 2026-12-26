---

title: "git-add(1)"
name: "git-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-add/"
description: "git-add – Add file contents to the index"
---

<p>git-add – Add file contents to the index</p> <h2>SYNOPSIS</h2>
<pre><code>git add [--verbose | -v] [--dry-run | -n] [--force | -f] [--interactive | -i] [--patch | -p]
        [--edit | -e] [--[no-]all | -A | --[no-]ignore-removal | [--update | -u]] [--sparse]
        [--intent-to-add | -N] [--refresh] [--ignore-errors] [--ignore-missing] [--renormalize]
        [--chmod=(+|-)x] [--pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]]
        [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Add contents of new or changed files to the index. The &quot;index&quot; (also known as the &quot;staging area&quot;) is what you use to prepare the contents of the next commit.</p>
<p>When you run <b>git</b> <b>commit</b> without any other arguments, it will only commit staged changes. For example, if you’ve edited <b>file.c</b> and want to commit your changes to that file, you can run:</p>
 <pre>git add file.c
git commit</pre> <p>You can also add only part of your changes to a file with <b>git</b> <b>add</b> <b>-p</b>.</p>
<p>This command can be performed multiple times before a commit. It only adds the content of the specified file(s) at the time the add command is run; if you want subsequent changes included in the next commit, then you must run <b>git</b> <b>add</b> again to add the new content to the index.</p>
<p>The <b>git</b> <b>status</b> command can be used to obtain a summary of which files have changes that are staged for the next commit.</p>
<p>The <b>git</b> <b>add</b> command will not add ignored files by default. You can use the <b>--force</b> option to add ignored files. If you specify the exact filename of an ignored file, <b>git</b> <b>add</b> will fail with a list of ignored files. Otherwise it will silently ignore the file.</p>
<p>Please see <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for alternative ways to add content to a commit.</p> <h2>OPTIONS</h2>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>Files to add content from. Fileglobs (e.g. <b>*.c</b>) can be given to add all matching files. Also a leading directory name (e.g. <b>dir</b> to add <b>dir/file1</b> and <b>dir/file2</b>) can be given to update the index to match the current state of the directory as a whole (e.g. specifying <b>dir</b> will record not just a file <b>dir/file1</b> modified in the working tree, a file <b>dir/file2</b> added to the working tree, but also a file <b>dir/file3</b> removed from the working tree). Note that older versions of Git used to ignore removed files; use <b>--no-all</b> option if you want to add modified or new files but ignore removed ones.</p><p>For more details about the <i>&lt;pathspec&gt;</i> syntax, see the <i>pathspec</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <p><b>-n</b>, <b>--dry-run</b></p>
<p>Don’t actually add the file(s), just show if they exist and/or will be ignored.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Allow adding otherwise ignored files. The option is also used when <b>submodule.</b><i>&lt;name&gt;</i><b>.ignore=all</b> is set, but you want to stage an update of the submodule. The <b>path</b> to the submodule must be explicitly specified.</p>
<p><b>--sparse</b></p>
<p>Allow updating index entries outside of the sparse-checkout cone. Normally, <b>git</b> <b>add</b> refuses to update index entries whose paths do not fit within the sparse-checkout cone, since those files might be removed from the working tree without warning. See <b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1) for more details.</p>
<p><b>-i</b>, <b>--interactive</b></p>
<p>Add modified contents in the working tree interactively to the index. Optional path arguments may be supplied to limit operation to a subset of the working tree. See “Interactive mode” for details.</p>
<p><b>-p</b>, <b>--patch</b></p>
<p>Interactively choose hunks of patch between the index and the work tree and add them to the index. This gives the user a chance to review the difference before adding modified contents to the index.</p><p>This effectively runs <b>add</b> <b>--interactive</b>, but bypasses the initial command menu and directly jumps to the <b>patch</b> subcommand. See “Interactive mode” for details.</p> <p><b>-U</b><i>&lt;n&gt;</i>, <b>--unified=</b><i>&lt;n&gt;</i></p>
<p>Generate diffs with <i>&lt;n&gt;</i> lines of context. The number of context lines defaults to <b>diff.context</b> or 3 if the configuration variable is unset. (<b>-U</b> without <i>&lt;n&gt;</i> is silently accepted as a synonym for <b>-p</b> due to a historical accident).</p>
<p><b>--inter-hunk-context=</b><i>&lt;n&gt;</i></p>
<p>Show the context between diff hunks, up to the specified <i>&lt;number&gt;</i> of lines, thereby fusing hunks that are close to each other. Defaults to <b>diff.interHunkContext</b> or 0 if the config option is unset.</p>
<p><b>-e</b>, <b>--edit</b></p>
<p>Open the diff vs. the index in an editor and let the user edit it. After the editor was closed, adjust the hunk headers and apply the patch to the index.</p><p>The intent of this option is to pick and choose lines of the patch to apply, or even to modify the contents of lines to be staged. This can be quicker and more flexible than using the interactive hunk selector. However, it is easy to confuse oneself and create a patch that does not apply to the index. See EDITING PATCHES below.</p> <p><b>-u</b>, <b>--update</b></p>
<p>Update the index just where it already has an entry matching <i>&lt;pathspec&gt;</i>. This removes as well as modifies index entries to match the working tree, but adds no new files.</p><p>If no <i>&lt;pathspec&gt;</i> is given when <b>-u</b> option is used, all tracked files in the entire working tree are updated (old versions of Git used to limit the update to the current directory and its subdirectories).</p> <p><b>-A</b>, <b>--all</b>, <b>--no-ignore-removal</b></p>
<p>Update the index not only where the working tree has a file matching <i>&lt;pathspec&gt;</i> but also where the index already has an entry. This adds, modifies, and removes index entries to match the working tree.</p><p>If no <i>&lt;pathspec&gt;</i> is given when <b>-A</b> option is used, all files in the entire working tree are updated (old versions of Git used to limit the update to the current directory and its subdirectories).</p> <p><b>--no-all</b>, <b>--ignore-removal</b></p>
<p>Update the index by adding new files that are unknown to the index and files modified in the working tree, but ignore files that have been removed from the working tree. This option is a no-op when no <i>&lt;pathspec&gt;</i> is used.</p><p>This option is primarily to help users who are used to older versions of Git, whose <b>git</b> <b>add</b> <i>&lt;pathspec&gt;</i>... was a synonym for <b>git</b> <b>add</b> <b>--no-all</b> <i>&lt;pathspec&gt;</i>..., i.e. ignored removed files.</p> <p><b>-N</b>, <b>--intent-to-add</b></p>
<p>Record only the fact that the path will be added later. An entry for the path is placed in the index with no content. This is useful for, among other things, showing the unstaged content of such files with <b>git</b> <b>diff</b> and committing them with <b>git</b> <b>commit</b> <b>-a</b>.</p>
<p><b>--refresh</b></p>
<p>Don’t add the file(s), but only refresh their stat() information in the index.</p>
<p><b>--ignore-errors</b></p>
<p>If some files could not be added because of errors indexing them, do not abort the operation, but continue adding the others. The command shall still exit with non-zero status. The configuration variable <b>add.ignoreErrors</b> can be set to true to make this the default behaviour.</p>
<p><b>--ignore-missing</b></p>
<p>This option can only be used together with <b>--dry-run</b>. By using this option the user can check if any of the given files would be ignored, no matter if they are already present in the work tree or not.</p>
<p><b>--no-warn-embedded-repo</b></p>
<p>By default, <b>git</b> <b>add</b> will warn when adding an embedded repository to the index without using <b>git</b> <b>submodule</b> <b>add</b> to create an entry in <b>.gitmodules</b>. This option will suppress the warning (e.g., if you are manually performing operations on submodules).</p>
<p><b>--renormalize</b></p>
<p>Apply the &quot;clean&quot; process freshly to all tracked files to forcibly add them again to the index. This is useful after changing <b>core.autocrlf</b> configuration or the <b>text</b> attribute in order to correct files added with wrong <i>CRLF/LF</i> line endings. This option implies <b>-u</b>. Lone CR characters are untouched, thus while a <i>CRLF</i> cleans to <i>LF</i>, a <i>CRCRLF</i> sequence is only partially cleaned to <i>CRLF</i>.</p>
<p><b>--chmod=</b>(<b>+</b>|<b>-</b>)<b>x</b></p>
<p>Override the executable bit of the added files. The executable bit is only changed in the index, the files on disk are left unchanged.</p>
<p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>Pathspec is passed in <i>&lt;file&gt;</i> instead of commandline args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by <i>LF</i> or <i>CR/LF</i>. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p>
<p><b>--pathspec-file-nul</b></p>
<p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with <i>NUL</i> character and all other characters are taken literally (including newlines and quotes).</p>
<p><b>--</b></p>
<p>This option can be used to separate command-line options from the list of files, (useful when filenames might be mistaken for command-line options).</p> <h2>EXAMPLES</h2>
<p>•Adds content from all <b>*.txt</b> files under <b>Documentation</b> directory and its subdirectories:</p> <pre>$ git add Documentation/\*.txt</pre> <p>Note that the asterisk <b>*</b> is quoted from the shell in this example; this lets the command include the files from subdirectories of <b>Documentation/</b> directory.</p> 
<p>•Considers adding content from all <b>git-*.sh</b> scripts:</p> <pre>$ git add git-*.sh</pre> <p>Because this example lets the shell expand the asterisk (i.e. you are listing the files explicitly), it does not consider <b>subdir/git-foo.sh</b>.</p> <h2>INTERACTIVE MODE</h2>
<p>When the command enters the interactive mode, it shows the output of the <i>status</i> subcommand, and then goes into its interactive command loop.</p>
<p>The command loop shows the list of subcommands available, and gives a prompt &quot;What now&gt; &quot;. In general, when the prompt ends with a single <i>&gt;</i>, you can pick only one of the choices given and type return, like this:</p>
 <pre>    *** Commands ***
      1: status       2: update       3: revert       4: add untracked
      5: patch        6: diff         7: quit         8: help
    What now&gt; 1</pre> 
<p>You also could say <b>s</b> or <b>sta</b> or <b>status</b> above as long as the choice is unique.</p>
<p>The main command loop has 6 subcommands (plus help and quit).</p>
<p>status</p>
<p>This shows the change between <b>HEAD</b> and index (i.e. what will be committed if you say <b>git</b> <b>commit</b>), and between index and working tree files (i.e. what you could stage further before <b>git</b> <b>commit</b> using <b>git</b> <b>add</b>) for each path. A sample output looks like this:</p> <pre>              staged     unstaged path
     1:       binary      nothing foo.png
     2:     +403/-35        +1/-1 add-interactive.c</pre> <p>It shows that <b>foo.png</b> has differences from <b>HEAD</b> (but that is binary so line count cannot be shown) and there is no difference between indexed copy and the working tree version (if the working tree version were also different, <i>binary</i> would have been shown in place of <i>nothing</i>). The other file, <b>add-interactive.c</b>, has 403 lines added and 35 lines deleted if you commit what is in the index, but working tree file has further modifications (one addition and one deletion).</p> <p>update</p>
<p>This shows the status information and issues an &quot;Update&gt;&gt;&quot; prompt. When the prompt ends with double <i>&gt;&gt;</i>, you can make more than one selection, concatenated with whitespace or comma. Also you can say ranges. E.g. &quot;2-5 7,9&quot; to choose 2,3,4,5,7,9 from the list. If the second number in a range is omitted, all remaining patches are taken. E.g. &quot;7-&quot; to choose 7,8,9 from the list. You can say <i>*</i> to choose everything.</p><p>What you chose are then highlighted with <i>*</i>, like this:</p>
 <pre>           staged     unstaged path
  1:       binary      nothing foo.png
* 2:     +403/-35        +1/-1 add-interactive.c</pre> <p>To remove selection, prefix the input with <b>-</b> like this:</p>
 <pre>Update&gt;&gt; -2</pre> <p>After making the selection, answer with an empty line to stage the contents of working tree files for selected paths in the index.</p> <p>revert</p>
<p>This has a very similar UI to <i>update</i>, and the staged information for selected paths are reverted to that of the HEAD version. Reverting new paths makes them untracked.</p>
<p>add untracked</p>
<p>This has a very similar UI to <i>update</i> and <i>revert</i>, and lets you add untracked paths to the index.</p>
<p>patch</p>
<p>This lets you choose one path out of a <i>status</i> like selection. After choosing the path, it presents the diff between the index and the working tree file and asks you if you want to stage the change of each hunk. You can select one of the following options and type return:</p> <pre>y - stage this hunk
n - do not stage this hunk
q - quit; do not stage this hunk or any of the remaining ones
a - stage this hunk and all later hunks in the file
d - do not stage this hunk or any of the later hunks in the file
g - select a hunk to go to
/ - search for a hunk matching the given regex
j - go to the next undecided hunk, roll over at the bottom
J - go to the next hunk, roll over at the bottom
k - go to the previous undecided hunk, roll over at the top
K - go to the previous hunk, roll over at the top
s - split the current hunk into smaller hunks
e - manually edit the current hunk
p - print the current hunk
P - print the current hunk using the pager
? - print help</pre> <p>After deciding the fate for all hunks, if there is any hunk that was chosen, the index is updated with the selected hunks.</p>
<p>You can omit having to type return here, by setting the configuration variable <b>interactive.singleKey</b> to <b>true</b>.</p> <p>diff</p>
<p>This lets you review what will be committed (i.e. between <b>HEAD</b> and index).</p> <h2>EDITING PATCHES</h2>
<p>Invoking <b>git</b> <b>add</b> <b>-e</b> or selecting <b>e</b> from the interactive hunk selector will open a patch in your editor; after the editor exits, the result is applied to the index. You are free to make arbitrary changes to the patch, but note that some changes may have confusing results, or even result in a patch that cannot be applied. If you want to abort the operation entirely (i.e., stage nothing new in the index), simply delete all lines of the patch. The list below describes some common things you may see in a patch, and which editing operations make sense on them.</p>
<p>added content</p>
<p>Added content is represented by lines beginning with &quot;+&quot;. You can prevent staging any addition lines by deleting them.</p>
<p>removed content</p>
<p>Removed content is represented by lines beginning with &quot;-&quot;. You can prevent staging their removal by converting the &quot;-&quot; to a &quot; &quot; (space).</p>
<p>modified content</p>
<p>Modified content is represented by &quot;-&quot; lines (removing the old content) followed by &quot;+&quot; lines (adding the replacement content). You can prevent staging the modification by converting &quot;-&quot; lines to &quot; &quot;, and removing &quot;+&quot; lines. Beware that modifying only half of the pair is likely to introduce confusing changes to the index.</p>
<p>There are also more complex operations that can be performed. But beware that because the patch is applied only to the index and not the working tree, the working tree will appear to &quot;undo&quot; the change in the index. For example, introducing a new line into the index that is in neither the <b>HEAD</b> nor the working tree will stage the new line for commit, but the line will appear to be reverted in the working tree.</p>
<p>Avoid using these constructs, or do so with extreme caution.</p>
<p>removing untouched content</p>
<p>Content which does not differ between the index and working tree may be shown on context lines, beginning with a &quot; &quot; (space). You can stage context lines for removal by converting the space to a &quot;-&quot;. The resulting working tree file will appear to re-add the content.</p>
<p>modifying existing content</p>
<p>One can also modify context lines by staging them for removal (by converting &quot; &quot; to &quot;-&quot;) and adding a &quot;+&quot; line with the new content. Similarly, one can modify &quot;+&quot; lines for existing additions or modifications. In all cases, the new modification will appear reverted in the working tree.</p>
<p>new content</p>
<p>You may also add new content that does not exist in the patch; simply add new lines, each starting with &quot;+&quot;. The addition will appear reverted in the working tree.</p>
<p>There are also several operations which should be avoided entirely, as they will make the patch impossible to apply:</p>

<p>•adding context (&quot; &quot;) or removal (&quot;-&quot;) lines</p>

<p>•deleting context or removal lines</p>

<p>•modifying the contents of context or removal lines</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>add.ignoreErrors</b>, <b>add.ignore-errors</b> (deprecated)</p>
<p>Tells <b>git</b> <b>add</b> to continue adding files when some files cannot be added due to indexing errors. Equivalent to the <b>--ignore-errors</b> option. <b>add.ignore-errors</b> is deprecated, as it does not follow the usual naming convention for configuration variables.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) <b><a href="/docs/linux/man/1-git-rm/">git-rm</a></b>(1) <b><a href="/docs/linux/man/1-git-reset/">git-reset</a></b>(1) <b><a href="/docs/linux/man/1-git-mv/">git-mv</a></b>(1) <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

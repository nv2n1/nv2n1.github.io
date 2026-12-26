---

title: "git-rm(1)"
name: "git-rm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-rm/"
description: "git-rm – Remove files from the working tree and from the index"
---

<p>git-rm – Remove files from the working tree and from the index</p> <h2>SYNOPSIS</h2>
<pre><code>git rm [-f | --force] [-n] [-r] [--cached] [--ignore-unmatch]
       [--quiet] [--pathspec-from-file=&lt;file&gt; [--pathspec-file-nul]]
       [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Remove files matching pathspec from the index, or from the working tree and the index. <b>git</b> <b>rm</b> will not remove a file from just your working directory. (There is no option to remove a file only from the working tree and yet keep it in the index; use <b>/bin/rm</b> if you want to do that.) The files being removed have to be identical to the tip of the branch, and no updates to their contents can be staged in the index, though that default behavior can be overridden with the <b>-f</b> option. When <b>--cached</b> is given, the staged content has to match either the tip of the branch or the file on disk, allowing the file to be removed from just the index. When sparse-checkouts are in use (see <b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1)), <b>git</b> <b>rm</b> will only remove paths within the sparse-checkout patterns.</p> <h2>OPTIONS</h2>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>Files to remove. A leading directory name (e.g. <b>dir</b> to remove <b>dir/file1</b> and <b>dir/file2</b>) can be given to remove all files in the directory, and recursively all sub-directories, but this requires the <b>-r</b> option to be explicitly given.</p><p>The command removes only the paths that are known to Git.</p>
<p>File globbing matches across directory boundaries. Thus, given two directories <b>d</b> and <b>d2</b>, there is a difference between using <b>git</b> <b>rm</b> 'd*' and <b>git</b> <b>rm</b> 'd/*', as the former will also remove all of directory <b>d2</b>.</p>
<p>For more details, see the <i>&lt;pathspec&gt;</i> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <p><b>-f</b>, <b>--force</b></p>
<p>Override the up-to-date check.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Don’t actually remove any file(s). Instead, just show if they exist in the index and would otherwise be removed by the command.</p>
<p><b>-r</b></p>
<p>Allow recursive removal when a leading directory name is given.</p>
<p><b>--</b></p>
<p>This option can be used to separate command-line options from the list of files, (useful when filenames might be mistaken for command-line options).</p>
<p><b>--cached</b></p>
<p>Use this option to unstage and remove paths only from the index. Working tree files, whether modified or not, will be left alone.</p>
<p><b>--ignore-unmatch</b></p>
<p>Exit with a zero status even if no files matched.</p>
<p><b>--sparse</b></p>
<p>Allow updating index entries outside of the sparse-checkout cone. Normally, <b>git</b> <b>rm</b> refuses to update index entries whose paths do not fit within the sparse-checkout cone. See <b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1) for more.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p><b>git</b> <b>rm</b> normally outputs one line (in the form of an <b>rm</b> command) for each file removed. This option suppresses that output.</p>
<p><b>--pathspec-from-file=</b><i>&lt;file&gt;</i></p>
<p>Pathspec is passed in <i>&lt;file&gt;</i> instead of args. If <i>&lt;file&gt;</i> is exactly <b>-</b> then standard input is used. Pathspec elements are separated by <i>LF</i> or <i>CR</i>/<i>LF</i>. Pathspec elements can be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). See also <b>--pathspec-file-nul</b> and global <b>--literal-pathspecs</b>.</p>
<p><b>--pathspec-file-nul</b></p>
<p>Only meaningful with <b>--pathspec-from-file</b>. Pathspec elements are separated with <i>NUL</i> character and all other characters are taken literally (including newlines and quotes).</p> <h2>REMOVING FILES THAT HAVE DISAPPEARED FROM THE FILESYSTEM</h2>
<p>There is no option for <b>git</b> <b>rm</b> to remove from the index only the paths that have disappeared from the filesystem. However, depending on the use case, there are several ways that can be done.</p> <h3>Using “git commit -a”</h3>
<p>If you intend that your next commit should record all modifications of tracked files in the working tree and record all removals of files that have been removed from the working tree with <b>rm</b> (as opposed to <b>git</b> <b>rm</b>), use <b>git</b> <b>commit</b> <b>-a</b>, as it will automatically notice and record all removals. You can also have a similar effect without committing by using <b>git</b> <b>add</b> <b>-u</b>.</p> <h3>Using “git add -A”</h3>
<p>When accepting a new code drop for a vendor branch, you probably want to record both the removal of paths and additions of new paths as well as modifications of existing paths.</p>
<p>Typically you would first remove all tracked files from the working tree using this command:</p>
 <pre>git ls-files -z | xargs -0 rm -f</pre> 
<p>and then untar the new code in the working tree. Alternately you could <i>rsync</i> the changes into the working tree.</p>
<p>After that, the easiest way to record all removals, additions, and modifications in the working tree is:</p>
 <pre>git add -A</pre> 
<p>See <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1).</p> <h3>Other ways</h3>
<p>If all you really want to do is to remove from the index the files that are no longer present in the working tree (perhaps because your working tree is dirty so that you cannot use <b>git</b> <b>commit</b> <b>-a</b>), use the following command:</p>
 <pre>git diff --name-only --diff-filter=D -z | xargs -0 git rm --cached</pre>  <h2>SUBMODULES</h2>
<p>Only submodules using a gitfile (which means they were cloned with a Git version 1.7.8 or newer) will be removed from the work tree, as their repository lives inside the <b>.git</b> directory of the superproject. If a submodule (or one of those nested inside it) still uses a <b>.git</b> directory, <b>git</b> <b>rm</b> moves the submodules git directory into the superprojects git directory to protect the submodule’s history. If it exists the <b>submodule.</b><i>&lt;name&gt;</i> section in the <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5) file will also be removed and that file will be staged (unless <b>--cached</b> or <b>-n</b> are used).</p>
<p>A submodule is considered up to date when the <b>HEAD</b> is the same as recorded in the index, no tracked files are modified and no untracked files that aren’t ignored are present in the submodule’s work tree. Ignored files are deemed expendable and won’t stop a submodule’s work tree from being removed.</p>
<p>If you only want to remove the local checkout of a submodule from your work tree without committing the removal, use <b><a href="/docs/linux/man/1-git-submodule/">git-submodule</a></b>(1) <b>deinit</b> instead. Also see <b><a href="/docs/linux/man/7-gitsubmodules/">gitsubmodules</a></b>(7) for details on submodule removal.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>rm</b> <b>Documentation/\*.txt</b></p>
<p>Removes all <b>*.txt</b> files from the index that are under the <b>Documentation</b> directory and any of its subdirectories.</p><p>Note that the asterisk <b>*</b> is quoted from the shell in this example; this lets Git, and not the shell, expand the pathnames of files and subdirectories under the <b>Documentation/</b> directory.</p> <p><b>git</b> <b>rm</b> <b>-f</b> <b>git-*.sh</b></p>
<p>Because this example lets the shell expand the asterisk (i.e. you are listing the files explicitly), it does not remove <b>subdir/git-foo.sh</b>.</p> <h2>BUGS</h2>
<p>Each time a superproject update removes a populated submodule (e.g. when switching between commits before and after the removal) a stale submodule checkout will remain in the old location. Removing the old directory is only safe when it uses a gitfile, as otherwise the history of the submodule will be deleted too. This step will be obsolete when recursive submodule update has been implemented.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

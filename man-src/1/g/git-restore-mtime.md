---

title: "git-restore-mtime(1)"
name: "git-restore-mtime"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-restore-mtime/"
description: "git-restore-mtime – Restore original modification time of files based on the date of the most recent commit that modified them"
---

<p>git-restore-mtime – Restore original modification time of files based on the date of the most recent commit that modified them</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>git-restore-mtime</b></dt> 
<dd>[<b>-h</b>] [<b>--quiet</b>|<b>--verbose</b>] <br/> [<b>-C</b> <i>DIRECTORY</i>] [<b>--work-tree</b> <i>WORKDIR</i>] [<b>--git-dir</b> <i>GITDIR</i>] <br/> [<b>--force</b>] [<b>--merge</b>] [<b>--first-parent</b>] [<b>--skip-missing</b>] <br/> [<b>--no-directories</b>] [<b>--test</b>] [<b>--commit-time</b>] [<b>--oldest-time</b>] <br/> [<b>--skip-older-than</b> <i>SECONDS</i>] [<b>--unique-times</b>] [<b>--version</b>] <br/> [<i>PATHSPEC</i> [<i>PATHSPEC</i>...]]</dd>
</dl><h2>DESCRIPTION</h2>
<p>Change the modification time (mtime) of files in the work tree based on the date of the most recent commit that modified the file, as an attempt to restore the original modification time. Useful when generating release tarballs.</p>
<p>Ignore untracked files and uncommitted deletions, additions and renames, and by default modifications too.</p> <h2>OPTIONS</h2> <h3>Positional arguments:</h3>
<dl> 
<dt><i>PATHSPEC</i></dt> 
<dd>Only modify paths matching <i>PATHSPEC</i>, relative to current directory. By default, update all but untracked files and submodules.</dd>
</dl> <h3>Optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>--quiet</b>,<b>-q</b></dt> 
<dd>Suppress informative messages and summary statistics.</dd> 
<dt><b>--verbose</b>,<b>-v</b></dt> 
<dd>Print additional information for each processed file. Specify twice to further increase verbosity.</dd> 
<dt><b>-C </b><i>DIRECTORY, </i><b>--cwd </b><i>DIRECTORY</i></dt> 
<dd>Run as if <b>restore-mtime</b> was started in directory <i>DIRECTORY</i>. This affects how <b>--work-tree</b>, <b>--git-dir</b> and <i>PATHSPEC</i> arguments are handled. See <b><a href="/docs/linux/man/1-git/">git</a></b>(1) for more information.</dd> 
<dt><b>--git-dir </b><i>GITDIR</i></dt> 
<dd>Path to the git repository, by default auto-discovered by searching the current directory and its parents for a <i>.git/</i> subdirectory.</dd> 
<dt><b>--work-tree </b><i>WORKDIR</i></dt> 
<dd>Path to the work tree root, by default the parent of <i>GITDIR</i> if it's automatically discovered, or the current directory if <i>GITDIR</i> is set.</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Force updating files with uncommitted modifications. Untracked files and uncommitted deletions, renames and additions are always ignored.</dd> 
<dt><b>--merge</b>, <b>-m</b></dt> 
<dd>Include merge commits. Leads to more recent times and more files per commit, thus with the same time, which may or may not be what you want. Including merge commits may lead to fewer commits being evaluated as files are found sooner, which can improve performance, sometimes substantially. But as merge commits are usually huge, processing them may also take longer. By default, merge commits are only used for files missing from regular commits.</dd> 
<dt><b>--first-parent</b></dt> 
<dd>Consider only the first parent, the &quot;main branch&quot;, when evaluating merge commits. Only effective when merge commits are processed, either when <b>--merge</b> is used or when finding missing files after the first regular log search. See <b>--skip-missing</b>.</dd> 
<dt><b>--skip-missing</b>, <b>-s</b></dt> 
<dd>Do not try to find missing files. If merge commits were not evaluated with <b>--merge</b> and some files were not found in regular commits, by default <b>restore-mtime</b> searches for these files again in the merge commits. This option disables this retry, so files found only in merge commits will not have their timestamp updated.</dd> 
<dt><b>--no-directories</b>, <b>-D</b></dt> 
<dd>Do not update directory timestamps. By default, use the time of its most recently created, renamed or deleted file. Note that just modifying a file will NOT update its directory time.</dd> 
<dt><b>--test</b>, <b>-t</b></dt> 
<dd>Test run: do not actually update any file timestamp.</dd> 
<dt><b>--commit-time</b>, <b>-c</b></dt> 
<dd>Use commit time instead of author time.</dd> 
<dt><b>--oldest-time</b>, <b>-o</b></dt> 
<dd>Update times based on the oldest, instead of the most recent commit of a file. This reverses the order in which the git log is processed to emulate a file &quot;creation&quot; date. Note this will be inaccurate for files deleted and re-created at later dates.</dd> 
<dt><b>--skip-older-than </b><i>SECONDS</i></dt> 
<dd>Ignore files that are currently older than <i>SECONDS</i>. Useful in workflows that assume such files already have a correct timestamp, as it may improve performance by processing fewer files.</dd> 
<dt><b>--skip-older-than-commit</b>, <b>-N</b></dt> 
<dd>Ignore files older than the timestamp it would be updated to. Such files may be considered &quot;original&quot;, likely in the author's repository.</dd> 
<dt><b>--unique-times</b></dt> 
<dd>Set the microseconds to a unique value per commit. Allows telling apart changes that would otherwise have identical timestamps, as git's time accuracy is in seconds.</dd> 
<dt><b>--version</b>, <b>-V</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>Renames are poorly handled: it always changes the timestamps of files, even if no content was modified. <br/> Directory timestamps are also limited to being modified only when files are added (created) or deleted in them. <br/> In very large repositories, after running <b>restore-mtime</b> to modify the timestamp of several files, further git operations may emit the error: <br/> <b>  fatal: mmap failed: Cannot allocate memory.</b> <br/> This is harmless, and can be fixed by running <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1), <b><a href="/docs/linux/man/1-git-ls-files/">git-ls-files</a></b>(1), <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) <br/> <b>https://github.com/MestreLion/git-tools</b></p> <h2>AUTHOR</h2>
<p>Rodrigo Silva (MestreLion) linux@rodrigosilva.com</p>

---

title: "git-ls-files(1)"
name: "git-ls-files"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ls-files/"
description: "git-ls-files – Show information about files in the index and the working tree"
---

<p>git-ls-files – Show information about files in the index and the working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git ls-files [-z] [-t] [-v] [-f]
                [-c|--cached] [-d|--deleted] [-o|--others] [-i|--ignored]
                [-s|--stage] [-u|--unmerged] [-k|--killed] [-m|--modified]
                [--resolve-undo]
                [--directory [--no-empty-directory]] [--eol]
                [--deduplicate]
                [-x &lt;pattern&gt;|--exclude=&lt;pattern&gt;]
                [-X &lt;file&gt;|--exclude-from=&lt;file&gt;]
                [--exclude-per-directory=&lt;file&gt;]
                [--exclude-standard]
                [--error-unmatch] [--with-tree=&lt;tree-ish&gt;]
                [--full-name] [--recurse-submodules]
                [--abbrev[=&lt;n&gt;]] [--format=&lt;format&gt;] [--] [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command merges the file listing in the index with the actual working directory list, and shows different combinations of the two.</p>
<p>Several flags can be used to determine which files are shown, and each file may be printed multiple times if there are multiple entries in the index or if multiple statuses are applicable for the relevant file selection options.</p> <h2>OPTIONS</h2>
<p>-c, --cached</p>
<p>Show all files cached in Git’s index, i.e. all tracked files. (This is the default if no -c/-s/-d/-o/-u/-k/-m/--resolve-undo options are specified.)</p>
<p>-d, --deleted</p>
<p>Show files with an unstaged deletion</p>
<p>-m, --modified</p>
<p>Show files with an unstaged modification (note that an unstaged deletion also counts as an unstaged modification)</p>
<p>-o, --others</p>
<p>Show other (i.e. untracked) files in the output</p>
<p>-i, --ignored</p>
<p>Show only ignored files in the output. Must be used with either an explicit <i>-c</i> or <i>-o</i>. When showing files in the index (i.e. when used with <i>-c</i>), print only those files matching an exclude pattern. When showing &quot;other&quot; files (i.e. when used with <i>-o</i>), show only those matched by an exclude pattern. Standard ignore rules are not automatically activated; therefore, at least one of the <b>--exclude*</b> options is required.</p>
<p>-s, --stage</p>
<p>Show staged contents' mode bits, object name and stage number in the output.</p>
<p>--directory</p>
<p>If a whole directory is classified as &quot;other&quot;, show just its name (with a trailing slash) and not its whole contents. Has no effect without -o/--others.</p>
<p>--no-empty-directory</p>
<p>Do not list empty directories. Has no effect without --directory.</p>
<p>-u, --unmerged</p>
<p>Show information about unmerged files in the output, but do not show any other tracked files (forces --stage, overrides --cached).</p>
<p>-k, --killed</p>
<p>Show untracked files on the filesystem that need to be removed due to file/directory conflicts for tracked files to be able to be written to the filesystem.</p>
<p>--resolve-undo</p>
<p>Show files having resolve-undo information in the index together with their resolve-undo information. (resolve-undo information is what is used to implement &quot;git checkout -m $PATH&quot;, i.e. to recreate merge conflicts that were accidentally resolved)</p>
<p>-z</p>
<p>\0 line termination on output and do not quote filenames. See OUTPUT below for more information.</p>
<p>--deduplicate</p>
<p>When only filenames are shown, suppress duplicates that may come from having multiple stages during a merge, or giving <b>--deleted</b> and <b>--modified</b> option at the same time. When any of the <b>-t</b>, <b>--unmerged</b>, or <b>--stage</b> option is in use, this option has no effect.</p>
<p>-x &lt;pattern&gt;, --exclude=&lt;pattern&gt;</p>
<p>Skip untracked files matching pattern. Note that pattern is a shell wildcard pattern. See EXCLUDE PATTERNS below for more information.</p>
<p>-X &lt;file&gt;, --exclude-from=&lt;file&gt;</p>
<p>Read exclude patterns from &lt;file&gt;; 1 per line.</p>
<p>--exclude-per-directory=&lt;file&gt;</p>
<p>Read additional exclude patterns that apply only to the directory and its subdirectories in &lt;file&gt;. If you are trying to emulate the way Porcelain commands work, using the <b>--exclude-standard</b> option instead is easier and more thorough.</p>
<p>--exclude-standard</p>
<p>Add the standard Git exclusions: .git/info/exclude, .gitignore in each directory, and the user’s global exclusion file.</p>
<p>--error-unmatch</p>
<p>If any &lt;file&gt; does not appear in the index, treat this as an error (return 1).</p>
<p>--with-tree=&lt;tree-ish&gt;</p>
<p>When using --error-unmatch to expand the user supplied &lt;file&gt; (i.e. path pattern) arguments to paths, pretend that paths which were removed in the index since the named &lt;tree-ish&gt; are still present. Using this option with <b>-s</b> or <b>-u</b> options does not make any sense.</p>
<p>-t</p>
<p>Show status tags together with filenames. Note that for scripting purposes, <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) <b>--porcelain</b> and <b><a href="/docs/linux/man/1-git-diff-files/">git-diff-files</a></b>(1) <b>--name-status</b> are almost always superior alternatives; users should look at <b><a href="/docs/linux/man/1-git-status/">git-status</a></b>(1) <b>--short</b> or <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) <b>--name-status</b> for more user-friendly alternatives.</p><p>This option provides a reason for showing each filename, in the form of a status tag (which is followed by a space and then the filename). The status tags are all single characters from the following list:</p>
<p>H</p>
<p>tracked file that is not either unmerged or skip-worktree</p>
<p>S</p>
<p>tracked file that is skip-worktree</p>
<p>M</p>
<p>tracked file that is unmerged</p>
<p>R</p>
<p>tracked file with unstaged removal/deletion</p>
<p>C</p>
<p>tracked file with unstaged modification/change</p>
<p>K</p>
<p>untracked paths which are part of file/directory conflicts which prevent checking out tracked files</p>
<p>?</p>
<p>untracked file</p>
<p>U</p>
<p>file with resolve-undo information</p> <p>-v</p>
<p>Similar to <b>-t</b>, but use lowercase letters for files that are marked as <i>assume unchanged</i> (see <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)).</p>
<p>-f</p>
<p>Similar to <b>-t</b>, but use lowercase letters for files that are marked as <i>fsmonitor valid</i> (see <b><a href="/docs/linux/man/1-git-update-index/">git-update-index</a></b>(1)).</p>
<p>--full-name</p>
<p>When run from a subdirectory, the command usually outputs paths relative to the current directory. This option forces paths to be output relative to the project top directory.</p>
<p>--recurse-submodules</p>
<p>Recursively calls ls-files on each active submodule in the repository. Currently there is only support for the --cached and --stage modes.</p>
<p>--abbrev[=&lt;n&gt;]</p>
<p>Instead of showing the full 40-byte hexadecimal object lines, show the shortest prefix that is at least <i>&lt;n&gt;</i> hexdigits long that uniquely refers the object. Non default number of digits can be specified with --abbrev=&lt;n&gt;.</p>
<p>--debug</p>
<p>After each line that describes a file, add more data about its cache entry. This is intended to show as much information as possible for manual inspection; the exact format may change at any time.</p>
<p>--eol</p>
<p>Show &lt;eolinfo&gt; and &lt;eolattr&gt; of files. &lt;eolinfo&gt; is the file content identification used by Git when the &quot;text&quot; attribute is &quot;auto&quot; (or not set and core.autocrlf is not false). &lt;eolinfo&gt; is either &quot;-text&quot;, &quot;none&quot;, &quot;lf&quot;, &quot;crlf&quot;, &quot;mixed&quot; or &quot;&quot;.</p><p>&quot;&quot; means the file is not a regular file, it is not in the index or not accessible in the working tree.</p>
<p>&lt;eolattr&gt; is the attribute that is used when checking out or committing, it is either &quot;&quot;, &quot;-text&quot;, &quot;text&quot;, &quot;text=auto&quot;, &quot;text eol=lf&quot;, &quot;text eol=crlf&quot;. Since Git 2.10 &quot;text=auto eol=lf&quot; and &quot;text=auto eol=crlf&quot; are supported.</p>
<p>Both the &lt;eolinfo&gt; in the index (&quot;i/&lt;eolinfo&gt;&quot;) and in the working tree (&quot;w/&lt;eolinfo&gt;&quot;) are shown for regular files, followed by the (&quot;attr/&lt;eolattr&gt;&quot;).</p> <p>--sparse</p>
<p>If the index is sparse, show the sparse directories without expanding to the contained files. Sparse directories will be shown with a trailing slash, such as &quot;x/&quot; for a sparse directory &quot;x&quot;.</p>
<p>--format=&lt;format&gt;</p>
<p>A string that interpolates <b>%</b>(<b>fieldname</b>) from the result being shown. It also interpolates <b>%%</b> to <b>%</b>, and <b>%xXX</b> where <b>XX</b> are hex digits interpolates to character with hex code <b>XX</b>; for example <b>%x00</b> interpolates to <b>\0</b> (NUL), <b>%x09</b> to <b>\t</b> (TAB) and %x0a to <b>\n</b> (LF). --format cannot be combined with <b>-s</b>, <b>-o</b>, <b>-k</b>, <b>-t</b>, <b>--resolve-undo</b> and <b>--eol</b>.</p>
<p>--</p>
<p>Do not interpret any more arguments as options.</p>
<p>&lt;file&gt;</p>
<p>Files to show. If no files are given all files which match the other specified criteria are shown.</p> <h2>OUTPUT</h2>
<p><i>git ls-files</i> just outputs the filenames unless <b>--stage</b> is specified in which case it outputs:</p>
 <pre>[&lt;tag&gt; ]&lt;mode&gt; &lt;object&gt; &lt;stage&gt; &lt;file&gt;</pre> <p><i>git ls-files --eol</i> will show i/&lt;eolinfo&gt;&lt;SPACES&gt;w/&lt;eolinfo&gt;&lt;SPACES&gt;attr/&lt;eolattr&gt;&lt;SPACE*&gt;&lt;TAB&gt;&lt;file&gt;</p>
<p><i>git ls-files --unmerged</i> and <i>git ls-files --stage</i> can be used to examine detailed information on unmerged paths.</p>
<p>For an unmerged path, instead of recording a single mode/SHA-1 pair, the index records up to three such pairs; one from tree O in stage 1, A in stage 2, and B in stage 3. This information can be used by the user (or the porcelain) to see what should eventually be recorded at the path. (see <b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1) for more information on state)</p>
<p>Without the <b>-z</b> option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). Using <b>-z</b> the filename is output verbatim and the line is terminated by a NUL byte.</p>
<p>It is possible to print in a custom format by using the <b>--format</b> option, which is able to interpolate different fields using a <b>%</b>(<b>fieldname</b>) notation. For example, if you only care about the &quot;objectname&quot; and &quot;path&quot; fields, you can execute with a specific &quot;--format&quot; like</p>
 <pre>git ls-files --format='%(objectname) %(path)'</pre> <h2>FIELD NAMES</h2>
<p>The way each path is shown can be customized by using the <b>--format=</b><i>&lt;format&gt;</i> option, where the %(fieldname) in the &lt;format&gt; string for various aspects of the index entry are interpolated. The following &quot;fieldname&quot; are understood:</p>
<p>objectmode</p>
<p>The mode of the file which is recorded in the index.</p>
<p>objecttype</p>
<p>The object type of the file which is recorded in the index.</p>
<p>objectname</p>
<p>The name of the file which is recorded in the index.</p>
<p>objectsize[:padded]</p>
<p>The object size of the file which is recorded in the index (&quot;-&quot; if the object is a <b>commit</b> or <b>tree</b>). It also supports a padded format of size with &quot;%(objectsize:padded)&quot;.</p>
<p>stage</p>
<p>The stage of the file which is recorded in the index.</p>
<p>eolinfo:index, eolinfo:worktree</p>
<p>The &lt;eolinfo&gt; (see the description of the <b>--eol</b> option) of the contents in the index or in the worktree for the path.</p>
<p>eolattr</p>
<p>The &lt;eolattr&gt; (see the description of the <b>--eol</b> option) that applies to the path.</p>
<p>path</p>
<p>The pathname of the file which is recorded in the index.</p> <h2>EXCLUDE PATTERNS</h2>
<p><i>git ls-files</i> can use a list of &quot;exclude patterns&quot; when traversing the directory tree and finding files to show when the flags --others or --ignored are specified. <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5) specifies the format of exclude patterns.</p>
<p>These exclude patterns can be specified from the following places, in order:</p>

<p>1.The command-line flag --exclude=&lt;pattern&gt; specifies a single pattern. Patterns are ordered in the same order they appear in the command line.</p>

<p>2.The command-line flag --exclude-from=&lt;file&gt; specifies a file containing a list of patterns. Patterns are ordered in the same order they appear in the file.</p>

<p>3.The command-line flag --exclude-per-directory=&lt;name&gt; specifies a name of the file in each directory <i>git ls-files</i> examines, normally <b>.gitignore</b>. Files in deeper directories take precedence. Patterns are ordered in the same order they appear in the files.</p>
<p>A pattern specified on the command line with --exclude or read from the file specified with --exclude-from is relative to the top of the directory tree. A pattern read from a file specified by --exclude-per-directory is relative to the directory that the pattern file appears in.</p>
<p>Generally, you should be able to use <b>--exclude-standard</b> when you want the exclude rules applied the same way as what Porcelain commands do. To emulate what <b>--exclude-standard</b> specifies, you can give <b>--exclude-per-directory=.gitignore</b>, and then specify:</p>

<p>1.The file specified by the <b>core.excludesfile</b> configuration variable, if exists, or the <b>$XDG_CONFIG_HOME/git/ignore</b> file.</p>

<p>2.The <b>$GIT_COMMON_DIR/info/exclude</b> file.</p>
<p>via the <b>--exclude-from=</b> option.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-read-tree/">git-read-tree</a></b>(1), <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

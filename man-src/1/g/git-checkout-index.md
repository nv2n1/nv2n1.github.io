---

title: "git-checkout-index(1)"
name: "git-checkout-index"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-checkout-index/"
description: "git-checkout-index – Copy files from the index to the working tree"
---

<p>git-checkout-index – Copy files from the index to the working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git checkout-index [-u] [-q] [-a] [-f] [-n] [--prefix=&lt;string&gt;]
                   [--stage=&lt;number&gt;|all]
                   [--temp]
                   [--ignore-skip-worktree-bits]
                   [-z] [--stdin]
                   [--] [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Copies all listed files from the index to the working directory (not overwriting existing files).</p> <h2>OPTIONS</h2>
<p>-u, --index</p>
<p>update stat information for the checked out entries in the index file.</p>
<p>-q, --quiet</p>
<p>be quiet if files exist or are not in the index</p>
<p>-f, --force</p>
<p>forces overwrite of existing files</p>
<p>-a, --all</p>
<p>checks out all files in the index except for those with the skip-worktree bit set (see <b>--ignore-skip-worktree-bits</b>). Cannot be used together with explicit filenames.</p>
<p>-n, --no-create</p>
<p>Don’t checkout new files, only refresh files already checked out.</p>
<p>--prefix=&lt;string&gt;</p>
<p>When creating files, prepend &lt;string&gt; (usually a directory including a trailing /)</p>
<p>--stage=&lt;number&gt;|all</p>
<p>Instead of checking out unmerged entries, copy out the files from the named stage. &lt;number&gt; must be between 1 and 3. Note: --stage=all automatically implies --temp.</p>
<p>--temp</p>
<p>Instead of copying the files to the working directory, write the content to temporary files. The temporary name associations will be written to stdout.</p>
<p>--ignore-skip-worktree-bits</p>
<p>Check out all files, including those with the skip-worktree bit set.</p>
<p>--stdin</p>
<p>Instead of taking a list of paths from the command line, read the list of paths from the standard input. Paths are separated by LF (i.e. one path per line) by default.</p>
<p>-z</p>
<p>Only meaningful with <b>--stdin</b>; paths are separated with NUL character instead of LF.</p>
<p>--</p>
<p>Do not interpret any more arguments as options.</p>
<p>The order of the flags used to matter, but not anymore.</p>
<p>Just doing <b>git</b> <b>checkout-index</b> does nothing. You probably meant <b>git</b> <b>checkout-index</b> <b>-a</b>. And if you want to force it, you want <b>git</b> <b>checkout-index</b> <b>-f</b> <b>-a</b>.</p>
<p>Intuitiveness is not the goal here. Repeatability is. The reason for the &quot;no arguments means no work&quot; behavior is that from scripts you are supposed to be able to do:</p>
 <pre>$ find . -name '*.h' -print0 | xargs -0 git checkout-index -f --</pre> 
<p>which will force all existing <b>*.h</b> files to be replaced with their cached copies. If an empty command line implied &quot;all&quot;, then this would force-refresh everything in the index, which was not the point. But since <i>git checkout-index</i> accepts --stdin it would be faster to use:</p>
 <pre>$ find . -name '*.h' -print0 | git checkout-index -f -z --stdin</pre> 
<p>The <b>--</b> is just a good idea when you know the rest will be filenames; it will prevent problems with a filename of, for example, <b>-a</b>. Using <b>--</b> is probably a good policy in scripts.</p> <h2>USING --TEMP OR --STAGE=ALL</h2>
<p>When <b>--temp</b> is used (or implied by <b>--stage=all</b>) <i>git checkout-index</i> will create a temporary file for each index entry being checked out. The index will not be updated with stat information. These options can be useful if the caller needs all stages of all unmerged entries so that the unmerged files can be processed by an external merge tool.</p>
<p>A listing will be written to stdout providing the association of temporary file names to tracked path names. The listing format has two variations:</p>

<p>1.tempname TAB path RS</p><p>The first format is what gets used when <b>--stage</b> is omitted or is not <b>--stage=all</b>. The field tempname is the temporary file name holding the file content and path is the tracked path name in the index. Only the requested entries are output.</p> 
<p>2.stage1temp SP stage2temp SP stage3tmp TAB path RS</p><p>The second format is what gets used when <b>--stage=all</b>. The three stage temporary fields (stage1temp, stage2temp, stage3temp) list the name of the temporary file if there is a stage entry in the index or . if there is no stage entry. Paths which only have a stage 0 entry will always be omitted from the output.</p> <p>In both formats RS (the record separator) is newline by default but will be the null byte if -z was passed on the command line. The temporary file names are always safe strings; they will never contain directory separators or whitespace characters. The path field is always relative to the current directory and the temporary file names are always relative to the top level directory.</p>
<p>If the object being copied out to a temporary file is a symbolic link the content of the link will be written to a normal file. It is up to the end-user or the Porcelain to make use of this information.</p> <h2>EXAMPLES</h2>
<p>To update and refresh only the files already checked out</p>  <pre>$ git checkout-index -n -f -a &amp;&amp; git update-index --ignore-missing --refresh</pre>  <p>Using <i>git checkout-index</i> to &quot;export an entire tree&quot;</p>
<p>The prefix ability basically makes it trivial to use <i>git checkout-index</i> as an &quot;export as tree&quot; function. Just read the desired tree into the index, and do:</p> <pre>$ git checkout-index --prefix=git-export-dir/ -a</pre> <p><b>git</b> <b>checkout-index</b> will &quot;export&quot; the index into the specified directory.</p>
<p>The final &quot;/&quot; is important. The exported name is literally just prefixed with the specified string. Contrast this with the following example.</p> <p>Export files with a prefix</p>  <pre>$ git checkout-index --prefix=.merged- Makefile</pre> <p>This will check out the currently cached copy of <b>Makefile</b> into the file <b>.merged-Makefile</b>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

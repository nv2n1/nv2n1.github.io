---

title: "git-annotate(1)"
name: "git-annotate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annotate/"
description: "git-annotate – Annotate file lines with commit information"
---

<p>git-annotate – Annotate file lines with commit information</p> <h2>SYNOPSIS</h2>
<pre><code>git annotate [&lt;options&gt;] [&lt;rev-opts&gt;] [&lt;rev&gt;] [--] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Annotates each line in the given file with information from the commit which introduced the line. Optionally annotates from a given revision.</p>
<p>The only difference between this command and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) is that they use slightly different output formats, and this command exists only for backward compatibility to support existing scripts, and provide a more familiar command name for people coming from other SCM systems.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Show blank SHA-1 for boundary commits. This can also be controlled via the <b>blame.blankBoundary</b> config option.</p>
<p><b>--root</b></p>
<p>Do not treat root commits as boundaries. This can also be controlled via the <b>blame.showRoot</b> config option.</p>
<p><b>--show-stats</b></p>
<p>Include additional statistics at the end of blame output.</p>
<p><b>-L</b> <i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i>, <b>-L</b> <b>:</b><i>&lt;funcname&gt;</i></p>
<p>Annotate only the line range given by <i>&lt;start&gt;</i><b>,</b><i>&lt;end&gt;</i>, or by the function name regex <i>&lt;funcname&gt;</i>. May be specified multiple times. Overlapping ranges are allowed.</p><p><i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> are optional. <b>-L</b> <i>&lt;start&gt;</i> or <b>-L</b> <i>&lt;start&gt;</i><b>,</b> spans from <i>&lt;start&gt;</i> to end of file. <b>-L</b> <b>,</b><i>&lt;end&gt;</i> spans from start of file to <i>&lt;end&gt;</i>.</p>
<p><i>&lt;start&gt;</i> and <i>&lt;end&gt;</i> can take one of these forms:</p>

<p>•<i>&lt;number&gt;</i></p><p>If <i>&lt;start&gt;</i> or <i>&lt;end&gt;</i> is a number, it specifies an absolute line number (lines count from 1).</p> 
<p>•<b>/</b><i>&lt;regex&gt;</i><b>/</b></p><p>This form will use the first line matching the given POSIX <i>&lt;regex&gt;</i>. If <i>&lt;start&gt;</i> is a regex, it will search from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. If <i>&lt;start&gt;</i> is <b>^/</b><i>&lt;regex&gt;</i><b>/</b>, it will search from the start of file. If <i>&lt;end&gt;</i> is a regex, it will search starting at the line given by <i>&lt;start&gt;</i>.</p> 
<p>•<b>+</b><i>&lt;offset&gt;</i> or <b>-</b><i>&lt;offset&gt;</i></p><p>This is only valid for <i>&lt;end&gt;</i> and will specify a number of lines before or after the line given by <i>&lt;start&gt;</i>.</p> <p>If <b>:</b><i>&lt;funcname&gt;</i> is given in place of <i>&lt;start&gt;</i> and <i>&lt;end&gt;</i>, it is a regular expression that denotes the range from the first funcname line that matches <i>&lt;funcname&gt;</i>, up to the next funcname line. <b>:</b><i>&lt;funcname&gt;</i> searches from the end of the previous <b>-L</b> range, if any, otherwise from the start of file. <b>^:</b><i>&lt;funcname&gt;</i> searches from the start of file. The function names are determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see <i>Defining a custom hunk-header</i> in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p> <p><b>-l</b></p>
<p>Show long rev (Default: off).</p>
<p><b>-t</b></p>
<p>Show raw timestamp (Default: off).</p>
<p><b>-S</b> <i>&lt;revs-file&gt;</i></p>
<p>Use revisions from <i>&lt;revs-file&gt;</i> instead of calling <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1).</p>
<p><b>--reverse</b> <i>&lt;start&gt;</i><b>..</b><i>&lt;end&gt;</i></p>
<p>Walk history forward instead of backward. Instead of showing the revision in which a line appeared, this shows the last revision in which a line has existed. This requires a range of revision like <i>&lt;start&gt;</i><b>..</b><i>&lt;end&gt;</i> where the path to blame exists in <i>&lt;start&gt;</i>. <b>git</b> <b>blame</b> <b>--reverse</b> <i>&lt;start&gt;</i> is taken as <b>git</b> <b>blame</b> <b>--reverse</b> <i>&lt;start&gt;</i><b>..</b><b>HEAD</b> for convenience.</p>
<p><b>--first-parent</b></p>
<p>Follow only the first parent commit upon seeing a merge commit. This option can be used to determine when a line was introduced to a particular integration branch, rather than when it was introduced to the history overall.</p>
<p><b>-p</b>, <b>--porcelain</b></p>
<p>Show in a format designed for machine consumption.</p>
<p><b>--line-porcelain</b></p>
<p>Show the porcelain format, but output commit information for each line, not just the first time a commit is referenced. Implies <b>--porcelain</b>.</p>
<p><b>--incremental</b></p>
<p>Show the result incrementally in a format designed for machine consumption.</p>
<p><b>--encoding=</b><i>&lt;encoding&gt;</i></p>
<p>Specify the encoding used to output author names and commit summaries. Setting it to <b>none</b> makes blame output unconverted data. For more information see the discussion about encoding in the <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) manual page.</p>
<p><b>--contents</b> <i>&lt;file&gt;</i></p>
<p>Annotate using the contents from <i>&lt;file&gt;</i>, starting from <i>&lt;rev&gt;</i> if it is specified, and <b>HEAD</b> otherwise. You may specify <b>-</b> to make the command read from the standard input for the file contents.</p>
<p><b>--date</b> <i>&lt;format&gt;</i></p>
<p>Specify the format used to output dates. If <b>--date</b> is not provided, the value of the <b>blame.date</b> config variable is used. If the <b>blame.date</b> config variable is also not set, the iso format is used. For supported values, see the discussion of the <b>--date</b> option at <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p>
<p><b>--progress</b>, <b>--no-progress</b></p>
<p>Enable progress reporting on the standard error stream even if not attached to a terminal. By default, progress status is reported only when it is attached. You can’t use <b>--progress</b> together with <b>--porcelain</b> or <b>--incremental</b>.</p>
<p><b>-M</b>[<i>&lt;num&gt;</i>]</p>
<p>Detect moved or copied lines within a file. When a commit moves or copies a block of lines (e.g. the original file has <i>A</i> and then <i>B</i>, and the commit changes it to <i>B</i> and then <i>A</i>), the traditional <b>blame</b> algorithm notices only half of the movement and typically blames the lines that were moved up (i.e. <i>B</i>) to the parent and assigns blame to the lines that were moved down (i.e. <i>A</i>) to the child commit. With this option, both groups of lines are blamed on the parent by running extra passes of inspection.</p><p><i>&lt;num&gt;</i> is optional, but it is the lower bound on the number of alphanumeric characters that Git must detect as moving/copying within a file for it to associate those lines with the parent commit. The default value is 20.</p> <p><b>-C</b>[<i>&lt;num&gt;</i>]</p>
<p>In addition to <b>-M</b>, detect lines moved or copied from other files that were modified in the same commit. This is useful when you reorganize your program and move code around across files. When this option is given twice, the command additionally looks for copies from other files in the commit that creates the file. When this option is given three times, the command additionally looks for copies from other files in any commit.</p><p><i>&lt;num&gt;</i> is optional, but it is the lower bound on the number of alphanumeric characters that Git must detect as moving/copying between files for it to associate those lines with the parent commit. And the default value is 40. If there are more than one <b>-C</b> options given, the <i>&lt;num&gt;</i> argument of the last <b>-C</b> will take effect.</p> <p><b>--ignore-rev</b> <i>&lt;rev&gt;</i></p>
<p>Ignore changes made by the revision when assigning blame, as if the change never happened. Lines that were changed or added by an ignored commit will be blamed on the previous commit that changed that line or nearby lines. This option may be specified multiple times to ignore more than one revision. If the <b>blame.markIgnoredLines</b> config option is set, then lines that were changed by an ignored commit and attributed to another commit will be marked with a ? in the blame output. If the <b>blame.markUnblamableLines</b> config option is set, then those lines touched by an ignored commit that we could not attribute to another revision are marked with a <b>*</b>. In the porcelain modes, we print <b>ignored</b> and <b>unblamable</b> on a newline respectively.</p>
<p><b>--ignore-revs-file</b> <i>&lt;file&gt;</i></p>
<p>Ignore revisions listed in <i>&lt;file&gt;</i>, which must be in the same format as an <b>fsck.skipList</b>. This option may be repeated, and these files will be processed after any files specified with the <b>blame.ignoreRevsFile</b> config option. An empty file name, &quot;&quot;, will clear the list of revs from previously processed files.</p>
<p><b>--color-lines</b></p>
<p>Color line annotations in the default format differently if they come from the same commit as the preceding line. This makes it easier to distinguish code blocks introduced by different commits. The color defaults to cyan and can be adjusted using the <b>color.blame.repeatedLines</b> config option.</p>
<p><b>--color-by-age</b></p>
<p>Color line annotations depending on the age of the line in the default format. The <b>color.blame.highlightRecent</b> config option controls what color is used for each range of age.</p>
<p><b>-h</b></p>
<p>Show help message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

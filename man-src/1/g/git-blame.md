---

title: "git-blame(1)"
name: "git-blame"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-blame/"
description: "git-blame – Show what revision and author last modified each line of a file"
---

<p>git-blame – Show what revision and author last modified each line of a file</p> <h2>SYNOPSIS</h2>
<pre><code>git blame [-c] [-b] [-l] [--root] [-t] [-f] [-n] [-s] [-e] [-p] [-w] [--incremental]
          [-L &lt;range&gt;] [-S &lt;revs-file&gt;] [-M] [-C] [-C] [-C] [--since=&lt;date&gt;]
          [--ignore-rev &lt;rev&gt;] [--ignore-revs-file &lt;file&gt;]
          [--color-lines] [--color-by-age] [--progress] [--abbrev=&lt;n&gt;]
          [ --contents &lt;file&gt; ] [&lt;rev&gt; | --reverse &lt;rev&gt;..&lt;rev&gt;] [--] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Annotates each line in the given file with information from the revision which last modified the line. Optionally, start annotating from the given revision.</p>
<p>When specified one or more times, <b>-L</b> restricts annotation to the requested lines.</p>
<p>The origin of lines is automatically followed across whole-file renames (currently there is no option to turn the rename-following off). To follow lines moved from one file to another, or to follow lines that were copied and pasted from another file, etc., see the <b>-C</b> and <b>-M</b> options.</p>
<p>The report does not tell you anything about lines which have been deleted or replaced; you need to use a tool such as <b>git</b> <b>diff</b> or the &quot;pickaxe&quot; interface briefly mentioned in the following paragraph.</p>
<p>Apart from supporting file annotation, Git also supports searching the development history for when a code snippet occurred in a change. This makes it possible to track when a code snippet was added to a file, moved or copied between files, and eventually deleted or replaced. It works by searching for a text string in the diff. A small example of the pickaxe interface that searches for <b>blame_usage</b>:</p>
 <pre>$ git log --pretty=oneline -S'blame_usage'
5040f17eba15504bad66b14a645bddd9b015ebb7 blame -S &lt;ancestry-file&gt;
ea4c7f9bf69e781dd0cd88d2bccb2bf5cc15c9a7 git-blame: Make the output</pre>  <h2>OPTIONS</h2>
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
<p>Show help message.</p>
<p><b>-c</b></p>
<p>Use the same output mode as <b><a href="/docs/linux/man/1-git-annotate/">git-annotate</a></b>(1) (Default: off).</p>
<p><b>--score-debug</b></p>
<p>Include debugging information related to the movement of lines between files (see <b>-C</b>) and lines moved within a file (see <b>-M</b>). The first number listed is the score. This is the number of alphanumeric characters detected as having been moved between or within files. This must be above a certain threshold for <b>git</b> <b>blame</b> to consider those lines of code to have been moved.</p>
<p><b>-f</b>, <b>--show-name</b></p>
<p>Show the filename in the original commit. By default the filename is shown if there is any line that came from a file with a different name, due to rename detection.</p>
<p><b>-n</b>, <b>--show-number</b></p>
<p>Show the line number in the original commit (Default: off).</p>
<p><b>-s</b></p>
<p>Suppress the author name and timestamp from the output.</p>
<p><b>-e</b>, <b>--show-email</b></p>
<p>Show the author email instead of the author name (Default: off). This can also be controlled via the <b>blame.showEmail</b> config option.</p>
<p><b>-w</b></p>
<p>Ignore whitespace when comparing the parent’s version and the child’s to find where the lines came from.</p>
<p><b>--diff-algorithm=</b>(<b>patience</b>|<b>minimal</b>|<b>histogram</b>|<b>myers</b>)</p>
<p>Choose a diff algorithm. The variants are as follows:</p><p><b>default</b>, <b>myers</b></p>
<p>The basic greedy diff algorithm. Currently, this is the default.</p>
<p><b>minimal</b></p>
<p>Spend extra time to make sure the smallest possible diff is produced.</p>
<p><b>patience</b></p>
<p>Use &quot;patience diff&quot; algorithm when generating patches.</p>
<p><b>histogram</b></p>
<p>This algorithm extends the patience algorithm to &quot;support low-occurrence common elements&quot;.</p>
<p>For instance, if you configured the <b>diff.algorithm</b> variable to a non-default value and want to use the default one, then you have to use <b>--diff-algorithm=default</b> option.</p> <p><b>--abbrev=</b><i>&lt;n&gt;</i></p>
<p>Instead of using the default <i>7+1</i> hexadecimal digits as the abbreviated object name, use <i>&lt;m&gt;+1</i> digits, where <i>&lt;m&gt;</i> is at least <i>&lt;n&gt;</i> but ensures the commit object names are unique. Note that 1 column is used for a caret to mark the boundary commit.</p> <h2>THE DEFAULT FORMAT</h2>
<p>When neither <b>--porcelain</b> nor <b>--incremental</b> option is specified, <b>git</b> <b>blame</b> will output annotation for each line with:</p>

<p>•abbreviated object name for the commit the line came from;</p>

<p>•author ident (by default the author name and date, unless <b>-s</b> or <b>-e</b> is specified); and</p>

<p>•line number</p>
<p>before the line contents.</p> <h2>THE PORCELAIN FORMAT</h2>
<p>In this format, each line is output after a header; the header at the minimum has the first line which has:</p>

<p>•40-byte SHA-1 of the commit the line is attributed to;</p>

<p>•the line number of the line in the original file;</p>

<p>•the line number of the line in the final file;</p>

<p>•on a line that starts a group of lines from a different commit than the previous one, the number of lines in this group. On subsequent lines this field is absent.</p>
<p>This header line is followed by the following information at least once for each commit:</p>

<p>•the author name (<b>author</b>), email (<b>author-mail</b>), time (<b>author-time</b>), and time zone (<b>author-tz</b>); similarly for committer.</p>

<p>•the filename in the commit that the line is attributed to.</p>

<p>•the first line of the commit log message (<b>summary</b>).</p>
<p>The contents of the actual line are output after the above header, prefixed by a <i>TAB</i>. This is to allow adding more header elements later.</p>
<p>The porcelain format generally suppresses commit information that has already been seen. For example, two lines that are blamed to the same commit will both be shown, but the details for that commit will be shown only once. Information which is specific to individual lines will not be grouped together, like revs to be marked <b>ignored</b> or <b>unblamable</b>. This is more efficient, but may require more state be kept by the reader. The <b>--line-porcelain</b> option can be used to output full commit information for each line, allowing simpler (but less efficient) usage like:</p>
 <pre># count the number of lines attributed to each author
git blame --line-porcelain file |
sed -n 's/^author //p' |
sort | uniq -c | sort -rn</pre> <h2>SPECIFYING RANGES</h2>
<p>Unlike <b>git</b> <b>blame</b> and <b>git</b> <b>annotate</b> in older versions of git, the extent of the annotation can be limited to both line ranges and revision ranges. The <b>-L</b> option, which limits annotation to a range of lines, may be specified multiple times.</p>
<p>When you are interested in finding the origin for lines 40-60 for file <b>foo</b>, you can use the <b>-L</b> option like so (they mean the same thing — both ask for 21 lines starting at line 40):</p>
 <pre>git blame -L 40,60 foo
git blame -L 40,+21 foo</pre> <p>Also you can use a regular expression to specify the line range:</p>
 <pre>git blame -L '/^sub hello {/,/^}$/' foo</pre> <p>which limits the annotation to the body of the <b>hello</b> subroutine.</p>
<p>When you are not interested in changes older than version v2.6.18, or changes older than 3 weeks, you can use revision range specifiers similar to <b>git</b> <b>rev-list</b>:</p>
 <pre>git blame v2.6.18.. -- foo
git blame --since=3.weeks -- foo</pre> <p>When revision range specifiers are used to limit the annotation, lines that have not changed since the range boundary (either the commit v2.6.18 or the most recent commit that is more than 3 weeks old in the above example) are blamed for that range boundary commit.</p>
<p>A particularly useful way is to see if an added file has lines created by copy-and-paste from existing files. Sometimes this indicates that the developer was being sloppy and did not refactor the code properly. You can first find the commit that introduced the file with:</p>
 <pre>git log --diff-filter=A --pretty=short -- foo</pre> <p>and then annotate the change between the commit and its parents, using <b>commit^</b>! notation:</p>
 <pre>git blame -C -C -f $commit^! -- foo</pre> <h2>INCREMENTAL OUTPUT</h2>
<p>When called with <b>--incremental</b> option, the command outputs the result as it is built. The output generally will talk about lines touched by more recent commits first (i.e. the lines will be annotated out of order) and is meant to be used by interactive viewers.</p>
<p>The output format is similar to the Porcelain format, but it does not contain the actual lines from the file that is being annotated.</p>

<p>1.Each blame entry always starts with a line of:</p> <pre><i>&lt;40-byte-hex-sha1&gt;</i> <i>&lt;sourceline&gt;</i> <i>&lt;resultline&gt;</i> <i>&lt;num-lines&gt;</i></pre> <p>Line numbers count from 1.</p> 
<p>2.The first time that a commit shows up in the stream, it has various other information about it printed out with a one-word tag at the beginning of each line describing the extra commit information (author, email, committer, dates, summary, etc.).</p>

<p>3.Unlike the Porcelain format, the filename information is always given and terminates the entry:</p> <pre><b>filename</b> <i>&lt;whitespace-quoted-filename-goes-here&gt;</i></pre> <p>and thus it is really quite easy to parse for some line- and word-oriented parser (which should be quite natural for most scripting languages).</p>

<p><br/>
<b>Note</b>
<br/>
For people who do parsing: to make it more robust, just ignore any lines between the first and last one (<i>&lt;40-byte-hex-sha1&gt;</i> and <b>filename</b> lines) where you do not recognize the tag words (or care about that particular one) at the beginning of the &quot;extended information&quot; lines. That way, if there is ever added information (like the commit encoding or extended commit commentary), a blame viewer will not care.</p> <h2>MAPPING AUTHORS</h2>
<p>See <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5).</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>blame.blankBoundary</p>
<p>Show blank commit object name for boundary commits in <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1). This option defaults to false.</p>
<p>blame.coloring</p>
<p>This determines the coloring scheme to be applied to blame output. It can be <i>repeatedLines</i>, <i>highlightRecent</i>, or <i>none</i> which is the default.</p>
<p>blame.date</p>
<p>Specifies the format used to output dates in <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1). If unset the iso format is used. For supported values, see the discussion of the <b>--date</b> option at <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1).</p>
<p>blame.showEmail</p>
<p>Show the author email instead of author name in <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1). This option defaults to false.</p>
<p>blame.showRoot</p>
<p>Do not treat root commits as boundaries in <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1). This option defaults to false.</p>
<p>blame.ignoreRevsFile</p>
<p>Ignore revisions listed in the file, one unabbreviated object name per line, in <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1). Whitespace and comments beginning with # are ignored. This option may be repeated multiple times. Empty file names will reset the list of ignored revisions. This option will be handled before the command line option <b>--ignore-revs-file</b>.</p>
<p>blame.markUnblamableLines</p>
<p>Mark lines that were changed by an ignored revision that we could not attribute to another commit with a <i>*</i> in the output of <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1).</p>
<p>blame.markIgnoredLines</p>
<p>Mark lines that were changed by an ignored revision that we attributed to another commit with a <i>?</i> in the output of <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-annotate/">git-annotate</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

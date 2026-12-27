---
title: "gitshowview(1)"
name: "gitshowview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitshowview/"
description: "patchview, gitdiff, gitdiffview, gitshow, gitshowview, svndiff, svndiffview – Without options, show numbered files modified by the patch. With options, behave as filterdiff."
---

<p>patchview, gitdiff, gitdiffview, gitshow, gitshowview, svndiff, svndiffview – Without options, show numbered files modified by the patch. With options, behave as filterdiff.</p> <h2>SYNOPSIS</h2>
<p>patchview [[-n] | [--line-number]] [[-p n] | [--strip-match=n]] [--strip=n] [--git-prefixes=strip|keep] [--git-extended-diffs=exclude|include] [--addprefix=PREFIX] [[-s] | [--status]] [[-E] | [--empty-files-as-removed]] [[-i PATTERN] | [--include=PATTERN]] [[-x PATTERN] | [--exclude=PATTERN]] [[-z] | [--decompress]] [[-# RANGE] | [--hunks=RANGE]] [--lines=RANGE] [[-FRANGE] | [--files=RANGE]] [[-H] | [--with-filename]] [[-h] | [--no-filename]] [[-v] | [--verbose]...] [file...]</p><p>patchview {[--help] | [--version] | [--filter ...] | [--grep ...]}</p><h2>DESCRIPTION</h2>
<p>So what is patchview? It is a wrapper of filterdiff for use with numbered files.</p>
 <pre>patchview</pre> <p>(without args) is equivalent to: lsdiff --number</p>
 <pre>patchview -F2-</pre> <p>(or with any other args) is equivalent to: filterdiff -F2- (or whatever arguments are supplied)</p>
<p>There are 4 scripts for working with git repos (gitdiff, gitdiffview, gitshow and gitshowview) and 2 for svn (svndiff and svndiffview).</p>
 <pre>svndiff</pre> 

 <pre>gitdiff</pre> <p>(without args) will give the list of files modified</p>
 <pre>svndiff -F1</pre>  <pre>gitdiff -F1</pre> <p>will show the patch of file #1</p>
 <pre>svndiffview</pre>  <pre>gitdiffview</pre> <p>pipe all patches through filterdiff to vim - -R (in read-only mode, easy to quit), showing complete patch with color.</p>
 <pre>svndiffview -F2</pre>  <pre>gitdiffview -F2</pre> <p>(or any other args) will pipe patch of file #2 to vim - -R</p>
 <pre>gitshow</pre>  <pre>gitshowview</pre> <p>This is the same as gitdiff but uses git show instead of git diff.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--line-number</b></p>
<p>Display the line number that each patch begins at. If verbose output is requested (using <b>-nv</b>), each hunk of each patch is listed as well.</p><p>For each file that is modified, a line is generated containing the line number of the beginning of the patch, followed by a Tab character, followed by the name of the file that is modified. If <b>-v</b> is given once, following each of these lines will be one line for each hunk, consisting of a Tab character, the line number that the hunk begins at, another Tab character, the string “Hunk #”, and the hunk number (starting at 1).</p>
<p>If the <b>-v</b> is given twice in conjunction with <b>-n</b> (i.e. <b>-nvv</b>), the format is slightly different: hunk-level descriptive text is shown after each hunk number, and the <b>--number-files</b> option is enabled.</p> <p><b>-N</b>, <b>--number-files</b></p>
<p>File numbers are listed, beginning at 1, before each filename.</p>
<p><b>-#</b><i>RANGE</i>, <b>--hunks</b>=<i>RANGE</i></p>
<p>Only list hunks within the specified <i>RANGE</i>. Hunks are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>--lines</b>=<i>RANGE</i></p>
<p>Only list hunks that contain lines from the original file that lie within the specified <i>RANGE</i>. Lines are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>-F</b>=<i>RANGE</i>, <b>--files</b>=<i>RANGE</i></p>
<p>Only list files indicated by the specified <i>RANGE</i>. Files are numbered from 1 in the order they appear in the patch input, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When matching, ignore the first <i>n</i> components of the pathname.</p>
<p><b>--strip</b>=<i>n</i></p>
<p>Remove the first <i>n</i> components of the pathname before displaying it.</p>
<p><b>--git-prefixes</b>=<i>strip|keep</i></p>
<p>How to handle a/ and b/ prefixes in Git diff filenames. With strip, removes the prefixes both for filename matching (when using <b>-i</b> and <b>-x</b> options) and for filename output (similar to <b>--strip</b>). With keep (default), preserves existing behavior. Applies to both Git-specific diffs (binary files, renames, mode changes) and traditional diffs when part of a Git patch. Note: With keep, copy and rename operations are treated as if they had a/ and b/ prefixes for consistency with other Git operations. The default will change to strip in version 0.5.0.</p>
<p><b>--git-extended-diffs</b>=<i>exclude|include</i></p>
<p>Controls whether to process Git diffs without traditional content hunks. This includes renames, copies, mode-only changes, and binary files. With exclude (default in 0.4.x), these diffs are skipped. With include (default in 0.5.0+), these diffs are processed normally. This option affects file numbering with <b>-N</b> and file filtering with <b>-F</b>.</p>
<p><b>--addprefix</b>=<i>PREFIX</i></p>
<p>Prefix the pathname with <i>PREFIX</i> before displaying it.</p>
<p><b>-s</b>, <b>--status</b></p>
<p>Show file additions, modifications and removals. A file addition is indicated by a “+”, a removal by a “-”, and a modification by a “!”.</p>
<p><b>--empty-files-as-absent</b>, <b>--empty-files-as-removed</b></p>
<p>Treat empty files as absent for the purpose of displaying file additions, modifications and removals. For example, a file with an empty old version and additions in the new version will be treated as a file addition (+) rather than a modification (!). Note: For grepdiff, only the long form is available (<b>-E</b> means <b>--extended-regexp</b> for grepdiff).</p>
<p><b>-i</b><i>PATTERN</i>, <b>--include=</b><b></b><i>PATTERN</i></p>
<p>Include only files matching <i>PATTERN</i>.</p>
<p><b>-x</b><i>PATTERN</i>, <b>--exclude=</b><b></b><i>PATTERN</i></p>
<p>Exclude files matching <i>PATTERN</i>.</p>
<p><b>-z</b>, <b>--decompress</b></p>
<p>Decompress files with extensions .gz and .bz2.</p>
<p><b>-H</b>, <b>--with-filename</b></p>
<p>Print the name of the patch file containing each patch.</p>
<p><b>-h</b>, <b>--no-filename</b></p>
<p>Suppress the name of the patch file containing each patch.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose output. For the git and svn wrapper scripts (gitdiff, gitdiffview, gitshow, gitshowview, svndiff, svndiffview), this option shows the full command that is being executed.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of patchview.</p>
<p><b>--filter</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1) instead.</p>
<p><b>--grep</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1),<b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1), <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1)</p> <h2>EXAMPLES</h2>
<p>We can make the following one-line script with the name difftotrunk.sh, to view the differences of two directories or svn repos (trunk and .)</p>
 <pre>diff ../trunk . -ru -x .svn | patchview &quot;$@&quot;</pre>  <pre>./difftotrunk.sh , will show all different files and his number.</pre> 

 <pre>./difftotrunk.sh -F3,4 , will show the differences of files #3 and #4 only.</pre> 

 <pre>./difftotrunk.sh -F3 -#1 , will show only hunk #1 of file #3.</pre> 

 <pre>./difftotrunk.sh -F3 -#x1 , will show the differences of files #3 without hunk #1 (x means that exclude). </pre>  <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

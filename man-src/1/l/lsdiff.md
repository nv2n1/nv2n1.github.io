---

title: "lsdiff(1)"
name: "lsdiff"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsdiff/"
description: "lsdiff – show which files are modified by a patch"
---

<p>lsdiff – show which files are modified by a patch</p> <h2>SYNOPSIS</h2>
<p>lsdiff [[-n] | [--line-number]] [[-p n] | [--strip-match=n]] [--strip=n] [--git-prefixes=strip|keep] [--git-extended-diffs=exclude|include] [--addprefix=PREFIX] [--addoldprefix=PREFIX] [--addnewprefix=PREFIX] [[-s] | [--status]] [[-E] | [--empty-files-as-removed]] [[-i PATTERN] | [--include=PATTERN]] [[-I FILE] | [--include-from-file=FILE]] [[-x PATTERN] | [--exclude=PATTERN]] [[-X FILE] | [--exclude-from-file=FILE]] [[-z] | [--decompress]] [[-# RANGE] | [--hunks=RANGE]] [--lines=RANGE] [[-FRANGE] | [--files=RANGE]] [[-H] | [--with-filename]] [[-h] | [--no-filename]] [[-v] | [--verbose]...] [file...]</p><p>lsdiff {[--help] | [--version] | [--filter ...] | [--grep ...]}</p><h2>DESCRIPTION</h2>
<p>List the files modified by a patch.</p>
<p>You can use unified, context, and Git format diffs with this program. Git format includes support for binary files, file renames, permission mode changes, and other Git-specific diff features.</p> <h2>OPTIONS</h2>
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
<p><b>--addoldprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for old files with <i>PREFIX</i> before displaying them.</p>
<p><b>--addnewprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for new files with <i>PREFIX</i> before displaying them.</p>
<p><b>-s</b>, <b>--status</b></p>
<p>Show file additions, modifications and removals. A file addition is indicated by a “+”, a removal by a “-”, and a modification by a “!”.</p>
<p><b>-E</b>, <b>--empty-files-as-absent</b>, <b>--empty-files-as-removed</b></p>
<p>Treat empty files as absent for the purpose of displaying file additions, modifications and removals. For example, a file with an empty old version and additions in the new version will be treated as a file addition (+) rather than a modification (!).</p>
<p><b>-i</b><i>PATTERN</i>, <b>--include=</b><b></b><i>PATTERN</i></p>
<p>Include only files matching <i>PATTERN</i>.</p>
<p><b>-I</b><i>FILE</i>, <b>--include-from-file=</b><b></b><i>FILE</i></p>
<p>Include only files matching any pattern listed in <i>FILE</i>, one pattern per line.</p>
<p><b>-x</b><i>PATTERN</i>, <b>--exclude=</b><b></b><i>PATTERN</i></p>
<p>Exclude files matching <i>PATTERN</i>.</p>
<p><b>-X</b><i>FILE</i>, <b>--exclude-from-file=</b><b></b><i>FILE</i></p>
<p>Exclude files matching any pattern listed in <i>FILE</i>, one pattern per line.</p>
<p><b>-z</b>, <b>--decompress</b></p>
<p>Decompress files with extensions .gz and .bz2.</p>
<p><b>-H</b>, <b>--with-filename</b></p>
<p>Print the name of the patch file containing each patch.</p>
<p><b>-h</b>, <b>--no-filename</b></p>
<p>Suppress the name of the patch file containing each patch.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose output.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of lsdiff.</p>
<p><b>--filter</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1) instead.</p>
<p><b>--grep</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1) instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1), <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1), <b>patchview</b>(1)</p> <h2>EXAMPLES</h2>
<p>To sort the order of touched files in a patch, you can use:</p>
 <pre>lsdiff patch | sort -u | \
  xargs -rn1 filterdiff patch -i</pre> <p>To show only added files in a patch:</p>
 <pre>lsdiff -s patch | grep '^+' | \
  cut -c2- | xargs -rn1 filterdiff patch -i</pre> <p>To show the headers of all file hunks:</p>
 <pre>lsdiff -n patch | (while read n file
  do sed -ne &quot;$n,$(($n+1))p&quot; patch
done)</pre> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

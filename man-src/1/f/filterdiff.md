---

title: "filterdiff(1)"
name: "filterdiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filterdiff/"
description: "filterdiff – extract or exclude diffs from a diff file"
---

<p>filterdiff – extract or exclude diffs from a diff file</p> <h2>SYNOPSIS</h2>
<p>filterdiff [[-i PATTERN] | [--include=PATTERN]] [[-I FILE] | [--include-from-file=FILE]] [[-p n] | [--strip-match=n]] [--strip=n] [--git-prefixes=strip|keep] [--git-extended-diffs=exclude|include] [--addprefix=PREFIX] [--addoldprefix=PREFIX] [--addnewprefix=PREFIX] [[-x PATTERN] | [--exclude=PATTERN]] [[-X FILE] | [--exclude-from-file=FILE]] [[-v] | [--verbose]] [--clean] [--in-place] [[-z] | [--decompress]] [[-# RANGE] | [--hunks=RANGE]] [--lines=RANGE] [[-FRANGE] | [--files=RANGE]] [--annotate] [--format=FORMAT] [--as-numbered-lines=WHEN] [--remove-timestamps] [file...]</p><p>filterdiff {[--help] | [--version] | [--list] | [--grep ...]}</p><h2>DESCRIPTION</h2>
<p>You can use filterdiff to obtain a patch that applies to files matching the shell wildcard <i>PATTERN</i> from a larger collection of patches. For example, to see the patches in patch-2.4.3.gz that apply to all files called lp.c:</p>
 <pre>filterdiff -z -i '*/lp.c' patch-2.4.3.gz</pre> <p>If neither <b>-i</b> nor <b>-x</b> options are given, <b>-i '*'</b> is assumed. This way <b>filterdiff</b> can be used to clean up an existing diff file, removing redundant lines from the beginning (eg. the text from the mail body) or between the chunks (eg. in CVS diffs). To extract pure patch data, use a command like this:</p>
 <pre>filterdiff message-with-diff-in-the-body &gt; patch</pre> <p>Filterdiff supports unified, context, and Git format diffs. Git format includes support for binary files, file renames, permission mode changes, and other Git-specific diff features.</p>
<p>Note that the interpretation of the shell wildcard pattern does not count slash characters or periods as special (in other words, no flags are given to <b>fnmatch</b>). This is so that “*/basename”-type patterns can be given without limiting the number of pathname components.</p>
<p>You can use both unified and context format diffs with this program.</p> <h2>OPTIONS</h2>
<p><b>-i</b><i>PATTERN</i>, <b>--include=</b><b></b><i>PATTERN</i></p>
<p>Include only files matching <i>PATTERN</i>. All other lines in the input are suppressed.</p>
<p><b>-I</b><i>FILE</i>, <b>--include-from-file=</b><b></b><i>FILE</i></p>
<p>Include only files matching any pattern listed in <i>FILE</i>, one pattern per line. All other lines in the input are suppressed.</p>
<p><b>-x</b><i>PATTERN</i>, <b>--exclude=</b><b></b><i>PATTERN</i></p>
<p>Exclude files matching <i>PATTERN</i>. All other lines in the input are displayed.</p>
<p><b>-X</b><i>FILE</i>, <b>--exclude-from-file=</b><b></b><i>FILE</i></p>
<p>Exclude files matching any pattern listed in <i>FILE</i>, one pattern per line. All other lines in the input are displayed.</p>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When matching, ignore the first <i>n</i> components of the pathname.</p>
<p><b>-#</b><i>RANGE</i>, <b>--hunks</b>=<i>RANGE</i></p>
<p>Only include hunks within the specified <i>RANGE</i>. Hunks are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>--lines</b>=<i>RANGE</i></p>
<p>Only include hunks that contain lines from the original file that lie within the specified <i>RANGE</i>. Lines are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>-F</b>=<i>RANGE</i>, <b>--files</b>=<i>RANGE</i></p>
<p>Only include files indicated by the specified <i>RANGE</i>. Files are numbered from 1 in the order they appear in the patch input, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>--annotate</b></p>
<p>Annotate each hunk with the filename and hunk number.</p>
<p><b>--format</b>=unified|context</p>
<p>Use specified output format.</p>
<p><b>--strip</b>=<i>n</i></p>
<p>Remove the first <i>n</i> components of pathnames in the output.</p>
<p><b>--git-prefixes</b>=<i>strip|keep</i></p>
<p>How to handle a/ and b/ prefixes in Git diff filenames. With strip, removes the prefixes both for filename matching (when using <b>-i</b> and <b>-x</b> options) and for filename output (similar to <b>--strip</b>). With keep (default), preserves existing behavior. Applies to both Git-specific diffs (binary files, renames, mode changes) and traditional diffs when part of a Git patch. Note: With keep, copy and rename operations are treated as if they had a/ and b/ prefixes for consistency with other Git operations. The default will change to strip in version 0.5.0.</p>
<p><b>--git-extended-diffs</b>=<i>exclude|include</i></p>
<p>Controls whether to process Git diffs without traditional content hunks. This includes renames, copies, mode-only changes, and binary files. With exclude (default in 0.4.x), these diffs are skipped. With include (default in 0.5.0+), these diffs are processed normally. This option affects file numbering with <b>-N</b> and file filtering with <b>-F</b>.</p>
<p><b>--addprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames in the output by <i>PREFIX</i>. This will override any individual settings specified with the <b>--addoldprefix</b> or <b>--addnewprefix</b> options.</p>
<p><b>--addoldprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for old or original files in the output by <i>PREFIX</i>.</p>
<p><b>--addnewprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for updated or new files in the output by <i>PREFIX</i>.</p>
<p><b>--as-numbered-lines</b>=before|after|original-before|original-after</p>
<p>Instead of a patch fragment, display the lines of the selected hunks with the line number of the file before (or after) the patch is applied, followed by a TAB character and a colon, at the beginning of each line. Each hunk except the first will have a line consisting of “...” before it.</p><p>The before and after options show line numbers adjusted for any skipped hunks. The original-before and original-after options show line numbers as they appear in the original diff, preserving the original line number context. This is useful for CI/CD systems that need to report errors on the exact line numbers from the original diff.</p> <p><b>--remove-timestamps</b></p>
<p>Do not include file timestamps in the output.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Always show non-diff lines in the output. By default, non-diff lines are only shown when excluding a filename pattern.</p>
<p><b>--clean</b></p>
<p>Always remove all non-diff lines from the output. Even when excluding a filename pattern.</p>
<p><b>--in-place</b></p>
<p>Write output to the original input files instead of standard output. This allows filtering multiple patch files without manual redirection loops.</p>
<p><b>-z</b>, <b>--decompress</b></p>
<p>Decompress files with extensions .gz and .bz2.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of filterdiff.</p>
<p><b>--list</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1) instead.</p>
<p><b>--grep</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1) instead.</p> <h2>EXAMPLES</h2>
<p>To see all patch hunks that affect the first five lines of a C file:</p>
 <pre>filterdiff -i '*.c' --lines=-5 &lt; patch</pre> <p>To see the first hunk of each file patch, use:</p>
 <pre>filterdiff -#1 patchfile</pre> <p>To see patches modifying a ChangeLog file in a subdirectory, use:</p>
 <pre>filterdiff -p1 Changelog</pre> <p>To see the complete patches for each patch that modifies line 1 of the original file, use:</p>
 <pre>filterdiff --lines=1 patchfile | lsdiff | \
  xargs -rn1 filterdiff patchfile -i</pre> <p>To see all but the first hunk of a particular patch, you might use:</p>
 <pre>filterdiff -p1 -i file.c -#2- foo-patch</pre> <p>If you have a very specific list of hunks in a patch that you want to see, list them:</p>
 <pre>filterdiff -#1,2,5-8,10,12,27-</pre> <p>To see the lines of the files that would be patched as they will appear after the patch is applied, use:</p>
 <pre>filterdiff --as-numbered-lines=after patch.file</pre> <p>You can see the same context before the patch is applied with:</p>
 <pre>filterdiff --as-numbered-lines=before
patch.file</pre> <p>For CI/CD systems that need line numbers matching the original diff context (useful for error reporting), use the original-* variants:</p>
 <pre>filterdiff --as-numbered-lines=original-after patch.file</pre> <p>Filterdiff can also be used to convert between unified and context format diffs:</p>
 <pre>filterdiff -v --format=unified context.diff</pre> <p>Git format diffs are fully supported, including binary files, file renames, and permission mode changes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1), <b><a href="/docs/linux/man/1-grepdiff/">grepdiff</a></b>(1), <b>patchview</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

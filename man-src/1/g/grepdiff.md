---

title: "grepdiff(1)"
name: "grepdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grepdiff/"
description: "grepdiff – show files modified by a diff containing a regex"
---

<p>grepdiff – show files modified by a diff containing a regex</p> <h2>SYNOPSIS</h2>
<p>grepdiff [[-n] | [--line-number]] [[-N] | [--number-files]] [[-p n] | [--strip-match=n]] [--strip=n] [--git-prefixes=strip|keep] [--git-extended-diffs=exclude|include] [--addprefix=PREFIX] [--addoldprefix=PREFIX] [--addnewprefix=PREFIX] [[-s] | [--status]] [--empty-files-as-absent] [[-i PATTERN] | [--include=PATTERN]] [[-I FILE] | [--include-from-file=FILE]] [[-x PATTERN] | [--exclude=PATTERN]] [[-X FILE] | [--exclude-from-file=FILE]] [[-# RANGE] | [--hunks=RANGE]] [--lines=RANGE] [[-FRANGE] | [--files=RANGE]] [--annotate] [--as-numbered-lines=WHEN] [--format=FORMAT] [--remove-timestamps] [[-v] | [--verbose]] [[-z] | [--decompress]] [[-E] | [--extended-regexp]] [[-H] | [--with-filename]] [[-h] | [--no-filename]] [--output-matching=WHAT] [--only-match=WHAT] {[REGEX] | [-f FILE]} [file...]</p><p>grepdiff {[--help] | [--version] | [--list] | [--filter ...]}</p><h2>DESCRIPTION</h2>
<p>For each file modified by a patch, if the patch hunk contains the <i>REGEX</i> then the file's name is printed.</p>
<p>The regular expression is treated as POSIX Basic Regular Expression syntax, unless the <b>-E</b> option is given in which case POSIX Extended Regular Expression syntax is used. When compiled with PCRE2 support, PCRE regular expressions are used instead of POSIX regular expressions, and the <b>-E</b> option has no effect since PCRE already supports extended regular expression features by default.</p>
<p>You can use unified, context, and Git format diffs with this program. Git format includes support for binary files, file renames, permission mode changes, and other Git-specific diff features.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--line-number</b></p>
<p>Display the line number that each patch begins at. If verbose output is requested, each matching hunk is listed as well.</p><p>For a description of the output format see <b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1).</p> <p><b>-N</b>, <b>--number-files</b></p>
<p>File numbers are listed, beginning at 1, before each filename.</p>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When matching, ignore the first <i>n</i> components of the pathname.</p>
<p><b>--strip</b>=<i>n</i></p>
<p>Remove the first <i>n</i> components of the pathname before displaying it.</p>
<p><b>--git-prefixes</b>=<i>strip|keep</i></p>
<p>How to handle a/ and b/ prefixes in Git diff filenames. With strip, removes the prefixes both for filename matching (when using <b>-i</b> and <b>-x</b> options) and for filename output (similar to <b>--strip</b>). With keep (default), preserves existing behavior. Applies to both Git-specific diffs (binary files, renames, mode changes) and traditional diffs when part of a Git patch. Note: With keep, copy and rename operations are treated as if they had a/ and b/ prefixes for consistency with other Git operations. The default will change to strip in version 0.5.0.</p>
<p><b>--git-extended-diffs</b>=<i>exclude|include</i></p>
<p>Controls whether to process Git diffs without traditional content hunks. This includes renames, copies, mode-only changes, and binary files. With exclude (default in 0.4.x), these diffs are skipped. With include (default in 0.5.0+), these diffs are processed normally. This option affects file numbering with <b>-N</b> and file filtering with <b>-F</b>.</p>
<p><b>--addprefix</b>=<i>PREFIX</i></p>
<p>Prefix the pathname with <i>PREFIX</i> before displaying it. This will override any individual settings specified with the <b>--addoldprefix</b> or <b>--addnewprefix</b> options.</p>
<p><b>--addoldprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for old or original files in the output by <i>PREFIX</i>.</p>
<p><b>--addnewprefix</b>=<i>PREFIX</i></p>
<p>Prefix pathnames for updated or new files in the output by <i>PREFIX</i>.</p>
<p><b>-s</b></p>
<p>Show file additions, modifications and removals. A file addition is indicated by a “+”, a removal by a “-”, and a modification by a “!”.</p>
<p><b>--empty-files-as-absent</b></p>
<p>Treat empty files as absent when matching patterns.</p>
<p><b>-i</b><i>PATTERN</i>, <b>--include=</b><b></b><i>PATTERN</i></p>
<p>Include only files matching <i>PATTERN</i>.</p>
<p><b>-I</b><i>FILE</i>, <b>--include-from-file=</b><b></b><i>FILE</i></p>
<p>Include only files matching any pattern listed in <i>FILE</i>, one pattern per line. All other lines in the input are suppressed.</p>
<p><b>-x</b> <i>PATTERN</i> <b>--exclude=</b><b></b><i>PATTERN</i></p>
<p>Exclude files matching <i>PATTERN</i>.</p>
<p><b>-X</b><i>FILE</i>, <b>--exclude-from-file=</b><b></b><i>FILE</i></p>
<p>Exclude files matching any pattern listed in <i>FILE</i>, one pattern per line. All other lines in the input are displayed.</p>
<p><b>-#</b><i>RANGE</i>, <b>--hunks</b>=<i>RANGE</i></p>
<p>Only include hunks within the specified <i>RANGE</i>. Hunks are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>--lines</b>=<i>RANGE</i></p>
<p>Only list hunks that contain lines from the original file that lie within the specified <i>RANGE</i>. Lines are numbered from 1, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>-F</b>=<i>RANGE</i>, <b>--files</b>=<i>RANGE</i></p>
<p>Only list files indicated by the specified <i>RANGE</i>. Files are numbered from 1 in the order they appear in the patch input, and the range is a comma-separated list of numbers or “first-last” spans, optionally preceded by a modifier 'x' which inverts the entire range; either the first or the last in the span may be omitted to indicate no limit in that direction.</p>
<p><b>--annotate</b></p>
<p>Annotate each hunk with the filename and hunk number.</p>
<p><b>--as-numbered-lines</b>=before|after|original-before|original-after</p>
<p>Instead of a patch fragment, display the lines of the selected hunks with the line number of the file before (or after) the patch is applied, followed by a TAB character and a colon, at the beginning of each line. Each hunk except the first will have a line consisting of “...” before it.</p><p>The before and after options show line numbers adjusted for any skipped hunks. The original-before and original-after options show line numbers as they appear in the original diff, preserving the original line number context. This is useful for CI/CD systems that need to report errors on the exact line numbers from the original diff.</p> <p><b>--format</b>=unified|context</p>
<p>Use specified output format.</p>
<p><b>--remove-timestamps</b></p>
<p>Do not include file timestamps in the output.</p>
<p><b>-z</b>, <b>--decompress</b></p>
<p>Decompress files with extensions .gz and .bz2.</p>
<p><b>-E</b>, <b>--extended-regexp</b></p>
<p>Use POSIX Extended Regular Expression syntax. Note: when compiled with PCRE2 support, this option has no effect as PCRE regular expressions are used by default and already support extended regular expression features.</p>
<p><b>-H</b>, <b>--with-filename</b></p>
<p>Print the name of the patch file containing each match.</p>
<p><b>-h</b>, <b>--no-filename</b></p>
<p>Suppress the name of the patch file containing each match.</p>
<p><b>-f</b><i>FILE</i>, <b>--file=</b><b></b><i>FILE</i></p>
<p>Read regular expressions from <i>FILE</i>, one per line.</p>
<p><b>--output-matching</b>=hunk|file</p>
<p>Display the matching hunk-level or file-level diffs.</p>
<p><b>--only-match</b>=rem|removals|add|additions|mod|modifications|all</p>
<p>Limit regex matching to removals, additions, modifications or the whole hunk.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of grepdiff.</p>
<p><b>--filter</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1) instead.</p>
<p><b>--list</b></p>
<p>Behave like <b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1) instead.</p> <h2>EXAMPLES</h2>
<p>To quickly identify which files in a large patch contain memory allocation changes (useful for code review):</p>
 <pre>grepdiff &quot;malloc\|free\|realloc&quot; large-patch.diff</pre> <p>This shows only the filenames, giving you a quick overview without being overwhelmed by diff content.</p>
<p>To see the actual hunks containing the pattern:</p>
 <pre>grepdiff --output-matching=hunk &quot;malloc&quot; patch.diff</pre> <p>To see complete file diffs for files containing the pattern:</p>
 <pre>grepdiff --output-matching=file &quot;malloc&quot; patch.diff</pre> <p>For CI/CD systems that need line numbers matching the original diff context (useful for error reporting):</p>
 <pre>grepdiff pattern --output-matching=hunk \
  --as-numbered-lines=original-after patch.file</pre> <p>Git format diffs are fully supported. For example, to find files in a git patch that contain changes to malloc calls:</p>
 <pre>grepdiff &quot;malloc&quot; git-patch.patch</pre> <p>Note that grepdiff searches in the hunk content (the actual code changes), not in Git metadata like rename headers. Files with only renames or mode changes (no content hunks) won't be found even if the pattern appears in the Git headers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-filterdiff/">filterdiff</a></b>(1), <b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1), <b>patchview</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

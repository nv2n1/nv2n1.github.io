---

title: "interdiff(1)"
name: "interdiff"
section: "1"
letter: "i"
url: "/docs/linux/man/1-interdiff/"
description: "interdiff – show differences between two diff files"
---

<p>interdiff – show differences between two diff files</p> <h2>SYNOPSIS</h2>
<p>interdiff [[-p n] | [--strip-match=n]] [[-U n] | [--unified=n]] [[-d PAT] | [--drop-context=PAT]] [[-q] | [--quiet]] [[-z] | [--decompress]] [[-b] | [--ignore-space-change]] [[-B] | [--ignore-blank-lines]] [[-i] | [--ignore-case]] [[-w] | [--ignore-all-space]] [--color=WHEN] [[--interpolate] | [--combine] | [--flip]] [--no-revert-omitted] diff1 diff2</p><p>interdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>interdiff</b> creates a unified format diff that expresses the difference between two diffs. The diffs must both be relative to the same files. For best results, the diffs must have at least three lines of context.</p>
<p>To reverse a patch, use /dev/null for <i>diff2</i>.</p>
<p>To reduce the amount of context in a patch, use:</p>
 <pre>interdiff -U1 /dev/null patchfile</pre> <p>Since <b>interdiff</b> doesn't have the advantage of being able to look at the files that are to be modified, it has stricter requirements on the input format than <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) does. The output of GNU diff will be okay, even with extensions, but if you intend to use a hand-edited patch it might be wise to clean up the offsets and counts using <b><a href="/docs/linux/man/1-recountdiff/">recountdiff</a></b>(1) first.</p>
<p>Note, however, that the two patches must both be relative to the versions of the same original set of files.</p>
<p>The diffs may be in context format. The output, however, will be in unified format.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Ignored, for compatibility with older versions of interdiff. This option will go away soon.</p>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When comparing filenames, ignore the first <i>n</i> pathname components from both patches. (This is similar to the <b>-p</b> option to GNU <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1).) If this option is not specified, <b>interdiff</b> will automatically determine the optimal number of path components to strip by finding the smallest value where at least one file matches between the two patches.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quieter output. Don't emit rationale lines at the beginning of each patch.</p>
<p><b>-U</b><i>n</i>, <b>--unified=</b><b></b><i>n</i></p>
<p>Attempt to display <i>n</i> lines of context (requires at least <i>n</i> lines of context in both input files). (This is similar to the <b>-U</b> option to GNU <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1).)</p>
<p><b>-d</b><i>PATTERN</i>, <b>--drop-context=</b><b></b><i>PATTERN</i></p>
<p>Don't display any context on files that match the shell wildcard <i>PATTERN</i>. This option can be given multiple times.</p><p>Note that the interpretation of the shell wildcard pattern does not count slash characters or periods as special (in other words, no flags are given to <b>fnmatch</b>). This is so that “*/basename”-type patterns can be given without limiting the number of pathname components.</p> <p><b>-i</b>, <b>--ignore-case</b></p>
<p>Consider upper- and lower-case to be the same.</p>
<p><b>-w</b>, <b>--ignore-all-space</b></p>
<p>Ignore whitespace changes in patches. Also makes patch application ignore whitespace when reconstructing files.</p>
<p><b>-b</b>, <b>--ignore-space-change</b></p>
<p>Ignore changes in the amount of whitespace.</p>
<p><b>-B</b>, <b>--ignore-blank-lines</b></p>
<p>Ignore changes whose lines are all blank.</p>
<p><b>--color=</b><b></b><i>WHEN</i></p>
<p>colorize the output; <i>WHEN</i> can be 'never', 'always', or 'auto' (default: auto, use 'never' to disable)</p>
<p><b>-z</b>, <b>--decompress</b></p>
<p>Decompress files with extensions .gz and .bz2.</p>
<p><b>--interpolate</b></p>
<p>Run as “interdiff”. This is the default.</p>
<p><b>--combine</b></p>
<p>Run as “combinediff”. See <b><a href="/docs/linux/man/1-combinediff/">combinediff</a></b>(1) for more information about how the behaviour is altered in this mode.</p>
<p><b>--no-revert-omitted</b></p>
<p>(For interpolation mode only) When a file is changed by the first patch but not by the second, don't revert that change.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of interdiff.</p> <h2>EXAMPLES</h2>
<p>Basic usage:</p>
 <pre>interdiff -z 3.2pre1.patch.gz 3.2pre2.patch.gz</pre> <p>Reversing a patch:</p>
 <pre>interdiff patch /dev/null</pre> <p>Reversing part of a patch (and ignoring the rest):</p>
 <pre>filterdiff -i file.c patchfile | \
  interdiff /dev/stdin /dev/null</pre> <h2>BUGS</h2>
<p>There are currently no known bugs in interdiff; but there are some caveats. If you find a bug, please report it (along with a minimal test case) to Tim Waugh &lt;twaugh@redhat.com&gt;.</p>
<p>There are some sets of patches in which there is just not enough information to produce a proper interdiff. In this case, the strategy employed is to revert the original patch and apply the new patch. This, unfortunately, means that interdiffs are not guaranteed to be reversible.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-combinediff/">combinediff</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>
<p><b>Michael K. Johnson</b> &lt;johnsonm@redhat.com&gt;</p>
<p>Original man page contributor</p>

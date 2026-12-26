---

title: "combinediff(1)"
name: "combinediff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-combinediff/"
description: "combinediff – create a cumulative unified patch from two incremental patches"
---

<p>combinediff – create a cumulative unified patch from two incremental patches</p> <h2>SYNOPSIS</h2>
<p>combinediff [[-p n] | [--strip-match=n]] [[-U n] | [--unified=n]] [[-d PAT] | [--drop-context=PAT]] [[-q] | [--quiet]] [[-z] | [--decompress]] [[-b] | [--ignore-space-change]] [[-B] | [--ignore-blank-lines]] [[-i] | [--ignore-case]] [[-w] | [--ignore-all-space]] [--color=WHEN] [[--interpolate] | [--combine]] diff1 diff2</p><p>combinediff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p>combinediff creates a unified diff that expresses the sum of two diffs. The diff files must be listed in the order that they are to be applied. For best results, the diffs must have at least three lines of context.</p>
<p>Since <b>combinediff</b> doesn't have the advantage of being able to look at the files that are to be modified, it has stricter requirements on the input format than <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) does. The output of GNU diff will be okay, even with extensions, but if you intend to use a hand-edited patch it might be wise to clean up the offsets and counts using <b><a href="/docs/linux/man/1-recountdiff/">recountdiff</a></b>(1) first.</p>
<p>Note, however, that the two patches must be in strict incremental order. In other words, the second patch must be relative to the state of the original set of files after the first patch was applied.</p>
<p>The diffs may be in context format. The output, however, will be in unified format.</p> <h2>OPTIONS</h2>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When comparing filenames, ignore the first <i>n</i> pathname components from both patches. (This is similar to the <b>-p</b> option to GNU <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1).) If this option is not specified, <b>combinediff</b> will automatically determine the optimal number of path components to strip by finding the smallest value where at least one file matches between the two patches.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quieter output. Don't emit rationale lines at the beginning of each patch.</p>
<p><b>-U</b><i>n</i>, <b>--unified=</b><b></b><i>n</i></p>
<p>Attempt to display <i>n</i> lines of context (requires at least <i>n</i> lines of context in both input files). (This is similar to the <b>-U</b> option to GNU <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1).)</p>
<p><b>-d</b><i>pattern</i>, <b>--drop-context=</b><b></b><i>PATTERN</i></p>
<p>Don't display any context on files that match the shell wildcard <i>pattern</i>. This option can be given multiple times.</p><p>Note that the interpretation of the shell wildcard pattern does not count slash characters or periods as special (in other words, no flags are given to <b>fnmatch</b>). This is so that “*/basename”-type patterns can be given without limiting the number of pathname components.</p> <p><b>-i</b>, <b>--ignore-case</b></p>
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
<p>Run as “interdiff”. See <b><a href="/docs/linux/man/1-interdiff/">interdiff</a></b>(1) for more information about how the behaviour is altered in this mode.</p>
<p><b>--combine</b></p>
<p>Run as “combinediff”. This is the default.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of combinediff.</p> <h2>BUGS</h2>
<p>The <b>-U</b> option is a bit erratic: it can control the amount of context displayed for files that are modified in both patches, but not for files that only appear in one patch (which appear with the same amount of context in the output as in the input).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-interdiff/">interdiff</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

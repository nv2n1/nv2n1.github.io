---

title: "flipdiff(1)"
name: "flipdiff"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flipdiff/"
description: "flipdiff – exchange the order of two incremental patches"
---

<p>flipdiff – exchange the order of two incremental patches</p> <h2>SYNOPSIS</h2>
<p>flipdiff [[-p n] | [--strip-match=n]] [[-U n] | [--unified=n]] [[-d PAT] | [--drop-context=PAT]] [[-q] | [--quiet]] [[-z] | [--decompress]] [[-b] | [--ignore-space-change]] [[-B] | [--ignore-blank-lines]] [[-i] | [--ignore-case]] [[-w] | [--ignore-all-space]] [--color=WHEN] [--in-place] diff1 diff2</p><p>flipdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>flipdiff</b> exchanges the order of two patch files that apply one after the other. The patches must be “clean”: the context lines must match and there should be no mis-matched offsets.</p>
<p>The swapped patches are sent to standard output, with a marker line (“=== 8&lt; === cut here === 8&lt; ===”) between them, unless the <b>--in-place</b> option is passed. In that case, the output is written back to the original input files.</p> <h2>OPTIONS</h2>
<p><b>-p</b><i>n</i>, <b>--strip-match=</b><b></b><i>n</i></p>
<p>When comparing filenames, ignore the first <i>n</i> pathname components from both patches. (This is similar to the <b>-p</b> option to GNU <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1).) If this option is not specified, <b>flipdiff</b> will automatically determine the optimal number of path components to strip by finding the smallest value where at least one file matches between the two patches.</p>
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
<p><b>--in-place</b></p>
<p>Write output to the original input files.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of flipdiff.</p> <h2>LIMITATIONS</h2>
<p>This is only been very lightly tested, and may not even work. Using <b>--in-place</b> is not recommended at the moment.</p>
<p>There are some cases in which it is not possible to meaningfully flip patches without understanding the semantics of the content. This program only uses complete lines that appear at some stage during the application of the two patches, and never composes a line from parts.</p>
<p>Because of this, it is generally a good idea to read through the output to check that it makes sense.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

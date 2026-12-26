---

title: "unwrapdiff(1)"
name: "unwrapdiff"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unwrapdiff/"
description: "unwrapdiff – demangle word-wrapped patches"
---

<p>unwrapdiff – demangle word-wrapped patches</p> <h2>SYNOPSIS</h2>
<p>unwrapdiff [-v] [file...]</p><p>unwrapdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>unwrapdiff</b> demangles patches that have been word-wrapped, in an attempt to make them useful.</p>
<p>The corrected diff is sent to standard output. Note that you will probably need to use the <b>-l</b> option when applying the patch, in order to ignore any whitespace differences there may be.</p> <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Verbose operation. A list of lines that are modified in a way that might be wrong is sent to stderr.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of unwrapdiff.</p> <h2>LIMITATIONS</h2>
<p>Some heuristics are used to decide whether use a space to recombine a wrapped line, or just join them together. Currently this is done by comparing with last three characters of a line with the first two characters of its continuation, and using a space if any of them are different.</p>
<p>The patch needs to have been valid before being word-wrapped.</p>
<p>The last line of a hunk is nearly always ambiguous. If the next line begins “@@”, “Index: ”, “diff ” or “--- ” then it is taken to be complete; otherwise it is unwrapped using the next line.</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

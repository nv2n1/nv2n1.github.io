---

title: "recountdiff(1)"
name: "recountdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recountdiff/"
description: "recountdiff – recompute patch counts and offsets"
---

<p>recountdiff – recompute patch counts and offsets</p> <h2>SYNOPSIS</h2>
<p>recountdiff [file...]</p><p>recountdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>recountdiff</b> recomputes the counts and offsets in unified context diffs. It does this in two passes: first the counts are corrected by inspection of the actual patch lines, and then the offsets are adjusted according to the computed counts.</p>
<p>The corrected diff is sent to standard output.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of recountdiff.</p> <h2>LIMITATIONS</h2>
<p>There are some things that cannot be dealt with. If you have removed the first context line in a hunk, for example, there is no way for <b>recountdiff</b> to know that. For more precise fixing up, use <b><a href="/docs/linux/man/1-rediff/">rediff</a></b>(1), which uses the original and modified diffs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rediff/">rediff</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

---

title: "editdiff(1)"
name: "editdiff"
section: "1"
letter: "e"
url: "/docs/linux/man/1-editdiff/"
description: "rediff, editdiff – fix offsets and counts of a hand-edited diff"
---

<p>rediff, editdiff – fix offsets and counts of a hand-edited diff</p> <h2>SYNOPSIS</h2>
<p>rediff [--in-place] ORIGINAL EDITED</p><p>rediff [--in-place] EDITED</p><p>rediff {[--help] | [--version]}</p><p>editdiff FILE</p><p>editdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p>You can use rediff to correct a hand-edited unified diff. Take a copy of the diff you want to edit, and edit it without changing any offsets or counts (the lines that begin “@@”). Then run rediff, telling it the name of the original diff file and the name of the one you have edited, and it will output the edited diff file but with corrected offsets and counts.</p>
<p>A small script, editdiff, is provided for editing a diff file in-place.</p>
<p>The types of changes that are currently handled are:</p>

<p>•Modifying the text of any file content line (of course).</p>

<p>•Adding new line insertions or deletions.</p>

<p>•Adding, changing or removing context lines. Lines at the context horizon are dealt with by adjusting the offset and/or count.</p>

<p>•Adding a single hunk (@@-prefixed section).</p>

<p>•Removing multiple hunk (@@-prefixed sections).</p>
<p>Alternatively, if only one argument is provided, it is taken to be the edited file and the counts and offsets are adjusted as appropriate. Some assumptions are made when used in this mode. See <b><a href="/docs/linux/man/1-recountdiff/">recountdiff</a></b>(1) for more information.</p> <h2>OPTIONS</h2>
<p><b>--in-place</b></p>
<p>Write output to the original edited file instead of standard output. When used with two arguments, the result is written back to the EDITED file.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of rediff.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-interdiff/">interdiff</a></b>(1), <b><a href="/docs/linux/man/1-recountdiff/">recountdiff</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

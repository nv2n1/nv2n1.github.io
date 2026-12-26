---

title: "splitdiff(1)"
name: "splitdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitdiff/"
description: "splitdiff – separate out incremental patches"
---

<p>splitdiff – separate out incremental patches</p> <h2>SYNOPSIS</h2>
<p>splitdiff [-a] [-d] [-D dir] [-p n] [-E] [file]</p><p>splitdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p>If you have a patch file composed of several incremental patches, you can use splitdiff to separate them out. You may want to do this in preparation for re-combining them with <b><a href="/docs/linux/man/1-combinediff/">combinediff</a></b>(1).</p>
<p>The effect of running splitdiff is to separate its input into a set of output files, with no output file patching the same file more than once.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Split out every single file-level patch.</p>
<p><b>-d</b></p>
<p>Create file names such as a_b.c.patch for a patch that modifies a/b.c.</p>
<p><b>-D</b> <i>dir</i></p>
<p>Write output files into subdirectory <i>dir</i>. Implies <b>-d</b>.</p>
<p><b>-p</b> <i>n</i></p>
<p>Strip the first <i>n</i> components of the pathname to aid comparisons.</p>
<p><b>-E</b></p>
<p>Don't use .patch filename extension when writing output files.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of splitdiff.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-combinediff/">combinediff</a></b>(1), <b><a href="/docs/linux/man/1-lsdiff/">lsdiff</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>

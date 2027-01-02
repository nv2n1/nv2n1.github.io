---
title: "bup-validate-ref-links(1)"
name: "bup-validate-ref-links"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-validate-ref-links/"
description: "bup-validate-ref-links – check repository refs for links to missing objects"
---

<p>bup-validate-ref-links – check repository refs for links to missing objects</p> <h2>SYNOPSIS</h2>
<pre><code>bup validate-ref-links [ref...]</code></pre><h2>DESCRIPTION</h2>
<p>bup validate-ref-links checks repository references (e.g. saves) for commits or subtrees that refer to missing objects and reports the paths to any found. If no <i>ref</i>s are provided, checks all refs, otherwise only checks those specified.</p>
<p>This command can also be used to validate a save more quickly than attempting a restore or joining the save to /dev/null, and much more quickly for multiple related saves, though it only checks for the existence of the leaf (blob) data, it does not attempt to read that data.</p>
<p>At the moment, the broken path information is only logged to standard error, and is not well specified (i.e. suitable for inspection, but not parsing).</p>
<p>Also note that the current implementation may not report all paths to a given missing object because it only examines each unique tree or commit object once, no matter how often it appears within the refs being examined. This means that in order to find every broken save, you would need to run the command separately for each ref, which is likely to be much more expensive than a combined run because it can’t skip subtrees that it has encountered before.</p> <h2>EXIT STATUS</h2>
<p>The exit status will be 1 if any broken links are found, 0 if none are found, and some other positive integer for other failures.</p> <h2>SEE ALSO</h2>
<p>bup-fsck(1), bup-join(1), bup-restore(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>

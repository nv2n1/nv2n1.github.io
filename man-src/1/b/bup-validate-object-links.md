---
title: "bup-validate-object-links(1)"
name: "bup-validate-object-links"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-validate-object-links/"
description: "bup-validate-object-links – scan the repository for broken object links"
---

<p>bup-validate-object-links – scan the repository for broken object links</p> <h2>SYNOPSIS</h2>
<pre><code>bup validate-object-links</code></pre><h2>DESCRIPTION</h2>
<p>bup validate-object-links scans the objects in the repository for and reports any “broken links” it finds, i.e. any links from a tree or commit in the repository to an object that doesn’t exist. Currently, it doesn’t include “loose objects” (those not in packfiles – which git may create, but bup doesn’t), and it can’t handle tag objects (which bup also doesn’t create).</p>
<p>Whenever a broken link (missing reference) is found, an ASCII encoded line formatted like this will be printed to standard output:</p>
<dl> 
 
<dd> <pre>no MISSING_HASH for PARENT_HASH
    </pre> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 1 if any broken links are found, 0 if none are found, and some other positive integer for other failures.</p> <h2>SEE ALSO</h2>
<p>bup-fsck(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>

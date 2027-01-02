---
title: "reapr-facheck(1)"
name: "reapr-facheck"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-facheck/"
description: "reapr-facheck – checks IDs in fasta file"
---

<p>reapr-facheck – checks IDs in fasta file</p> <h2>SYNOPSIS</h2>
<pre><code>reapr facheck &lt;in.fa&gt; [out_prefix]</code></pre><h2>DESCRIPTION</h2>
<p>Checks that the names in the fasta file are ok. Things like trailing whitespace or characters (|':-) could break the pipeline.</p>
<p>If out_prefix is not given, it will die when a bad ID is found. No output means everything is OK.</p>
<p>If out_prefix is given, writes a new fasta file out_prefix.fa with new names, and out_prefix.info which has the mapping from old name to new name.</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>

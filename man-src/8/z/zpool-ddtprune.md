---
title: "zpool-ddtprune(8)"
name: "zpool-ddtprune"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-ddtprune/"
description: "zpool-ddtprune – Prunes the oldest entries from the single reference dedup table(s)"
---

<p><code>zpool-ddtprune</code> – Prunes the oldest entries from the single reference dedup table(s)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>ddtprune</code> <code>-d</code> <var>days</var> | <code>-p</code> <var>percentage</var> <var>pool</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command prunes older unique entries from the dedup table. As a complement to the dedup quota feature, <b>ddtprune</b> allows removal of older non-duplicate entries to make room for newer duplicate entries.</p>
<p>The amount to prune can be based on a target percentage of the unique entries or based on the age (i.e., every unique entry older than N days).</p> <h2>SEE ALSO</h2>
<p>zdb(8), zpool-status(8)</p>

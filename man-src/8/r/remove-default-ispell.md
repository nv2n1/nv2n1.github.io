---
title: "remove-default-ispell(8)"
name: "remove-default-ispell"
section: "8"
letter: "r"
url: "/docs/linux/man/8-remove-default-ispell/"
description: "remove-default-ispell – remove default ispell dictionary"
---

<p>remove-default-ispell – remove default ispell dictionary</p> <h2>SYNOPSIS</h2>
<pre><code> remove-default-ispell &lt;package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Not to be used from the command line unless you know very well what you are doing.</p>
<p>When called from package postrm, this program will take care of removing the entries associated to a ispell package from the dictionaries-common database and call for the new selection if it was the default one.</p> <h2>SEE ALSO</h2>
<p>The dictionaries-common policy document</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere</p>

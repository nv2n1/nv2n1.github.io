---
title: "remove-default-wordlist(8)"
name: "remove-default-wordlist"
section: "8"
letter: "r"
url: "/docs/linux/man/8-remove-default-wordlist/"
description: "remove-default-wordlist – remove default wordlist"
---

<p>remove-default-wordlist – remove default wordlist</p> <h2>SYNOPSIS</h2>
<pre><code> remove-default-wordlist &lt;package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Not to be used from the command line unless you know very well what you are doing.</p>
<p>When called from package postrm, this program will take care of removing the entries associated to a wordlist package from the dictionaries-common database and call for the new selection if it was the default one.</p> <h2>SEE ALSO</h2>
<p>The dictionaries-common policy document</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere</p>

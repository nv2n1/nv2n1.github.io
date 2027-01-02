---
title: "genpolbools(8)"
name: "genpolbools"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genpolbools/"
description: "genpolbools – Rewrite a binary policy with different boolean settings"
---

<p>genpolbools – Rewrite a binary policy with different boolean settings</p> <h2>SYNOPSIS</h2>
<pre><code>genpolbools oldpolicy booleans newpolicy</code></pre><h2>DESCRIPTION</h2>
<p><b>genpolbools</b> rewrites an existing binary policy with different boolean settings, generating a new binary policy. The booleans file specifies the different boolean settings using name=value lines, where value can be 0 or false to disable the boolean or 1 or true to enable it.</p>

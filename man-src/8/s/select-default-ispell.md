---
title: "select-default-ispell(8)"
name: "select-default-ispell"
section: "8"
letter: "s"
url: "/docs/linux/man/8-select-default-ispell/"
description: "select-default-ispell"
---

<pre>    select-default-ispell - select default ispell dictionary
</pre> <h2>SYNOPSIS</h2>
<pre><code> select-default-ispell [options]
  Options (all long only options):
    --set-default='regexp' Try 'regexp' to get a single match and set
                           it as default. Fail otherwise.
    --show-choices         Show available choices to STDERR and exit.
    --debug                Enable debug mode</code></pre><h2>DESCRIPTION</h2>
<p>This program is responsible for selecting default ispell dictionary.</p>
<p>If <b>--show-choices</b> is used will just output a list of available choices to STDERR and exit. STDOUT cannot be used, this program loads <b>debconf</b> and <b>debconf</b> captures STDOUT.</p>
<p>If <b>--set-default</b> is used, program will try to get a single regexp match from available choices, failing if not. Will try case dependent match first, then case independent.</p>
<p>If <b>--set-default</b> is not used this program will make debconf always ask the shared question about the default ispell dictionary to be used in your system according to the installed ones.</p>
<p>In both cases, will do the appropriate settings if needed.</p>
<p>Calls internally <b>update-default-ispell</b>.</p> <h2>SEE ALSO</h2>
<p>The dictionaries-common policy document</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere, Agustin Martin</p>

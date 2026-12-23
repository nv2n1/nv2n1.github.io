---

title: "cd-create-profile(1)"
name: "cd-create-profile"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-create-profile/"
description: "cd-create-profile – Color Manager Profile Creation Tool"
---

<p>cd-create-profile – Color Manager Profile Creation Tool</p> <h2>SYNOPSIS</h2>
<pre><code>cd-create-profile [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cd-create-profile</b> command.</p>
<p><b>cd-create-profile</b> allows an administrator to create ICC profiles on their system.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (‘-’). A summary of options is included below.</p>
<p><b>--help</b></p>
<p>Show summary of options.</p>
<p><b>--description (optional)</b></p>
<p>Sets the profile description.</p>
<p><b>--copyright (optional)</b></p>
<p>Sets the profile copyright.</p>
<p><b>--model (optional)</b></p>
<p>Sets the profile model.</p>
<p><b>--manufacturer (optional)</b></p>
<p>Sets the profile manufacturer.</p>
<p><b>--srgb-palette</b></p>
<p>Specifies a comma separated values file that is used for the named color.</p><p>The format of the CSV file must be &quot;Color Name&quot;,0-255(red),0-255(green),0-255(blue).</p> <p><b>--output</b></p>
<p>Specifies the output ICC filename.</p>
<p><b>--nc-prefix (optional)</b></p>
<p>Specifies the named color palette prefix.</p>
<p><b>--nc-suffix (optional)</b></p>
<p>Specifies the named color palette suffix.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Richard Hughes &lt;richard@hughsie.com&gt;.</p>

---

title: "cd-create-profile(1)"
name: "cd-create-profile"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-create-profile/"
description: "cd-create-profile – Color Manager Profile Creation Tool"
---

<p> cd-create-profile &#8211; Color Manager Profile Creation Tool </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>cd-create-profile</code> [<code>--verbose</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>This manual page documents briefly the <code>cd-create-profile</code> command. </dd>
<p> <code>cd-create-profile</code> allows an administrator to create ICC profiles on their system.</p>
<h2>OPTIONS</h2>
<p> This program follows the usual GNU command line syntax, with long options starting with two dashes (&#8216;-&#8216;). A summary of options is included below. </p>
<p> <code>--help</code></p>
<dl>
<dd> Show summary of options.</dd></dl>
<p> <code>--description (optional)</code></p>
<dl>
<dd> Sets the profile description.</dd></dl>
<p> <code>--copyright (optional)</code></p>
<dl>
<dd> Sets the profile copyright.</dd></dl>
<p> <code>--model (optional)</code></p>
<dl>
<dd> Sets the profile model.</dd></dl>
<p> <code>--manufacturer (optional)</code></p>
<dl>
<dd> Sets the profile manufacturer.</dd></dl>
<p> <code>--srgb-palette</code></p>
<dl>
<dd> Specifies a comma separated values file that is used for the named color. </dd>
<p> The format of the CSV file must be &quot;Color Name&quot;,0-255(red),0-255(green),0-255(blue).</dl>
<p> <code>--output</code></p>
<dl>
<dd> Specifies the output ICC filename.</dd></dl>
<p> <code>--nc-prefix (optional)</code></p>
<dl>
<dd> Specifies the named color palette prefix.</dd></dl>
<p> <code>--nc-suffix (optional)</code></p>
<dl>
<dd> Specifies the named color palette suffix.</dd></dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Richard Hughes &lt;richard [at] hughsie.com&gt;. </p>

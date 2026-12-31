---

title: "gtk-builder-tool(1)"
name: "gtk-builder-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk-builder-tool/"
description: "gtk-builder-tool – GtkBuilder file utility"
---

<p>gtk-builder-tool – GtkBuilder file utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk-builder-tool [COMMAND] [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk-builder-tool</b> can perform various operations on GtkBuilder .ui files.</p>
<p>You should always test the modified .ui files produced by gtk-builder-tool before using them in production.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>validate</b></p>
<p>Validates the .ui file and report errors to stderr.</p>
<p><b>simplify</b></p>
<p>Simplifies the .ui file by removing properties that are set to their default values and write the resulting XML to stdout, or back to the input file.</p>
<p><b>enumerate</b></p>
<p>Lists all the named objects that are created in the .ui file.</p>
<p><b>preview</b></p>
<p>Preview the .ui file. This command accepts options to specify the ID of an object and a .css file to use.</p> <h2>SIMPLIFY OPTIONS</h2>
<p>The <b>simplify</b> command accepts the following options:</p>
<p><b>--replace</b></p>
<p>Write the content back to the .ui file instead of stdout.</p> <h2>PREVIEW OPTIONS</h2>
<p>The <b>preview</b> command accepts the following options:</p>
<p><b>--id=</b><b>ID</b></p>
<p>The ID of the object to preview. If not specified, gtk-builder-tool will choose a suitable object on its own.</p>
<p><b>--css=</b><b>FILE</b></p>
<p>Load style information from the given .css file.</p>

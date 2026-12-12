---

title: "gtk-builder-tool(1)"
name: "gtk-builder-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk-builder-tool/"
description: "gtk-builder-tool – GtkBuilder file utility"
---

<p> gtk-builder-tool &#8211; GtkBuilder file utility </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gtk-builder-tool</code> [<i>COMMAND</i>] [<i>OPTION</i>&#8230;] <i>FILE</i></dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>gtk-builder-tool</code></p>
<dd>can perform various operations on GtkBuilder .ui files. </dd>
<p> You should always test the modified .ui files produced by gtk-builder-tool before using them in production.</p>
<h2>COMMANDS</h2>
<p> The following commands are understood: </p>
<p> <code>validate</code></p>
<dl>
<dd> Validates the .ui file and report errors to stderr.</dd></dl>
<p> <code>simplify</code></p>
<dl>
<dd> Simplifies the .ui file by removing properties that are set to their default values and write the resulting XML to stdout, or back to the input file.</dd></dl>
<p> <code>enumerate</code></p>
<dl>
<dd> Lists all the named objects that are created in the .ui file.</dd></dl>
<p> <code>preview</code></p>
<dl>
<dd> Preview the .ui file. This command accepts options to specify the ID of an object and a .css file to use.</dd></dl>
<h2>SIMPLIFY OPTIONS</h2>
<p> The <code>simplify</code> command accepts the following options: </p>
<p> <code>--replace</code></p>
<dl>
<dd> Write the content back to the .ui file instead of stdout.</dd></dl>
<h2>PREVIEW OPTIONS</h2>
<p> The <code>preview</code> command accepts the following options: </p>
<p> <code>--id=</code><code>ID</code></p>
<dl>
<dd> The ID of the object to preview. If not specified, gtk-builder-tool will choose a suitable object on its own.</dd></dl>
<p> <code>--css=</code><code>FILE</code></p>
<dl>
<dd> Load style information from the given .css file.</dd></dl>

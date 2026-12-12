---

title: "glade-previewer(1)"
name: "glade-previewer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glade-previewer/"
description: "glade-previewer – Preview glade user interface definitions"
---

<p> glade-previewer &#8211; Preview glade user interface definitions </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>glade-previewer </code><code>[OPTION&#8230;]</code></dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>glade-previewer</code></p>
<dd>is a tool that can load and display a User Interface that has been defined with glade. glade itself uses glade-previewer, but it can also be used as a standalone utility.</dd>
<h2>OPTIONS</h2>
<p> The following options can be specified: </p>
<p> <code>-f FILENAME</code>, <code>--filename=FILENAME</code></p>
<dl>
<dd> Name of the file to preview.</dd></dl>
<p> <code>-t TOPLEVEL</code>, <code>--toplevel=TOPLEVEL</code></p>
<dl>
<dd> Name of the toplevel to preview.</dd></dl>
<p> <code>-l</code>, <code>--listen</code></p>
<dl>
<dd> Listen on standard input.</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Output version information and exit.</dd></dl>
<p> <code>--display=DISPLAY</code></p>
<dl>
<dd> X display to use.</dd></dl>
<p> One of the <code>--filename</code> or <code>--listen</code> options has to be specified.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-glade/">glade</a></code>(1) </p>

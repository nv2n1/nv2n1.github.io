---

title: "json-glib-format(1)"
name: "json-glib-format"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json-glib-format/"
description: "json-glib-format – JSON-GLib formatting tool"
---

<p> json-glib-format &#8211; JSON-GLib formatting tool </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>json-glib-format</code> [<code>-h</code>,&nbsp;<code>--help</code>] [<code>--prettify</code>] [<code>--indent-spaces</code>&nbsp;<i>SPACES</i>] URI [URI&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>json-glib-format</code></p>
<dd>offers a simple command line interface to format JSON data. It reads a list or URIs, applies the spacified formatting rules on the JSON data, and outputs the formatted JSON to the standard output. </dd>
<p> The resources to operate on are specified by the <i>URI</i> argument.</p>
<h2>COMMANDS</h2>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Prints help and exits.</dd></dl>
<p> <code>-p</code>, <code>--prettify</code></p>
<dl>
<dd> Prettifies the output, by adding spaces and indentation. This argument is useful to improve the readability of JSON data, at the expense of its size.</dd></dl>
<p> <code>--indent-spaces</code> <i>SPACES</i></p>
<dl>
<dd> Changes the number of spaces using to indent the JSON data from the default of 2. This argument is only considered if <code>--prettify</code> is used.</dd></dl>

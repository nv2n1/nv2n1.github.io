---

title: "json-glib-format(1)"
name: "json-glib-format"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json-glib-format/"
description: "json-glib-format – JSON Formatting Tool"
---

<p>json-glib-format - JSON Formatting Tool</p> <h2>SYNOPSIS</h2>
<pre><code>json-glib-format [OPTIONS...] &lt;FILE&gt; [&lt;FILE&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>json-glib-format</b> offers a simple command line interface to format JSON data. It reads a list or URIs, applies the spacified formatting rules on the JSON data, and outputs the formatted JSON to the standard output or to a file.</p>
<p>The resources to operate on are specified by the <b>FILE</b> argument.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p> <p>Print a help message and exit.</p><p><b>--output=FILE</b></p> <p>Redirects the output to <b>FILE</b> instead of using the standard output.</p><p><b>-p, --prettify</b></p> <p>Prettifies the output, by adding spaces and indentation. This argument is useful to improve the readability of JSON data, at the expense of its size.</p><p><b>--indent-spaces=SPACES</b></p> <p>Changes the number of spaces using to indent the JSON data from the default of 2. This argument is only considered if <b>--prettify</b> is used.</p><h2>SEE ALSO</h2> <ul> <li>JSON-GLib &lt;https://gitlab.gnome.org/GNOME/json-glib&gt;</li> <li><b><a href="/docs/linux/man/1-json-glib-validate/">json-glib-validate</a>(1)</b></li>
</ul><h2>Author</h2>
<p>Emmanuele Bassi</p>

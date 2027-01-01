---

title: "json-glib-validate(1)"
name: "json-glib-validate"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json-glib-validate/"
description: "json-glib-validate – JSON Validation Tool"
---

<p>json-glib-validate - JSON Validation Tool</p> <h2>SYNOPSIS</h2>
<pre><code>json-glib-validate [OPTIONS...] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>json-glib-validate</b> offers a simple command line interface to validate JSON data. It lets you list URIs that point to JSON data and checks that the data conforms to the JSON syntax.</p>
<p>The resources to operate on are specified by the <b>FILE</b> argument.</p>
<p>If the JSON data is valid, <b>json-glib-validate</b> will terminate with an exit code of 0; if the data is invalid, an error will be printed on <b>stderr</b> and <b>json-glib-validate</b> will terminate with a nonzero exit code.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p> <p>Print a help message and exit.</p><h2>EXIT STATUS</h2> <ul> <li><b>0</b> Validation successful.</li> <li><b>1</b> Validation error.</li>
</ul><h2>SEE ALSO</h2> <ul> <li>JSON-GLib &lt;https://gitlab.gnome.org/GNOME/json-glib&gt;</li> <li><b><a href="/docs/linux/man/1-json-glib-format/">json-glib-format</a>(1)</b></li>
</ul><h2>Author</h2>
<p>Emmanuele Bassi</p>

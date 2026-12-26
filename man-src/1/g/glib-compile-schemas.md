---

title: "glib-compile-schemas(1)"
name: "glib-compile-schemas"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glib-compile-schemas/"
description: "glib-compile-schemas – GSettings schema compiler"
---

<p>glib-compile-schemas - GSettings schema compiler</p> <h2>SYNOPSIS</h2>
<pre><code>glib-compile-schemas [OPTION…] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p><b>glib-compile-schemas</b> compiles all the GSettings XML schema files in <b>DIRECTORY</b> into a binary file with the name <b>gschemas.compiled</b> that can be used by <b>GSettings</b>. The XML schema files must have the filename extension <b>.gschema.xml</b>. For a detailed description of the XML file format, see the <b>GSettings</b> documentation.</p>
<p>At runtime, GSettings looks for schemas in the <b>glib-2.0/schemas</b> subdirectories of all directories specified in the <b>XDG_DATA_DIRS</b> and <b>XDG_DATA_HOME</b> environment variables. The usual location to install schema files is <b>/usr/share/glib-2.0/schemas</b>.</p>
<p>In addition to schema files, <b>glib-compile-schemas</b> reads ‘vendor override’ files, which are key files that can override default values for keys in the schemas. The group names in the key files are the schema ID, and the values are written in serialized GVariant form. Vendor override files must have the filename extension <b>.gschema.override</b>.</p>
<p>By convention, vendor override files begin with <b>nn_</b> where <b>nn</b> is a number from 00 to 99. Higher numbered files have higher priority (e.g. if the same override is made in a file numbered 10 and then again in a file numbered 20, the override from 20 will take precedence).</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p> <p>Print help and exit.</p><p><b>--version</b></p> <p>Print program version and exit.</p><p><b>--targetdir &lt;TARGET&gt;</b></p> <p>Store <b>gschemas.compiled</b> in the <b>TARGET</b> directory instead of <b>DIRECTORY</b>.</p><p><b>--strict</b></p> <p>Abort on any errors in schemas. Without this option, faulty schema files are simply omitted from the resulting compiled schema.</p><p><b>--dry-run</b></p> <p>Don’t write <b>gschemas.compiled</b>. This option can be used to check <b>.gschema.xml</b> sources for errors.</p><p><b>--allow-any-name</b></p> <p>Do not enforce restrictions on key names. Note that this option is purely to facility the transition from GConf, and will be removed at some time in the future.</p>

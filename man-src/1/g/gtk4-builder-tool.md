---

title: "gtk4-builder-tool(1)"
name: "gtk4-builder-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk4-builder-tool/"
description: "gtk4-builder-tool – GtkBuilder File Utility"
---

<p>gtk4-builder-tool - GtkBuilder File Utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk4-builder-tool &lt;COMMAND&gt; [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool validate [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool enumerate [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool simplify [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool preview [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool render [OPTIONS...] &lt;FILE&gt;
gtk4-builder-tool screenshot [OPTIONS...] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk4-builder-tool</b> can perform various operations on GtkBuilder UI definition files.</p> <h2>COMMANDS</h2> <h3>Validation</h3>
<p>The <b>validate</b> command validates the given UI definition file and reports errors to <b>stderr</b>.</p>
<p>Note that there are limitations to the validation that can be done for templates, since they are closely tied to the class_init function they are used in. If your UI file uses types from third-party libraries, it may help to add those libraries to the <i>LD_PRELOAD</i> environment variable.</p>
<p><b>--deprecations</b></p> <p>Warn about uses of deprecated types in the UI definition file.</p><h3>Enumeration</h3>
<p>The <b>enumerate</b> command prints all the named objects that are present in the UI definition file.</p>
<p><b>--callbacks</b></p> <p>Print the names of callbacks as well.</p><h3>Preview</h3>
<p>The <b>preview</b> command displays the UI definition file.</p>
<p>This command accepts options to specify the ID of the toplevel object and a CSS file to use.</p>
<p><b>--id=ID</b></p> <p>The ID of the object to preview. If not specified, gtk4-builder-tool will choose a suitable object on its own.</p><p><b>--css=FILE</b></p> <p>Load style information from the given CSS file.</p><h3>Render</h3>
<p>The <b>render</b> command saves a rendering of the UI definition file as a png image or node file. The name of the file to write can be specified as a second FILE argument.</p>
<p>This command accepts options to specify the ID of the toplevel object and a CSS file to use.</p>
<p><b>--id=ID</b></p> <p>The ID of the object to preview. If not specified, gtk4-builder-tool will choose a suitable object on its own.</p><p><b>--css=FILE</b></p> <p>Load style information from the given CSS file.</p><p><b>--node</b></p> <p>Write a serialized node file instead of a png image.</p><p><b>--force</b></p> <p>Overwrite an existing file.</p><h3>Screenshot</h3>
<p>The <b>screenshot</b> command is an alias for <b>render</b>.</p> <h3>Simplification</h3>
<p>The <b>simplify</b> command simplifies the UI definition file by removing properties that are set to their default values and writes the resulting XML to the standard output, or back to the input file.</p>
<p>When the <b>--3to4</b> option is specified, the <b>simplify</b> command interprets the input as a GTK 3 UI definuition file and attempts to convert it to GTK 4 equivalents. It performs various conversions, such as renaming properties, translating child properties to layout properties, rewriting the setup for GtkNotebook, GtkStack, GtkAssistant or changing toolbars into boxes.</p>
<p>You should always test the modified UI definition files produced by gtk4-builder-tool before using them in production.</p>
<p>Note in particular that the conversion done with <b>--3to4</b> is meant as a starting point for a port from GTK 3 to GTK 4. It is expected that you will have to do manual fixups after the initial conversion.</p>
<p><b>--replace</b></p> <p>Write the content back to the UI definition file instead of using the standard output.</p><p><b>--3to4</b></p> <p>Transform a GTK 3 UI definition file to the equivalent GTK 4 definitions.</p>

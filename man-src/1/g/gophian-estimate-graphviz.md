---
title: "gophian-estimate-graphviz(1)"
name: "gophian-estimate-graphviz"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian-estimate-graphviz/"
description: "gophian-estimate-graphviz – Visualize the dependency tree of a given Go package"
---

<p>gophian-estimate-graphviz – Visualize the dependency tree of a given Go package</p> <h2>SYNOPSIS</h2>
<pre><code>gophian estimate-graphviz &lt;IMPORTPATH&gt; [SOURCE_OUTPUT] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This subcommand is only available when python3-graphviz is installed.</p>
<p>This subcommand recursively finds all dependencies of a given package and checks if they are packaged in Debian, producing a dependency tree using Graphviz showing dependencies that are available as Debian packages and which are not. This is useful for large or complex dependency graphs that are much better depicted by a Graphviz tree.</p>
<p>A source Graphviz file will be written to <b>SOURCE_OUTPUT</b>, and unless <b>--no-render</b> is passed, a rendered PDF will be written in the same directory as the source file with the same basename, but the &quot;.pdf&quot; output.</p> <h2>ARGUMENTS</h2>
<p><b>IMPORTPATH</b> - The import path of the Go package being estimated.</p>
<p><b>SOURCE_OUTPUT</b> - Output path of the source Graphviz code. By default, this is the Debianized version of the import path e.g. golang-github-dsnet-compress.gv.</p> <h2>OPTIONS</h2>
<p><b>--[no-]quiet</b> - Don't print warnings.</p>
<p><b>--[no-]open</b> - View rendered output in the most suitable application. (default: on)</p>
<p><b>--[no-]render</b> - Render the graph using Graphviz. (default: on)</p>
<p><b>--[no-]warn-packaged</b> - Warn if the given Go package has already been packaged for Debian. (default: on)</p>
<p><b>--[no-]include-packaged-deps</b> - Include packaged dependencies in the estimate. (default: on)</p>
<p><b>--[no-]include-version-conflicts</b> - Include any version conflicts between the package's go.mod and the version in Debian unstable. Ignored if <b>--no-include-packaged-deps</b> is passed. (default: on)</p>
<p><b>--max-depth</b> &lt;INT&gt; - Maximum recursion depth of unpackaged dependencies.</p>
<p><b>--help</b> - Show help message and exit.</p> <h2>SEE ALSO</h2>
<p><i>gophian-estimate</i>(1)</p>

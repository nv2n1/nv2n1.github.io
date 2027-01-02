---
title: "gophian-estimate(1)"
name: "gophian-estimate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian-estimate/"
description: "gophian-estimate – Estimate work required to Debianize a given Go package"
---

<p>gophian-estimate – Estimate work required to Debianize a given Go package</p> <h2>SYNOPSIS</h2>
<pre><code>gophian estimate &lt;IMPORTPATH&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This subcommand recursively finds all dependencies of a given package and checks if they are packaged in Debian, producing a coloured tree to indicate which dependencies are already available as packages, and which are not.</p>
<p>By default, each colour denotes the state of the dependency as follows. The colours can be changed, refer to <b>OPTIONS</b> and <b>ENVIRONMENT</b>.</p>
<ul> <li>No colour means that the dependency is not packaged.</li> <li>Light green means that the dependency is packaged in Debian.</li> <li>Dark green means that the dependency is packaged in Debian, but only available in experimental.</li> <li>Blue means that the dependency is pending in the NEW queue.</li> <li>Gray means that the dependency already appears elsewhere in the generated tree, to avoid repetition. Version conflicts between the dependency version specified in go.mod and the version packaged in Debian will be shown in yellow.</li>
</ul> <h2>ARGUMENTS</h2>
<p><b>IMPORTPATH</b> - The import path of the Go package being estimated.</p> <h2>OPTIONS</h2>
<p><b>--[no-]quiet</b> - Don't print warnings.</p>
<p><b>--[no-]warn-packaged</b> - Warn if the given Go package has already been packaged for Debian. (default: on)</p>
<p><b>--[no-]include-packaged-deps</b> - Include packaged dependencies in the estimate. (default: on)</p>
<p><b>--[no-]include-version-conflicts</b> - Include any version conflicts between the package's go.mod and the version in Debian unstable. Ignored if <b>--no-include-packaged-deps</b> is passed. (default: on)</p>
<p><b>--max-depth</b> &lt;INT&gt; - Maximum recursion depth of unpackaged dependencies.</p>
<p><b>--packaged-unstable-color</b> &lt;COLOUR&gt; - Colour to denote dependencies packaged in Debian unstable. Refer to <b>COLOURS</b> for accepted values. (default: bright_green)</p>
<p><b>--packaged-experimental-color</b> &lt;COLOUR&gt; - Colour to denote dependencies packaged in Debian experimental. Refer to <b>COLOURS</b> for accepted values. (default: green)</p>
<p><b>--packaged-new-color</b> &lt;COLOUR&gt; - Colour to denote dependencies pending in the Debian NEW queue. Refer to <b>COLOURS</b> for accepted values. (default: blue)</p>
<p><b>--seen-color</b> &lt;COLOUR&gt; - Colour to denote dependencies that already appear elsewhere in the output tree. Refer to <b>COLOURS</b> for accepted values. (default: bright_black)</p>
<p><b>--unpackaged-color</b> &lt;COLOUR&gt; - Colour to denote unpackaged dependencies. Refer to <b>COLOURS</b> for accepted values. (default: reset)</p>
<p><b>--version-conflicts-color</b> &lt;COLOUR&gt; - Colour to denote version conflicts. Refer to <b>COLOURS</b> for accepted values. (default: yellow)</p>
<p><b>--help</b> - Show help message and exit.</p> <h2>ENVIRONMENT</h2>
<p><i>GOPHIAN_PACKAGED_UNSTABLE_COLOR</i> - Used for <b>--packaged-unstable-color</b>.</p>
<p><i>GOPHIAN_PACKAGED_EXPERIMENTAL_COLOR</i> - Used for <b>--packaged-experimental-color</b>.</p>
<p><i>GOPHIAN_PACKAGED_NEW_COLOR</i> - Used for <b>--packaged-new-color</b>.</p>
<p><i>GOPHIAN_SEEN_COLOR</i> - Used for <b>--seen-color</b>.</p>
<p><i>GOPHIAN_UNPACKAGED_COLOR</i> - Used for <b>--unpackaged-color</b>.</p>
<p><i>GOPHIAN_VERSION_CONFLICTS_COLOR</i> - Used for <b>--version-conflicts-color</b>.</p> <h2>COLOURS</h2>
<p>A colour value can either be an ANSI colour name, an 8-bit colour (an integer between 0 and 255), or a 24-bit colour (a hex colour value that starts with a hash character e.g. &quot;#d70a53&quot;).</p>
<p>Supported ANSI colour names are:</p>
<ul> <li>&quot;black&quot;</li> <li>&quot;red&quot;</li> <li>&quot;green&quot;</li> <li>&quot;yellow&quot;</li> <li>&quot;blue&quot;</li> <li>&quot;magenta&quot;</li> <li>&quot;cyan&quot;</li> <li>&quot;white&quot;</li> <li>&quot;bright_black&quot;</li> <li>&quot;bright_red&quot;</li> <li>&quot;bright_green&quot;</li> <li>&quot;bright_yellow&quot;</li> <li>&quot;bright_blue&quot;</li> <li>&quot;bright_magenta&quot;</li> <li>&quot;bright_cyan&quot;</li> <li>&quot;bright_white&quot;</li> <li>&quot;reset&quot; (No colour)</li>
</ul> <h2>SEE ALSO</h2>
<p><i>gophian-estimate-graphviz</i>(1)</p>

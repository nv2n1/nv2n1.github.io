---
title: "gtk4-rendernode-tool(1)"
name: "gtk4-rendernode-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk4-rendernode-tool/"
description: "gtk4-rendernode-tool – GskRenderNode Utility"
---

<p>gtk4-rendernode-tool - GskRenderNode Utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk4-rendernode-tool &lt;COMMAND&gt; [OPTIONS...] &lt;FILE&gt;
gtk4-rendernode-tool benchmark [OPTIONS...] &lt;FILE&gt;
gtk4-rendernode-tool compare [OPTIONS...] &lt;FILE1&gt; &lt;FILE2&gt;
gtk4-rendernode-tool convert [OPTIONS...] &lt;FILE1&gt;
gtk4-rendernode-tool extract [OPTIONS...] &lt;FILE&gt;
gtk4-rendernode-tool info [OPTIONS...] &lt;FILE&gt;
gtk4-rendernode-tool match [OPTIONS...] &lt;PATTERN&gt; &lt;FILE&gt;
gtk4-rendernode-tool render [OPTIONS...] &lt;FILE&gt; [&lt;FILE&gt;]
gtk4-rendernode-tool show [OPTIONS...] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk4-rendernode-tool</b> can perform various operations on serialized rendernodes.</p> <h2>COMMANDS</h2> <h3>Information</h3>
<p>The <b>info</b> command shows general information about the rendernode, such as the number of nodes, and the depth of the tree.</p> <h3>Showing</h3>
<p>The <b>show</b> command displays the rendernode.</p>
<p><b>--offload</b></p>
<p>Puts the node into a GraphicsOffload. Intended for testing offloading capabilities of simple rendernodes.</p>
<p><b>--undecorated</b></p>
<p>Removes window decorations. This is meant for rendering of exactly the rendernode without any titlebar.</p> <h3>Rendering</h3>
<p>The <b>render</b> command saves a rendering of the rendernode as a png, tiff or svg image or as pdf document. The name of the file to write can be specified as a second FILE argument.</p>
<p><b>--renderer=RENDERER</b></p> <p>Use the given renderer. Use <b>--renderer=help</b> to get a information about possible values for the <b>RENDERER</b>.</p><p><b>--dont-move</b></p>
<p>Keep the node position unchanged, relative to the pixel grid.</p> <h3>Benchmark</h3>
<p>The <b>benchmark</b> command benchmarks rendering of a node with the existing renderers and prints the runtimes.</p>
<p><b>--renderer=RENDERER</b></p> <p>Add the given renderer. This argument can be passed multiple times to test multiple renderers. By default, all major GTK renderers are run.</p><p><b>--runs=RUNS</b></p> <p>Number of times to render the node on each renderer. By default, this is 3 times. Keep in mind that the first run is often used to populate caches and might be significantly slower.</p><p><b>--no-download</b></p> <p>Do not attempt to download the result. This may cause the measurement to not include the execution of the commands on the GPU. It can be useful to use this flag to test command submission performance.</p><h3>Compare</h3>
<p>The <b>compare</b> command compares the rendering of a node with a reference image, or the renderings of two nodes, or two images. If any differences are found, the exit code is 1. If the images are identical, it is 0.</p>
<p><b>--renderer=RENDERER</b></p> <p>Use the given renderer.</p><p><b>--output=FILE</b></p> <p>Save the differences as a png image in <b>FILE</b>.</p><p><b>--quiet</b></p> <p>Don't write results to stdout.</p><h3>Convert</h3>
<p>The <b>convert</b> command converts a symbolic SVG icon into a node and writes the result to stdout.</p>
<p><b>--recolor</b></p> <p>If this option is used, the resulting node will have its symbolic colors replaced by the values given to the <b>--fg</b>, <b>--success</b>, <b>--warning</b> and <b>--error</b> options. Otherwise, the node will have the unreplaced colors, which can be useful to diagnose rendering issues.</p><p><b>--fg=COLOR</b> <b>--success=COLOR</b> <b>--warning=COLOR</b> <b>--error=COLOR</b></p> <p>Set the symbolic colors to recolor the icon with. If not specified, default colors are used.</p><p><b>--size=SIZE</b></p> <p>Sets the size to render the icon at. The size can be either a number or a string of the form <b>WIDTHxHEIGHT</b>.</p><h3>Extract</h3>
<p>The <b>extract</b> command saves all the data urls found in a node file to a given directory. The file names for the extracted files are derived from the mimetype of the url.</p>
<p><b>--dir=DIRECTORY</b></p> <p>Save extracted files in <b>DIRECTORY</b> (defaults to the current directory).</p><h3>Matching</h3>
<p>The <b>match</b> command allows to count occurrences of node patterns in a larger node. The syntax for patterns allows to describe collections of nodes with given types, like this:</p> <p><b>(mask . color)</b></p><p>Match mask nodes with any source child and a color node as mask child.</p>
<p><b>(rounded-clip linear-gradient)</b></p>
<p>Match rounded clip nodes containing a linear gradient.</p>
<p><b>(container 2 color (fill color))</b></p>
<p>Match containers with 2 children, the first of which is a color node and the second of which is a fill node containing a color node.</p>

---
title: "gtk4-image-tool(1)"
name: "gtk4-image-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk4-image-tool/"
description: "gtk4-image-tool – Image Utility"
---

<p>gtk4-image-tool - Image Utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk4-image-tool &lt;COMMAND&gt; [OPTIONS...] &lt;FILE&gt;...
gtk4-image-tool compare [OPTIONS...] &lt;FILE1&gt; &lt;FILE2&gt;
gtk4-image-tool convert [OPTIONS...] &lt;FILE1&gt; &lt;FILE2&gt;
gtk4-image-tool info [OPTIONS...] &lt;FILE&gt;
gtk4-image-tool relabel [OPTIONS...] &lt;FILE1&gt; &lt;FILE2&gt;
gtk4-image-tool show [OPTIONS...] &lt;FILE&gt;...
gtk4-image-tool play [OPTIONS...] &lt;FILE&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk4-image-tool</b> can perform various operations on images.</p> <h2>COMMANDS</h2> <h3>Information</h3>
<p>The <b>info</b> command shows general information about the image, such as its format and color state.</p> <h3>Showing</h3>
<p>The <b>show</b> command displays one or more images, side-by-side.</p>
<p><b>--undecorated</b></p> <p>Removes window decorations. This is meant for rendering of exactly the image without any titlebar.</p><h3>Playing</h3>
<p>The <b>play</b> command plays one or more SVG animations, side-by-side. Clicking on the animation will change the state of the GtkSvg paintable, where applicable.</p>
<p><b>--undecorated</b></p> <p>Removes window decorations. This is meant for rendering of exactly the animation without any titlebar.</p><p><b>--size=SIZE</b></p> <p>Show the animation at the given size.</p><p><b>--no-animations</b></p> <p>Disable animation playback.</p><p><b>--no-system-resources</b></p> <p>Disable the use of system fonts. Embedded fonts will still be used.</p><p><b>--no-external-resources</b></p> <p>Disable loading of external resources such as images. Embedded images and images that included as resources in the application are still used.</p><p><b>--no-extensions</b></p> <p>Disable gpa extensions, such as states, transitions and dynamic stroke weight.</p><p><b>--traditional-symbolic</b></p> <p>Treat the image as a traditional symbolic icon.</p><p><b>--css=FILE</b></p> <p>Use CSS from <b>FILE</b> as user stylesheet.</p><h3>Compare</h3>
<p>The <b>compare</b> command compares two images. If any differences are found, the exit code is 1. If the images are identical, it is 0.</p>
<p><b>--output=FILE</b></p> <p>Save the differences as a png image in <b>FILE</b>.</p><p><b>--quiet</b></p> <p>Don't write results to stdout.</p><h3>Conversion</h3>
<p>The <b>convert</b> command converts the image to a different format or color state. The format of the output file is determined from the filename extension.</p>
<p><b>--format=FORMAT</b></p> <p>Convert to the given format. The supported formats can be listed with <b>--format=list</b>.</p><p><b>--color-state=COLORSTATE</b></p> <p>Convert to the given color state. The supported color states can be listed with <b>--format=list</b>.</p><p><b>--cicp=CICP</b></p> <p>Convert to a color state that is specified as a cicp tuple. The cicp tuple must be specified as four numbers, separated by /, e.g. 1/13/6/0.</p><h3>Relabeling</h3>
<p>The <b>relabel</b> command changes the color state of an image without conversion. The format of the output file is determined from the filename extension.</p>
<p>This can be useful to produce wrong color renderings for diagnostics.</p>
<p><b>--color-state=COLORSTATE</b></p> <p>Relabel to the given color state. The supported color states can be listed with <b>--format=list</b>.</p><p><b>--cicp=CICP</b></p> <p>Relabel to a color state that is specified as a cicp tuple. The cicp tuple must be specified as four numbers, separated by /, e.g. 1/13/6/0.</p>

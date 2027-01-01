---
title: "scour(1)"
name: "scour"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scour/"
description: "scour – Optimize and clean SVG files"
---

<p>scour – Optimize and clean SVG files</p> <h2>SYNOPSIS</h2>
<pre><code>scour [INPUT.SVG [OUTPUT.SVG]] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Scour is an SVG optimizer/cleaner that reduces the size of scalable vector graphics by optimizing structure and removing unnecessary data.</p>
<p>The goal of Scour is to output a file that renderes identically at a fraction of the size by removing a lot of redundant information created by most SVG editors.</p>
<p>Optimization options are typically lossless but can be tweaked for more agressive cleaning.</p>
<p>If the input/output files are not specified, stdin/stdout are used. If the input/output files are specified with a svgz extension, then compressed SVG is assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress non-error output</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output (statistics, etc.)</dd> 
<dt><b>-i</b> INPUT.SVG</dt> 
<dd>alternative way to specify input filename</dd> 
<dt><b>-o</b> OUTPUT.SVG</dt> 
<dd>alternative way to specify output filename</dd>
<dd>Optimization:</dd></dl>
<dl> 
<dt><b>--set-precision</b>=<i>NUM</i></dt> 
<dd>set number of significant digits (default: 5)</dd> 
<dt><b>--set-c-precision</b>=<i>NUM</i></dt> 
<dd>set number of significant digits for control points (default: same as '--set-precision')</dd> 
<dt><b>--disable-simplify-colors</b></dt> 
<dd>won't convert colors to #RRGGBB format</dd> 
<dt><b>--disable-style-to-xml</b></dt> 
<dd>won't convert styles into XML attributes</dd> 
<dt><b>--disable-group-collapsing</b></dt> 
<dd>won't collapse &lt;g&gt; elements</dd> 
<dt><b>--create-groups</b></dt> 
<dd>create &lt;g&gt; elements for runs of elements with identical attributes</dd> 
<dt><b>--keep-editor-data</b></dt> 
<dd>won't remove Inkscape, Sodipodi, Adobe Illustrator or Sketch elements and attributes</dd> 
<dt><b>--keep-unreferenced-defs</b></dt> 
<dd>won't remove elements within the defs container that are unreferenced</dd> 
<dt><b>--renderer-workaround</b></dt> 
<dd>work around various renderer bugs (currently only librsvg) (default)</dd> 
<dt><b>--no-renderer-workaround</b></dt> 
<dd>do not work around various renderer bugs (currently only librsvg)</dd>
<dd>SVG document:</dd></dl>
<dl> 
<dt><b>--strip-xml-prolog</b></dt> 
<dd>won't output the XML prolog (&lt;?xml ?&gt;)</dd> 
<dt><b>--remove-titles</b></dt> 
<dd>remove &lt;title&gt; elements</dd> 
<dt><b>--remove-descriptions</b></dt> 
<dd>remove &lt;desc&gt; elements</dd> 
<dt><b>--remove-metadata</b></dt> 
<dd>remove &lt;metadata&gt; elements (which may contain license/author information etc.)</dd> 
<dt><b>--remove-descriptive-elements</b></dt> 
<dd>remove &lt;title&gt;, &lt;desc&gt; and &lt;metadata&gt; elements</dd> 
<dt><b>--enable-comment-stripping</b></dt> 
<dd>remove all comments (&lt;!-- <b>--</b>&gt;)</dd> 
<dt><b>--disable-embed-rasters</b></dt> 
<dd>won't embed rasters as base64-encoded data</dd> 
<dt><b>--enable-viewboxing</b></dt> 
<dd>changes document width/height to 100%/100% and creates viewbox coordinates</dd>
<dd>Output formatting:</dd></dl>
<dl> 
<dt><b>--indent</b>=<i>TYPE</i></dt> 
<dd>indentation of the output: none, space, tab (default: space)</dd> 
<dt><b>--nindent</b>=<i>NUM</i></dt> 
<dd>depth of the indentation, i.e. number of spaces/tabs: (default: 1)</dd> 
<dt><b>--no-line-breaks</b></dt> 
<dd>do not create line breaks in output(also disables indentation; might be overridden by xml:space=&quot;preserve&quot;)</dd> 
<dt><b>--strip-xml-space</b></dt> 
<dd>strip the xml:space=&quot;preserve&quot; attribute from the root SVG element</dd>
<dd>ID attributes:</dd></dl>
<dl> 
<dt><b>--enable-id-stripping</b></dt> 
<dd>remove all unreferenced IDs</dd> 
<dt><b>--shorten-ids</b></dt> 
<dd>shorten all IDs to the least number of letters possible</dd> 
<dt><b>--shorten-ids-prefix</b>=<i>PREFIX</i></dt> 
<dd>add custom prefix to shortened IDs</dd> 
<dt><b>--protect-ids-noninkscape</b></dt> 
<dd>don't remove IDs not ending with a digit</dd> 
<dt><b>--protect-ids-list</b>=<i>LIST</i></dt> 
<dd>don't remove IDs given in this commaseparated list</dd> 
<dt><b>--protect-ids-prefix</b>=<i>PREFIX</i></dt> 
<dd>don't remove IDs starting with the given prefix</dd>
<dd>SVG compatibility checks:</dd></dl>
<dl> 
<dt><b>--error-on-flowtext</b></dt> 
<dd>exit with error if the input SVG uses nonstandard flowing text (only warn by default)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Standard:</p>
<dl> 
 
<dd><b>scour -i input.svg -o output.svg</b></dd>
</dl>
<p>For better compatibility with web browsers:</p>
<dl> 
 
<dd><b>scour -i input.svg -o output.svg --enable-viewboxing</b></dd>
</dl>
<p>Maximum scrubbing:</p>
<dl> 
 
<dd><b>scour -i input.svg -o output.svg --enable-viewboxing --enable-id-stripping \</b> <br/> <b> --enable-comment-stripping --shorten-ids --indent=none</b></dd>
</dl>
<p>Maximum scrubbing and a compressed SVGZ file:</p>
<dl> 
 
<dd><b>scour -i input.svg -o output.svgz --enable-viewboxing --enable-id-stripping \</b> <br/> <b> --enable-comment-stripping --shorten-ids --indent=none</b></dd>
</dl> <h2>COPYRIGHT</h2>
<p>Jeff Schiller, Louis Simard, 2010</p>
 <h2>MAN PAGE</h2>
<p>Enkelena Haxhija (EnkelenaH) has produced this man page from the upstream README and the --help output for Debian with the help of <b><a href="/docs/linux/man/1-pandoc/">pandoc</a></b>(1) and <b><a href="/docs/linux/man/1-help2man/">help2man</a></b>(1). The latter is executed at build time so --help output and this man page should stay consistent.</p>

---
title: "hevea(1)"
name: "hevea"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hevea/"
description: "hevea – A fast LaTeX to HTML translator"
---

<p>hevea – A fast LaTeX to HTML translator</p> <h2>SYNOPSIS</h2>
<pre><code>hevea [options] &lt;texfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>hevea</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>Using <b>hevea</b> it is possible to translate large documents written in LaTeX, such as manuals, books, etc., very quickly into HTML. All documents are translated as one single HTML file. The output file can be cut into smaller files, using the companion program <b>hacha.</b></p>
 <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-version</b></dt> 
<dd>Show hevea version and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose flag, can be repeated to increase verbosity.</dd> 
<dt><b>-dv</b></dt> 
<dd>Add border around some of the block-level elements issued. Specifically, all DIV and P are bordered, while the structure of displayed material is also shown.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress warnings.</dd> 
<dt><b>-I dirname</b></dt> 
<dd>Add <i>dirname</i> to the search path.</dd> 
<dt><b>-o name</b></dt> 
<dd>Make <i>name</i> the output basename. However, if <i>name</i> is <i>base.html</i>, then the output basename is <i>base.</i></dd> 
<dt><b>-e filename</b></dt> 
<dd>Prevent hevea from loading any file whose name is <i>filename</i>. Note that this option applies to all files, including hevea.hva and base style files.</dd> 
<dt><b>-fix</b></dt> 
<dd>Iterate HeVeA until a fixpoint is found. Additionally, images get generated automatically.</dd> 
<dt><b>-O</b></dt> 
<dd>Optimize HTML by calling <i>esponja</i>.</dd> 
<dt><b>-exec prog</b></dt> 
<dd>Execute file <i>prog</i> and read the output. The file prog must have execution permission and is searched by following the searching rules of hevea.</dd> 
<dt><b>-francais</b></dt> 
<dd>Deprecated by babel support. This option issues a warning message.</dd> 
<dt><b>-help</b>,<b>--help</b></dt> 
<dd>Print version number and a short help message.</dd> 
<dt><b>-rsz</b></dt> 
<dd>Size of leaves in rope implementation. The default is 1024. Ropes are a datastructure internally used by hevea to represent large pieces of text.   </dd>
</dl> <h3>Options controlling the generation of HTML code</h3>
<dl> 
<dt><b>-entities</b></dt> 
<dd>Render symbols by using entities. This is the default.</dd> 
<dt><b>-textsymbols</b></dt> 
<dd>Render symbols by English text.</dd> 
<dt><b>-moreentities</b></dt> 
<dd>Enable the output of some infrequent entities. Use this option to target browsers with wide entities support.</dd> 
<dt><b>-mathml</b></dt> 
<dd>Produces MathML output for equations, very experimental.</dd> 
<dt><b>-pedantic</b></dt> 
<dd>Be strict in interpreting HTML definition. In particular, this option disable size and color changes inside &lt;PRE&gt;... &lt;/PRE&gt;, which are otherwise performed.  </dd>
</dl> <h3>Options for alternative output formats</h3>
<dl> 
<dt><b>-text</b></dt> 
<dd>Output plain text. Output file extension is .txt.</dd> 
<dt><b>-info</b></dt> 
<dd>Output info format. Output file extension is .info.</dd> 
<dt><b>-w width</b></dt> 
<dd>Set the line <i>width</i> for text or info output, defaults to 72.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>hacha</b>(1), <b>imagen</b>(1), <b>esponja</b>(1).</p>
<p>The HeVeA documentation can be found on the HeVeA home page <i> http://hevea.inria.fr</i>. On a Debian system it can also be accessed at <i>/usr/share/doc/hevea-doc/html</i>, provided the package <i>hevea-doc</i> (from the non-free section) is installed.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SOURCE_DATE_EPOCH</b></dt> 
<dd>When set uses that value as date for defining the counters and commands described in the section <i>Date and Time</i> of the manual.  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>HeVeA</b> is written by Luc Maranget &lt;Luc.Maranget@inria.fr&gt;.</p>
<p>This manual page was compiled by Ralf Treinen &lt;treinen@debian.org&gt; and Georges Mariano &lt;Georges.Mariano@inrets.fr&gt; from the HeVeA documentation for the Debian GNU/Linux system (but may be used by others).</p>

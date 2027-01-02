---
title: "Games::Go::Sgf2Dg::Dg2TkPs(3)"
name: "games-go-sgf2dg-dg2tkps"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2tkps/"
description: "Games::Go::Sgf2Dg::Dg2TkPs – convert Games::Go::Sgf2Dg::Diagrams to Postscript from a Tk window"
---

<p>Games::Go::Sgf2Dg::Dg2TkPs – convert Games::Go::Sgf2Dg::Diagrams to Postscript from a Tk window</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2TkPs</p><pre><code> my $dg2ps = B&lt;Games::Go::Sgf2Dg::Dg2TkPs-E&lt;gt&gt;new&gt; (options);
 my $canvas = $dg2ps-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>This is a real hack to get PostScript output from the Dg2Tk converter. All it does is use the built-in PostScript that a Tk::Canvas widget provides to convert the Dg2Tk canvas pages to PostScript. The resulting PostScript is fairly crude because the Canvas that it is drawn from is crude to begin with. See Games::Go::Sgf2Dg::Dg2Ps for a better PostScript converter.</p>
<p>A Games::Go::Sgf2Dg::Dg2TkPs inherits from Games::Go::Sgf2Dg::Dg2Tk, and uses all its methods and options. The main difference is that after conversion to Tk is complete, each diagram Tk::Canvas is converted to PostScript via the Tk::Canvas-&gt;postscript method. Some minor massaging of the PostScript source is done to string the canvas pages together.</p> <h2>METHODS</h2>
<p>See Dg2Tk for the usual Dg2* conversion methods.</p>
<dl> 
<dt>$dg2ps-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts comments into the PostScript source code. Note that since the PostScript is generated <b>after</b> the diagrams are all constructed by Dg2Tk, comments are likely to be out of order - they will all be at the head of the PostScript file.</dd> 
<dt>$dg2ps-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Grabs 'file' configuration option, passes all other requests to Dg2Tk.</dd> 
<dt>$dg2ps-&gt;<b>close</b></dt> 
<dd>Converts each diagram Tk::Canvas in the Dg2Tk NoteBook to PostScript via the Tk::Canvas-&gt;postscript method.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>The output is pretty ugly. Oh well, what can one expect from such a simple hack?</p>

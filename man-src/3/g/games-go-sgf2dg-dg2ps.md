---
title: "Games::Go::Sgf2Dg::Dg2Ps(3)"
name: "games-go-sgf2dg-dg2ps"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2ps/"
description: "Games::Go::Sgf2Dg::Dg2Ps – convert Games::Go::Sgf2Dg::Diagrams to PostScript"
---

<p>Games::Go::Sgf2Dg::Dg2Ps – convert Games::Go::Sgf2Dg::Diagrams to PostScript</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2Ps</p><pre><code> my $dg2ps = B&lt;Games::Go::Sgf2Dg::Dg2Ps-E&lt;gt&gt;new&gt; (options);
 $dg2ps-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p><b>Games::Go::Sgf2Dg::Dg2Ps</b> converts a Games::Go::Sgf2Dg::Diagram into PostScript.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2ps = <b>Games::Go::Sgf2Dg::Dg2Ps-&gt;new</b> (?options?)</dt> 

</dl>
<p>A <b>new</b> Games::Go::Sgf2Dg::Dg2Ps takes the following options:</p>
<dl> 
<dt><b>boardSizeX</b> =&gt; number</dt> 
 
<dt><b>boardSizeY</b> =&gt; number</dt> 
<dd>Sets the size of the board. <p>Default: 19</p> </dd> 
<dt><b>doubleDigits</b> =&gt; true | false</dt> 
<dd>Numbers on stones are wrapped back to 1 after they reach 100. Numbers associated with comments and diagram titles are not affected. <p>Default: false</p> </dd> 
<dt><b>coords</b> =&gt; true | false</dt> 
<dd>Generates a coordinate grid. <p>Default: false</p> </dd> 
<dt><b>topLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>bottomLine</b> =&gt; number (Default: 19)</dt> 
 
<dt><b>leftLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>rightLine</b> =&gt; number (Default: 19)</dt> 
<dd>The edges of the board that should be displayed. Any portion of the board that extends beyond these numbers is not included in the output.</dd> 
<dt><b>diaCoords</b> =&gt; sub { # convert $x, $y to Diagram coordinates }</dt> 
<dd>This callback defines a subroutine to convert coordinates from $x, $y to whatever coordinates are used in the Games::Go::Sgf2Dg::Diagram object. The default <b>diaCoords</b> converts 1-based $x, $y to the same coordinates used in SGF format files. You only need to define this if you're using a different coordinate system in the Diagram. <p>Default: <br/> sub { my ($x, $y) = @_; <br/> $x = chr($x - 1 + ord('a')); # convert 1 to 'a', etc <br/> $y = chr($y - 1 + ord('a')); <br/> return(&quot;$x$y&quot;); }, # concatenate two letters</p> <p>See also the <b>diaCoords</b> method below.</p> </dd> 
<dt><b>print</b> =&gt; sub { my ($dg2tex, @tex) = @_; ... }</dt> 
<dd>A user defined subroutine to replace the default printing method. This callback is called from the <b>print</b> method (below) with the reference to the <b>Dg2TeX</b> object and a list of lines that are part of the TeX diagram source.</dd>
</dl>
<p>Dg2Ps-specific options:</p>
<dl> 
<dt><b>pageSize</b> =&gt; 'page size'</dt> 
<dd>May be one of:</dd>
</dl> <dl> 
<dt>. 'A0' - 'A9'</dt> 
 
<dt>. 'B0' - 'B10'</dt> 
 
<dt>. 'Executive'</dt> 
 
<dt>. 'Folio'</dt> 
 
<dt>. 'Half-Letter'</dt> 
 
<dt>. 'Letter'</dt> 
 
<dt>. 'US-Letter'</dt> 
 
<dt>. 'Legal'</dt> 
 
<dt>. 'US-Legal'</dt> 
 
<dt>. 'Tabloid'</dt> 
 
<dt>. 'SuperB'</dt> 
 
<dt>. 'Ledger'</dt> 
 
<dt>. 'Comm #10 Envelope'</dt> 
 
<dt>. 'Envelope-Monarch'</dt> 
 
<dt>. 'Envelope-DL'</dt> 
 
<dt>. 'Envelope-C5'</dt> 
 
<dt>. 'EuroPostcard'</dt> 

</dl> <p>Default: 'Letter'</p> <dl> 
<dt><b>topMargin</b> =&gt; points</dt> 
 
<dt><b>bottomMargin</b> =&gt; points</dt> 
 
<dt><b>leftMargin</b> =&gt; points</dt> 
 
<dt><b>rightMargin</b> =&gt; points</dt> 
<dd>Margins are set in PostScript 'user space units' which are approximately equivilent to points (1/72 of an inch). <p>Default for all margins: 72 * .70 (7/10s of an inch)</p> </dd> 
<dt><b>text_fontName</b> =&gt; 'font' Default: 'Times-Roman',</dt> 
 
<dt><b>stone_fontName</b> =&gt; 'font' Default: 'Courier-Bold'</dt> 
<dd>Text and stone fonts names may be one of these (case sensitive):</dd>
</dl> <dl> 
<dt>Courier</dt> 
 
<dt>Courier-Bold</dt> 
 
<dt>Courier-BoldOblique</dt> 
 
<dt>Courier-Oblique</dt> 
 
<dt>Helvetica</dt> 
 
<dt>Helvetica-Bold</dt> 
 
<dt>Helvetica-BoldOblique</dt> 
 
<dt>Helvetica-Oblique</dt> 
 
<dt>Times-Roman</dt> 
 
<dt>Times-Bold</dt> 
 
<dt>Times-Italic</dt> 
 
<dt>Times-BoldItalic</dt> 

</dl> 
<dl> 
<dt><b>text_fontSize</b> =&gt; points</dt> 
<dd>The point size for the comment text. Diagram titles use this size plus 4, and the game title uses this size plus 6. <p>Default: 11</p> </dd> 
<dt><b>stone_fontSize</b> =&gt; points</dt> 
<dd>The stone_fontSize determines the size of the stones and diagrams. Stone size is chosen to allow up to three digits on a stone . The default stone_fontSize allows for three diagrams (with -coords) per 'letter' page if comments don't take up extra space below diagrams. <p>If <b>doubleDigits</b> is specified, the stones and board are slightly smaller (stone 100 may look a bit cramped).</p> <p>Default: 5</p> </dd> 
<dt><b>lineWidth</b> =&gt; points</dt> 
 
<dt><b>lineHeight</b> =&gt; points</dt> 
<dd>The <b>lineWidth</b> and <b>lineHeight</b> determine the size of the stones and diagrams. <p>If <b>lineWidth</b> is not explicitly set, it is calculated from the <b>stone_fontSize</b> to allow up to three digits on a stone . The default <b>stone_fontSize</b> allows for three diagrams (with -coords) per 'letter' page if comments don't take up extra space below diagrams. If <b>doubleDigits</b> is specified, the stones and board are slightly smaller (stone 100 may look a bit cramped).</p> <p>If <b>lineHeight</b> is not explicitly set, it will be 1.05 * <b>lineWidth</b>, creating a slightly rectangular diagram.</p> <p>Default: undef - determined from <b>stone_fontSize</b></p> </dd> 
<dt><b>ps_debug</b> =#&lt;gt&gt; number from 0 to 2</dt> 
<dd>When non-zero, code and subroutines are added to the PostScript output to help debug the PostScript file. This is very slightly documented in PostScript::File, but you'll probably need to read through the PostScript output to make any use of it. <p>Default: 0</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dg2ps-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2Ps options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2ps-&gt;<b>print</b> ($text ? , ... ?)</dt> 
<dd><b>print</b>s raw PostScript code to <b>file</b> as defined at <b>new</b> time.</dd> 
<dt>$dg2ps-&gt;<b>printComment</b> ($text ? , ... ?)</dt> 
<dd>Adds $text to the diagram comments.</dd> 
<dt>$dg2ps-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts the PostScript comment character ('%') in front of each line of each comment and <b>print</b>s it to <b>file</b>. <p>Note that this is <i>not</i> the same as the <b>printComment</b> method.</p> </dd> 
<dt>my $canvas = $dg2ps-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a Games::Go::Sgf2Dg::Diagram into PostScript.</dd> 
<dt>my $converted_text = $dg2ps-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into text for display (handles PostScript escape sequences). <p>Returns the converted text.</p> </dd> 
<dt>$dg2ps-&gt;<b>close</b></dt> 
<dd><b>print</b>s final PostScript code to the output file and closes the file.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>Bugs? In <i>my</i> code?</p>

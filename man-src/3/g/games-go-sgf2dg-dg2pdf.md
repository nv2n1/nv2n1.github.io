---
title: "Games::Go::Sgf2Dg::Dg2PDF(3)"
name: "games-go-sgf2dg-dg2pdf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2pdf/"
description: "Games::Go::Sgf2Dg::Dg2PDF – convert Games::Go::Sgf2Dg::Diagrams to PDF"
---

<p>Games::Go::Sgf2Dg::Dg2PDF – convert Games::Go::Sgf2Dg::Diagrams to PDF</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2PDF</p><pre><code> my $dg2pdf = B&lt;Games::Go::Sgf2Dg::Dg2PDF-E&lt;gt&gt;new&gt; (options);
 $dg2pdf-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>A Games::Go::Sgf2Dg::Dg2PDF object converts a Games::Go::Sgf2Dg::Diagram object into a PDF file.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2pdf = <b>Games::Go::Sgf2Dg::Dg2PDF-&gt;new</b> (?options?)</dt> 

</dl>
<p>A <b>new</b> Games::Go::Sgf2Dg::Dg2PDF takes the following options:</p>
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
<dt><b>pageSize</b> =&gt; 'page size'</dt> 
<dd>May be one of:</dd>
</dl> <dl> 
<dt>. a0 - a6</dt> 
 
<dt>. letter</dt> 
 
<dt>. broadsheet</dt> 
 
<dt>. ledger</dt> 
 
<dt>. tabloid</dt> 
 
<dt>. legal</dt> 
 
<dt>. executive</dt> 
 
<dt>. 36x36</dt> 

</dl> <p>Default: 'letter'</p> <dl> 
<dt><b>topMargin</b> =&gt; points</dt> 
 
<dt><b>bottomMargin</b> =&gt; points</dt> 
 
<dt><b>leftMargin</b> =&gt; points</dt> 
 
<dt><b>rightMargin</b> =&gt; points</dt> 
<dd>Margins are set in PDF 'user space units' which are approximately equivilent to points (1/72 of an inch). <p>Default for all margins: 72 * .70 (7/10s of an inch)</p> </dd> 
<dt><b>text_fontName</b> =&gt; 'font' Default: 'Times-Roman',</dt> 
 
<dt><b>stone_fontName</b> =&gt; 'font' Default: 'Courier-Bold'</dt> 
<dd>Text and stone fonts names may be one of these (case sensitive):</dd>
</dl> <dl> 
<dt>. Courier</dt> 
 
<dt>. Courier-Bold</dt> 
 
<dt>. Courier-BoldOblique</dt> 
 
<dt>. Courier-Oblique</dt> 
 
<dt>. Helvetica</dt> 
 
<dt>. Helvetica-Bold</dt> 
 
<dt>. Helvetica-BoldOblique</dt> 
 
<dt>. Helvetica-Oblique</dt> 
 
<dt>. Times-Roman</dt> 
 
<dt>. Times-Bold</dt> 
 
<dt>. Times-Italic</dt> 
 
<dt>. Times-BoldItalic</dt> 

</dl> 
<dl> 
<dt><b>text_fontSize</b> =&gt; points</dt> 
<dd>The point size for the comment text. Diagram titles use this size plus 4, and the game title uses this size plus 6. <p>Default: 11</p> </dd> 
<dt><b>stone_fontSize</b> =&gt; points</dt> 
<dd>The <b>stone_fontSize</b> determines the size of the text inside stones, and may also determine the size of the stones and diagrams (see <b>lineHeight</b> and <b>lineWidth</b> below). <p>Default: 5</p> </dd> 
<dt><b>lineWidth</b> =&gt; points</dt> 
 
<dt><b>lineHeight</b> =&gt; points</dt> 
<dd>The <b>lineWidth</b> and <b>lineHeight</b> determine the size of the stones and diagrams. <p>If <b>lineWidth</b> is not explicitly set, it is calculated from the <b>stone_fontSize</b> to allow up to three digits on a stone . The default <b>stone_fontSize</b> allows for three diagrams (with -coords) per 'letter' page if comments don't take up extra space below diagrams. If <b>doubleDigits</b> is specified, the stones and board are slightly smaller (stone 100 may look a bit cramped).</p> <p>If <b>lineHeight</b> is not explicitly set, it will be 1.05 * <b>lineWidth</b>, creating a slightly rectangular diagram.</p> <p>Default: undef - determined from <b>stone_fontSize</b></p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dg2pdf-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2PDF options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2pdf-&gt;<b>print</b> ($text ? , ... ?)</dt> 
<dd><b>print</b>s raw PDF code to <b>file</b> as defined at <b>new</b> time. Whether or not <b>file</b> was defined, <b>print</b> accumulates the PDF code for later retrieval with <b>converted</b>.</dd> 
<dt>$dg2pdf-&gt;<b>printComment</b> ($text ? , ... ?)</dt> 
<dd>Adds $text to the diagram comments.</dd> 
<dt>$dg2pdf-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts the PDF comment character ('%') in front of each line of each comment and <b>print</b>s it to <b>file</b>. <p>Note that this is <i>not</i> the same as the <b>printComment</b> method.</p> </dd> 
<dt>my $canvas = $dg2pdf-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a <i>Games::Go::Sgf2Dg::Diagram</i> into PDF.</dd> 
<dt>my $converted_text = $dg2pdf-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into text for display. <p>Returns the converted text.</p> </dd> 
<dt>$title = $dg2pdf-&gt;<b>convertGameProps</b> (\%sgfHash)</dt> 
<dd><b>convertGameProps</b> takes a reference to a hash of properties as extracted from an SGF file. Each hash key is a property ID and the hash value is a reference to an array of property values: $hash-&gt;{propertyId}-&gt;[values]. The following SGF properties are recognized:</dd>
</dl> <dl> 
<dt>. GN GameName</dt> 
 
<dt>. EV EVent</dt> 
 
<dt>. RO ROund</dt> 
 
<dt>. DT DaTe</dt> 
 
<dt>. PW PlayerWhite</dt> 
 
<dt>. WR WhiteRank</dt> 
 
<dt>. PB PlayerBlack</dt> 
 
<dt>. BR BlackRank</dt> 
 
<dt>. PC PlaCe</dt> 
 
<dt>. KM KoMi</dt> 
 
<dt>. RU RUles</dt> 
 
<dt>. TM TiMe</dt> 
 
<dt>. OT OverTime (byo-yomi)</dt> 
 
<dt>. RE REsult</dt> 
 
<dt>. AN ANnotator</dt> 
 
<dt>. SO Source</dt> 
 
<dt>. US USer (entered by)</dt> 
 
<dt>. CP CoPyright</dt> 
 
<dt>. GC GameComment</dt> 

</dl> <p>Both long and short property names are recognized, and all unrecognized properties are ignored with no warnings. Note that these properties are all intended as game-level notations.</p> <dl> 
<dt>$dg2pdf-&gt;<b>close</b></dt> 
<dd><b>print</b>s some final PDF code to the diagram and closes the pdf object (file).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>You think I'd admit it?</p>

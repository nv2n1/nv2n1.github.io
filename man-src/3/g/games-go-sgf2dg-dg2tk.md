---
title: "Games::Go::Sgf2Dg::Dg2Tk(3)"
name: "games-go-sgf2dg-dg2tk"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2tk/"
description: "Games::Go::Sgf2Dg::Dg2Tk – convert Games::Go::Sgf2Dg::Diagrams to perl/Tk windows"
---

<p>Games::Go::Sgf2Dg::Dg2Tk – convert Games::Go::Sgf2Dg::Diagrams to perl/Tk windows</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2Tk</p><pre><code> my $dg2tk = B&lt;Games::Go::Sgf2Dg::Dg2Tk-E&lt;gt&gt;new&gt; (options);
 my $canvas = $dg2tk-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>A Games::Go::Sgf2Dg::Dg2Tk object converts a Games::Go::Sgf2Dg::Diagram object into Tk::Canvas item. The <b>close</b> method calls Tk::MainLoop to dispays the collection of Canvases.</p>
<p>Bindings for the normal editing keys: Up, Down, Next (PageDown) and Prior (PageUp) traverse the NoteBook tabs. Tab and Shift-tab also work as expected.</p>
<p>Left and Right keys select the previous or next NoteBook tab, but don't display it. Space and Enter (carriage return) display the selected tab.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2tk = <b>Games::Go::Sgf2Dg::Dg2Tk-&gt;new</b> (?options?)</dt> 
<dd>Any options passed to Dg2Tk that are not recognized are passed in turn to the Tk::Canvas widgets as they are created (which may cause errors if Tk::Canvas also does not recognize them).</dd>
</dl>
<p>A <b>new</b> Games::Go::Sgf2Dg::Dg2Tk takes the following options:</p>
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
<dt><b>diaCoords</b> =&gt; sub { # convert $x, $y to Games::Go::Sgf2Dg::Diagram coordinates }</dt> 
<dd>This callback defines a subroutine to convert coordinates from $x, $y to whatever coordinates are used in the Games::Go::Sgf2Dg::Diagram object. The default <b>diaCoords</b> converts 1-based $x, $y to the same coordinates used in SGF format files. You only need to define this if you're using a different coordinate system in the Diagram. <p>Default: <br/> sub { my ($x, $y) = @_; <br/> $x = chr($x - 1 + ord('a')); # convert 1 to 'a', etc <br/> $y = chr($y - 1 + ord('a')); <br/> return(&quot;$x$y&quot;); }, # concatenate two letters</p> <p>See also the <b>diaCoords</b> method below.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dg2tk-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2Tk options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2tk-&gt;<b>print</b> ($text ? , ... ?)</dt> 
<dd>For most Dg2 converters, <b>print</b> inserts diagram source code (TeX, ASCII, whatever) directly into the diagram source stream. Since Tk displays the diagrams immediately, there is no concept of a source stream, so <b>print</b> just generates a warning.</dd> 
<dt>$dg2tk-&gt;<b>printComment</b> ($text ? , ... ?)</dt> 
<dd>Adds $text to the diagram comments.</dd> 
<dt>$dg2tk-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>For most Dg2 converters, <b>comment</b> inserts comments into the diagram source code (TeX, ASCII, whatever). Since Tk displays the diagrams immediately, there is no concept of a source stream, so <b>comment</b> does nothing.</dd> 
<dt>my $canvas = $dg2tk-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a <i>Games::Go::Sgf2Dg::Diagram</i> into a Tk::Canvas widget. Returns a reference to the Canvas. The Canvas is also added to the Tk::NoteBook collection of diagrams that are displayed (at <b>close</b> time).</dd> 
<dt>my $converted_text = $dg2tk-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into text for display - gee, that's not very hard. In fact, this method simply returns whatever is passed to it. This is really just a place-holder for more complicated converters. <p>Returns the converted text.</p> </dd> 
<dt>$dg2tk-&gt;<b>close</b></dt> 
<dd><b>print</b>s any final text to the diagram (currently none) and closes the dg2tk object. Also closes <b>file</b> if appropriate.</dd> 
<dt>$dg2tk-&gt;<b>notebook</b></dt> 
<dd>Returns a reference to the notebook of Tk::Canvas objects.</dd> 
<dt>$dg2tk-&gt;<b>diagrams</b></dt> 
<dd>Returns a reference to the list of Tk::Canvas objects that make up the Tk::NoteBook of diagrams. Note that each item in the list is actually a Tk::Scrolled object, the actual Tk::Canvas object is:  <pre>    my $canvas = $dg2tk-&gt;diagrams-&gt;[$idx]-&gt;Subwidget('scrolled');
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>We ain't got to show you no stinkin' bugs!</p>

---
title: "Games::Go::Sgf2Dg::Dg2ASCII(3)"
name: "games-go-sgf2dg-dg2ascii"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2ascii/"
description: "Games::Go::Sgf2Dg::Dg2ASCII – convert Games::Go::Sgf2Dg::Diagrams to ASCII diagrams"
---

<p>Games::Go::Sgf2Dg::Dg2ASCII – convert Games::Go::Sgf2Dg::Diagrams to ASCII diagrams</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2ASCII</p><pre><code> my $dg2ascii = B&lt;Games::Go::Sgf2Dg::Dg2ASCII-E&lt;gt&gt;new&gt; (options);
 my $ascii = $dg2ascii-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>A Games::Go::Sgf2Dg::Dg2ASCII object converts a Games::Go::Sgf2Dg::Diagram object into ASCII diagrams.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2ascii = <b>Games::Go::Sgf2Dg::Dg2ASCII-&gt;new</b> (?options?)</dt> 

</dl>
<p>A <b>new</b> Games::Go::Sgf2Dg::Dg2ASCII takes the following options:</p>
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
<dt><b>file</b> =&gt; 'filename' | $descriptor | \$string | \@array</dt> 
<dd>If <b>file</b> is defined, the ASCII diagram is dumped into the target. The target can be any of:</dd>
</dl> <dl> 
<dt>filename</dt> 
<dd>The filename will be opened using IO::File-&gt;new. The filename should include the '&gt;' or '&gt;&gt;' operator as described in 'perldoc IO::File'. The ASCII diagram is written into the file.</dd> 
<dt>descriptor</dt> 
<dd>A file descriptor as returned by IO::File-&gt;new, or a \*FILE descriptor. The ASCII diagram is written into the file.</dd> 
<dt>reference to a string scalar</dt> 
<dd>The ASCII diagram is concatenated to the end of the string.</dd> 
<dt>reference to an array</dt> 
<dd>The ASCII diagram is split on &quot;\n&quot; and each line is pushed onto the array.</dd>
</dl> <p>Default: undef</p> <dl> 
<dt><b>print</b> =&gt; sub { my ($dg2ascii, @lines) = @_; ... }</dt> 
<dd>A user defined subroutine to replace the default printing method. This callback is called from the <b>print</b> method (below) with the reference to the <b>Dg2ASCII</b> object and a list of lines that are part of the ASCII diagram lines.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dg2tex-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2TeX options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2ascii-&gt;<b>print</b> ($text ? , ... ?)</dt> 
<dd><b>print</b>s the input $text directly to <b>file</b> as defined at <b>new</b> time. Whether or not <b>file</b> was defined, <b>print</b> accumulates the $text for later retrieval with <b>converted</b>.</dd> 
<dt>my $ascii = $dg2ascii-&gt;<b>converted</b> ($replacement)</dt> 
<dd>Returns the entire ASCII diagram converted so far for the <b>Dg2ASCII</b> object. If $replacement is defined, the accumulated ASCII is replaced by $replacement.</dd> 
<dt>$dg2ascii-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts the comment character (which is nothing for ASCII) in front of each line of each comment and <b>print</b>s it to <b>file</b>.</dd> 
<dt>my $dg2ascii-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a <i>Games::Go::Sgf2Dg::Diagram</i> into ASCII. If <b>file</b> was defined in the <b>new</b> method, the ASCII is dumped into the <b>file</b>. In any case, the ASCII is returned as a string scalar. <p>Labels are restricted to one character (any characters after the first are discarded).</p> </dd> 
<dt>my $ascii = $dg2ascii-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into ASCII code - gee, that's not very hard. In fact, this method simply returns whatever is passed to it. This is really just a place-holder for more complicated converters. <p>Returns the converted text.</p> </dd> 
<dt>$dg2ascii-&gt;<b>close</b></dt> 
<dd><b>print</b>s any final text to the diagram (currently none) and closes the dg2ascii object. Also closes <b>file</b> if appropriate.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>Seems unlikely.</p>

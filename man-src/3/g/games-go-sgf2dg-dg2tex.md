---
title: "Games::Go::Sgf2Dg::Dg2TeX(3)"
name: "games-go-sgf2dg-dg2tex"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2tex/"
description: "Games::Go::Sgf2Dg::Dg2TeX – convert Games::Go::Sgf2Dg::Diagrams to TeX"
---

<p>Games::Go::Sgf2Dg::Dg2TeX – convert Games::Go::Sgf2Dg::Diagrams to TeX</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2TeX</p><pre><code> my $dg2tex = B&lt;Games::Go::Sgf2Dg::Dg2TeX-E&lt;gt&gt;new&gt; (options);
 my $tex = $dg2tex-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>A Games::Go::Sgf2Dg::Dg2TeX object converts a Games::Go::Sgf2Dg::Diagram object into TeX source code which can be used stand-alone, or it can be incorporated into larger TeX documents.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2tex = <b>Games::Go::Sgf2Dg::Dg2TeX-&gt;new</b> (?options?)</dt> 

</dl>
<p>A <b>new</b> Games::Go::D2TeX takes the following options:</p>
<dl> 
<dt><b>boardSizeX</b> =&gt; number</dt> 
 
<dt><b>boardSizeY</b> =&gt; number</dt> 
<dd>Sets the size of the board. <p>Default: 19</p> </dd> 
<dt><b>doubleDigits</b> =&gt; true | false</dt> 
<dd>Numbers on stones are wrapped back to 1 after they reach 100. Numbers associated with comments and diagram titles are not affected. <p>Default: false</p> </dd> 
<dt><b>topLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>bottomLine</b> =&gt; number (Default: 19)</dt> 
 
<dt><b>leftLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>rightLine</b> =&gt; number (Default: 19)</dt> 
<dd>The edges of the board that should be displayed. Any portion of the board that extends beyond these numbers is not included in the output.</dd> 
<dt><b>diaCoords</b> =&gt; sub { # convert $x, $y to Games::Go::Sgf2Dg::Diagram coordinates }</dt> 
<dd>This callback defines a subroutine to convert coordinates from $x, $y to whatever coordinates are used in the Games::Go::Sgf2Dg::Diagram object. The default <b>diaCoords</b> converts 1-based $x, $y to the same coordinates used in SGF format files. You only need to define this if you're using a different coordinate system in the Diagram. <p>Default: <br/> sub { my ($x, $y) = @_; <br/> $x = chr($x - 1 + ord('a')); # convert 1 to 'a', etc <br/> $y = chr($y - 1 + ord('a')); <br/> return(&quot;$x$y&quot;); }, # concatenate two letters</p> <p>See also the <b>diaCoords</b> method below.</p> </dd> 
<dt><b>file</b> =&gt; 'filename' | $descriptor | \$string | \@array</dt> 
<dd>If <b>file</b> is defined, the TeX source is dumped into the target. The target can be any of:</dd>
</dl> <dl> 
<dt>filename</dt> 
<dd>The filename will be opened using IO::File-&gt;new. The filename should include the '&gt;' or '&gt;&gt;' operator as described in 'perldoc IO::File'. TeX source is written into the file.</dd> 
<dt>descriptor</dt> 
<dd>A file descriptor as returned by IO::File-&gt;new, or a \*FILE descriptor. TeX source is written into the file.</dd> 
<dt>reference to a string scalar</dt> 
<dd>TeX source is concatenated to the end of the string.</dd> 
<dt>reference to an array</dt> 
<dd>TeX source is split on &quot;\n&quot; and each line is pushed onto the array.</dd>
</dl> <p>Default: undef</p> <dl> 
<dt><b>print</b> =&gt; sub { my ($dg2tex, @tex) = @_; ... }</dt> 
<dd>A user defined subroutine to replace the default printing method. This callback is called from the <b>print</b> method (below) with the reference to the <b>Dg2TeX</b> object and a list of lines that are part of the TeX diagram source.</dd> 
<dt><b>simple</b> =&gt; true | false</dt> 
<dd>This generates very simple TeX which may not look so good on the page, but is convenient if you intend to edit the TeX. <p>Default: false</p> </dd> 
<dt><b>twoColumn</b> =&gt; true | false</dt> 
<dd>This generates a two-column format using smaller fonts. This option forces <b>simple</b> true. <p>Default: false</p> </dd> 
<dt><b>coords</b> =&gt; true | false</dt> 
<dd>Adds coordinates to right and bottom edges. <p>Default: false</p> </dd> 
<dt><b>bigFonts</b> =&gt; true | false</dt> 
<dd>Use fonts magnified 1.2 times. <p>Default: false</p> </dd> 
<dt><b>texComments</b> =&gt; true | false</dt> 
<dd>Certain characters, when found in comments, are normally remapped as follows:  <pre>    \   =&gt;  $\backslash$
    {   =&gt;  $\lbrace$
    }   =&gt;  $\rbrace$
    $   =&gt;  \$
    &amp;   =&gt;  \&amp;
    #   =&gt;  \#
    ^   =&gt;  $\wedge$
    _   =&gt;  \_
    %   =&gt;  \%
    ~   =&gt;  $\sim$
    &lt;   =&gt;  $&lt;$
    &gt;   =&gt;  $&gt;$
    |   =&gt;  $|$
    </pre> <p>(see the TeX Book page 38). When <b>texComments</b> is specified, the mappings are suppressed so you can embed normal TeX source (like {\bf change fonts}) directly inside the comments.</p> </dd> 
<dt><b>floatControl</b> =&gt; controls which side diagrams will float on</dt> 
<dd><b>floatControl</b> is a string that controls which side diagrams floats on. An 'l' puts the diagram on the left side (text on the right), 'r' puts the diagram on the right side, 'a' alternates, and any other character places the diagram randomly. The first character is for the first diagram, second character is for the second diagram, and so on. When there is only one character left, that character controls all remaining diagrams. <p><b>floatControl</b> is used only during 'normal' formatting. It is not used with 'simple' or 'twoColumn' formats.</p> <p>Default: 'rx' # first diagram on the right, all others are random</p> <p>Default: 12</p> </dd>
</dl> <h3>Interactions between options</h3>
<p>If <b>twoColumn</b> is true, <b>simple</b> is turned on (no warning).</p> <h2>METHODS</h2>
<dl> 
<dt>$dg2tex-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2TeX options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2tex-&gt;<b>print</b> ($tex ? , ... ?)</dt> 
<dd><b>print</b>s raw TeX code to <b>file</b> as defined at <b>new</b> time. Whether or not <b>file</b> was defined, <b>print</b> accumulates the TeX code for later retrieval with <b>converted</b>.</dd> 
<dt>my $tex = $dg2tex-&gt;<b>converted</b> ($replacement_tex)</dt> 
<dd>Returns the TeX source code converted so far for the <b>Dg2TeX</b> object. If $replacement_tex is defined, the accumulated TeX source code is replaced by $replacement_tex.</dd> 
<dt>$dg2tex-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts the TeX comment character ('%') in front of each line of each comment and <b>print</b>s it to <b>file</b>.</dd> 
<dt>my $tex_source = $dg2tex-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a <i>Games::Go::Sgf2Dg::Diagram</i> into TeX. If <b>file</b> was defined in the <b>new</b> method, the TeX source is dumped into the <b>file</b>. In any case, the TeX source is returned as a string scalar.</dd> 
<dt>my $tex = $dg2tex-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into TeX code by changing certain characters that are not available in TeX cmr10 font, and by converting \n\n into \hfil\break. <b>convertText</b> behavior is modified by <b>texComments</b> and <b>simple</b> options. <p>Returns the converted text.</p> </dd> 
<dt>$dg2tex-&gt;<b>close</b></dt> 
<dd><b>print</b> the TeX closer (\bye) and close the dg2tex object. Also closes <b>file</b> if appropriate.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>Nah. At least, I don't think so. Well, I hope not.</p>

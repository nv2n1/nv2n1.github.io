---
title: "Games::Go::Sgf2Dg::Dg2Mp(3)"
name: "games-go-sgf2dg-dg2mp"
section: "3"
letter: "g"
url: "/docs/linux/man/3-games-go-sgf2dg-dg2mp/"
description: "Games::Go::Sgf2Dg::Dg2Mp – Perl extension to convert Games::Go::Sgf2Dg::Diagrams to John Hobby's MetaPost (which is adapted from Donald Knuth's Metafont)."
---

<p>Games::Go::Sgf2Dg::Dg2Mp – Perl extension to convert Games::Go::Sgf2Dg::Diagrams to John Hobby's MetaPost (which is adapted from Donald Knuth's Metafont).</p> <h2>SYNOPSIS</h2>
<p>use Games::Go::Sgf2Dg::Dg2Mp</p><pre><code> my $dg2mp = B&lt;Games::Go::Sgf2Dg::Dg2Mp-E&lt;gt&gt;new&gt; (options);
 $dg2mp-&gt;convertDiagram($diagram);</code></pre><h2>DESCRIPTION</h2>
<p>A Games::Go::Sgf2Dg::Dg2Mp object converts a Games::Go::Sgf2Dg::Diagram object into a TeX (.tex) and a MetaPost (.mp) file. The MetaPost file contains figures for each of the diagrams and overstones required to make the complete game diagram. Running MetaPost (mpost or possibly mp) on the .mp file creates a set of figure files, each of which is an Encapsulated PostScript figure. Running TeX (tex) on the .tex file creates a .dvi file which tries to include the Encapsulated PostScript figures. Running dvips on the .dvi file (from TeX) creates the final PostScript (.ps) file containing the complete game diagram.</p>
<p>See 'man mpost' (or possibly 'man 'mp') for more details of the overall MetaPost system and environment.</p> <h2>NEW</h2>
<dl> 
<dt>my $dg2mp = <b>Games::Go::Sgf2Dg::Dg2Mp-&gt;new</b> (?options?)</dt> 
<dd>A <b>new</b> Games::Go::Sgf2Dg::Dg2Mp takes the following options:</dd> 
<dt><b>boardSizeX</b> =&gt; number</dt> 
 
<dt><b>boardSizeY</b> =&gt; number</dt> 
<dd>Sets the size of the board. <p>Default: 19</p> </dd> 
<dt><b>doubleDigits</b> =&gt; true | false</dt> 
<dd>Numbers on stones are wrapped back to 1 after they reach 100. Numbers associated with comments and diagram titles are not affected. <p>Default: false</p> </dd> 
<dt><b>stone_width</b> =&gt; points</dt> 
 
<dt><b>stone_height</b> =&gt; points</dt> 
<dd>The <b>stone_width</b> and <b>stone_height</b> determine the size of the stones and diagrams. <p>If <b>stone_width</b> is not explicitly set, it is calculated from the <b>stone_fontSize</b> to allow up to three digits on a stone . The default <b>stone_fontSize</b> allows for three diagrams (with -coords) per 'letter' page if comments don't take up extra space below diagrams. If <b>doubleDigits</b> is specified, the stones and board are slightly smaller (stone 100 may look a bit cramped).</p> <p>If <b>stone_height</b> is not explicitly set, it will be 1.05 * <b>stone_width</b>, creating a slightly rectangular diagram.</p> <p>Default: undef - determined from <b>stone_fontSize</b></p> </dd> 
<dt><b>coords</b> =&gt; true | false</dt> 
<dd>Generates a coordinate grid. <p>Default: false</p> </dd> 
<dt><b>topLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>bottomLine</b> =&gt; number (Default: 19)</dt> 
 
<dt><b>leftLine</b> =&gt; number (Default: 1)</dt> 
 
<dt><b>rightLine</b> =&gt; number (Default: 19)</dt> 
<dd>The edges of the board that should be displayed. Any portion of the board that extends beyond these numbers is not included in the output.</dd> 
<dt><b>diaCoords</b> =&gt; sub { # convert $x, $y to Diagram coordinates }</dt> 
<dd>This callback defines a subroutine to convert coordinates from $x, $y to whatever coordinates are used in the Games::Go::Sgf2Dg::Diagram object. The default <b>diaCoords</b> converts 1-based $x, $y to the same coordinates used in SGF format files. You only need to define this if you're using a different coordinate system in the Diagram. <p>Default:</p>  <pre>    sub { my ($x, $y) = @_;
          $x = chr($x - 1 + ord('a')); # convert 1 to 'a', etc
          $y = chr($y - 1 + ord('a'));
          return(&quot;$x$y&quot;); },           # concatenate two letters
    </pre> <p>See also the <b>diaCoords</b> method below.</p> </dd> 
<dt><b>print</b> =&gt; sub { my ($dg2mp, @tex) = @_; ... }</dt> 
<dd>A user defined subroutine to replace the default printing method. This callback is called from the <b>print</b> method (below) with the reference to the <b>Dg2Mp</b> object and a list of lines that are part of the TeX diagram source.</dd> 
<dt><b>stone_fontName</b> =&gt; 'font' Default: 'cmssbx10'</dt> 
<dd>Quoting from the discussion on fonts in section 7 of _A User's Manual for MetaPost_ (by John D. Hobby): <p>&quot;...the new font name should be something that TEX would understand since MetaPost gets height and width information by reading the tfm file. (This is explained in The TEXbook. [5] ) It should be possible to use built-in PostScript fonts, but the names for them are system-dependent. Some systems may use rptmr or ps-times-roman instead of Times-Roman. A TEX font such as cmr10 is a little dangerous because it does not have a space character or certain ASCII symbols. In addition, MetaPost does not use the ligatures and kerning information that comes with a TEX font.&quot;</p> </dd> 
<dt><b>stone_fontSize</b> =&gt; points</dt> 
<dd>The stone_fontSize determines the size of the stones and diagrams. Stone size is chosen to allow up to three digits on a stone. <p>If <b>doubleDigits</b> is specified, the stones and board are slightly smaller (stone 100 may look a bit cramped).</p> <p>Default: 8</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$dg2mp-&gt;<b>configure</b> (option =&gt; value, ?...?)</dt> 
<dd>Change Dg2Mp options from values passed at <b>new</b> time.</dd> 
<dt>my $coord = $dg2mp-&gt;<b>diaCoords</b> ($x, $y)</dt> 
<dd>Provides access to the <b>diaCoords</b> option (see above). Returns coordinates in the converter's coordinate system for board coordinates ($x, $y). For example, to get a specific intersection structure:  <pre>    my $int = $diagram-&gt;get($dg2mp-&gt;diaCoords(3, 4));
    </pre> </dd> 
<dt>$dg2mp-&gt;<b>print</b> ($tex ? , ... ?)</dt> 
<dd><b>print</b>s raw TeX code to <b>file</b> as defined at <b>new</b> time. Whether or not <b>file</b> was defined, <b>print</b> accumulates the TeX code for later retrieval with <b>converted</b>. The TeX output filename is derived from the MetaPost filename by changing the .mp extension to .tex.</dd> 
<dt>$dg2mp-&gt;<b>print</b> ($tex ? , ... ?)</dt> 
<dd><b>print</b>s raw MetaPost code to MetaPost output file (as defined at -&gt;<b>new</b> or -&gt;<b>configure</b> time).</dd> 
<dt>my $tex = $dg2mp-&gt;<b>converted</b> ($replacement_tex)</dt> 
<dd>Returns the TeX source code converted so far for the <b>Dg2Mp</b> object. If $replacement_tex is defined, the accumulated TeX source code is replaced by $replacement_tex.</dd> 
<dt>$dg2mp-&gt;<b>comment</b> ($comment ? , ... ?)</dt> 
<dd>Inserts the TeX comment character ('%') in front of each line of each comment and <b>print</b>s it to <b>file</b>.</dd> 
<dt>my $tex_source = $dg2mp-&gt;<b>convertDiagram</b> ($diagram)</dt> 
<dd>Converts a <i>Games::Go::Sgf2Dg::Diagram</i> into TeX/MetaPost. If <b>file</b> was defined in the <b>new</b> method, the TeX source is dumped into the <b>file</b>.tex and the MetaPost source into <b>file</b>.mp. In any case, the TeX source is returned as a string scalar.</dd> 
<dt>my $tex = $dg2mp-&gt;<b>convertText</b> ($text)</dt> 
<dd>Converts $text into TeX code by changing certain characters that are not available in TeX cmr10 font, and by converting \n\n into \hfil\break. <b>convertText</b> behavior is modified by <b>texComments</b> and <b>simple</b> options. <p>Returns the converted text.</p> </dd> 
<dt>$dg2mp-&gt;<b>close</b></dt> 
<dd><b>print</b> the TeX closer (\bye) and close the dg2mp object. Also closes <b>file</b> if appropriate.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>sgf2dg(1)</dt> 
<dd>Script to convert SGF format files to Go diagrams</dd>
</dl> <h2>BUGS</h2>
<p>Is this a trick question?</p>

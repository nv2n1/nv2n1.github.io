---
title: "Bio::Graphics::Glyph::decorated_transcript(3)"
name: "bio-graphics-glyph-decorated_transcript"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-decorated_transcript/"
description: "Bio::Graphics::Glyph::decorated_transcript – draws processed transcript with protein decorations"
---

<p>Bio::Graphics::Glyph::decorated_transcript – draws processed transcript with protein decorations</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt; and L&lt;Bio::Graphics::Glyph&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>This glyph extends the functionality of the Bio::Graphics::Glyph::processed_transcript glyph and allows one to draw protein decorations (e.g., signal peptides, transmembrane domains, protein domains) on top of gene models. Currently, the glyph can draw decorations in form of colored or outlined boxes inside or around CDS segments. Protein decorations are specified at the 'mRNA' transcript level in protein coordinates. Protein coordinates are automatically mapped to nucleotide coordinates by the glyph. Decorations are allowed to span exon-exon junctions, in which case decorations are split between exons. By default, the glyph automatically assigns different colors to different types of protein decorations, whereas decorations of the same type are always assigned the same color.</p>
<p>Protein decorations are provided either with mRNA features inside GFF files (see example below) or dynamically via callback function using the <b>additional_decorations</b> option (see glyph options). The following line is an example of an mRNA feature in a GFF file that contains two protein decorations, one signal peptide predicted by SignalP and one transmembrane domain predicted by TMHMM:</p>
<p>&quot;chr1 my_source mRNA 74796 75599 . + . ID=rna_gene-1;protein_decorations=SignalP40:SP:1:23:0:my_comment,TMHMM:TM:187:209:0&quot;</p>
<p>Each protein decoration consists of six fields separated by a colon:</p>
<dl> 
<dt>1. type</dt> 
<dd>Decoration type. For example used to specify decoration source (e.g. 'SignalP40')</dd> 
<dt>2. name</dt> 
<dd>Decoration name. Used as decoration label by default (e.g. 'SP' for signal peptide)</dd> 
<dt>3. start</dt> 
<dd>Start coordinate at the protein-level (1-based coordinate)</dd> 
<dt>4. end</dt> 
<dd>End coordinate at the protein-level</dd> 
<dt>5. score</dt> 
<dd>Optional. Score associated with a decoration (e.g. Pfam E-value). This score can be used to dynamically filter or color decorations via callbacks (see glyph options).</dd> 
<dt>6. description</dt> 
<dd>Optional. User-defined description of decoration. The glyph ignores this description, but it will be made available to callback functions for inspection. Special characters like ':' or ',' that might interfere with the GFF tag parser should be avoided.</dd>
</dl>
<p>If callback functions are used as glyph parameters (see below), the callback is called for each decoration separately. That is, the callback can be called multiple times for a given CDS feature, but each time with a different decoration that overlaps with this CDS. The currently drawn (active) decoration is made available to the callback via the glyph method 'active_decoration'. The active decoration is returned in form of a Bio::Graphics::Feature object, with decoration data fields mapped to corresponding feature attributes in the following way:</p>
<ul> <li>type --&gt; $glyph-&gt;active_decoration-&gt;type</li> <li>name --&gt; $glyph-&gt;active_decoration-&gt;name</li> <li>nucleotide start coordinate --&gt; $glyph-&gt;active_decoration-&gt;start</li> <li>nucleotide end coordinate --&gt; $glyph-&gt;active_decoration-&gt;end</li> <li>protein start coordinate --&gt; $glyph-&gt;active_decoration-&gt;get_tag_values('p_start')</li> <li>protein end coordinate --&gt; $glyph-&gt;active_decoration-&gt;get_tag_values('p_end')</li> <li>score --&gt; $glyph-&gt;active_decoration-&gt;score</li> <li>description --&gt; $glyph-&gt;active_decoration-&gt;description</li>
</ul>
<p>In addition, the glyph passed to the callback allows access to the parent glyph and parent feature if required (use $glyph-&gt;parent or $glyph-&gt;parent-&gt;feature).</p> <h3>OPTIONS</h3>
<p>This glyph inherits all options from the Bio::Graphics::Glyph::processed_transcript glyph. In addition, it recognizes the following glyph-specific options:</p>

<pre>  Option          Description                                              Default
  ------          -----------                                              -------
  -decoration_visible       
  
                  Specifies whether decorations should be visible          false
                  or not. For selective display of individual 
                  decorations, specify a callback function and 
                  return 1 or 0 after inspecting the active decoration
                  of the glyph. 
  -decoration_color
  
                  Decoration background color. If no color is              &lt;auto&gt;
                  specified, colors are assigned automatically by
                  decoration type and name, whereas decorations of 
                  identical type and name are assigned the same color.
                  A special color 'transparent' can be used here in 
                  combination with the option 'decoration_border' to 
                  draw decorations as outlines.
                            
  -decoration_border
  
                  Decoration border style. By default, decorations are     0 (none)
                  drawn without border ('none' or 0). Other valid 
                  options here include 'solid' or 'dashed'.
                            
  -decoration_border_color
  
                  Color of decoration border.                              black 
                            
  -decoration_label
                  Decoration label. If not specified, the second data      true
                  field of the decoration is used as label. Set this       (decoration name)
                  option to 0 to get unlabeled decorations. If the label 
                  text extends beyond the size of the decorated segment, 
                  the label will be clipped. Clipping does not occur 
                  for SVG output.
  -decoration_label_position
  
                  Position of decoration label. Labels can be drawn        inside 
                  'inside' decorations (default) or 'above' and 'below'
                  decorations.
                  
  -decoration_label_color
  
                  Decoration label color. If not specified, this color 
                  is complementary to decoration_color (e.g., yellow text 
                  on blue background, white on black, etc.). If the 
                  decoration background color is transparent and no
                  decoration label color is specified, the foreground color 
                  of the underlying transcript glyph is used as default.
  -additional_decorations
   
                  Additional decorations to those specified in the GFF     undefined 
                  file. Expected is a string in the same format as 
                  described above for GFF files. 
                  This parameter is intended to be used as callback 
                  function, which inspects the currently processed
                  transcript feature (first parameter to callback) 
                  and returns additional protein decorations that 
                  should be drawn.
  -decoration_height
                  
                  Decoration height. Unless specified otherwise,           CDS height-2
                  the height of the decoration is the height of the 
                  underlying transcript glyph minus 2, such that 
                  the decoration is drawn within transcript boundaries.
  -decoration_position       
  
                  Currently decorations can only be drawn inside           inside 
                  CDS segments.
                            
  -flip_minus
  
                  If set to 1, features on the negative strand will be     false 
                  drawn flipped. This is not particularly useful in 
                  GBrowse, but becomes handy if multiple features should 
                  be drawn within the same panel, left-aligned, and on 
                  top of each other, for example to allow for easy gene 
                  structure comparisons.
</pre> <h2>BUGS</h2>
<p>Strandedness arrows are decorated incorrectly. Currently, the glyph plots a rectangular box over the arrow instead of properly coloring the arrow.</p>
<p>Overlapping decorations are drawn on top of each other without particular order. The only solution to this problem at this point is to reduce decorations to a non-overlapping set.</p>
<p>For SVG output or if drawn not inside decorations, decoration labels are not clipped. Similar as for overlapping decorations, this can result in labels being drawn on top of each other.</p>
<p>Please report all errors.</p> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Panel, Bio::Graphics::Glyph, Bio::Graphics::Glyph::decorated_gene, Bio::Graphics::Glyph::processed_transcript</p> <h2>AUTHOR</h2>
<p>Christian Frech &lt;cfa24@sfu.ca&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>

---
title: "LaTeX::Table::Themes::ThemeI(3)"
name: "latex-table-themes-themei"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-table-themes-themei/"
description: "LaTeX::Table::Themes::ThemeI – Interface for LaTeX table themes."
---

<p>LaTeX::Table::Themes::ThemeI – Interface for LaTeX table themes.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyThemes::Custom;
  use Moose;
  
  with 'LaTeX::Table::Themes::ThemeI';
  
  sub _definition {
      return { CENTRALPARK =&gt;
       {
          'HEADER_FONT_STYLE'  =&gt; 'bf',
          'HEADER_FONT_COLOR'  =&gt; 'white',
          'HEADER_BG_COLOR'    =&gt; 'latextbl',
          'DATA_BG_COLOR_ODD'  =&gt; 'latextbl!25',
          'DATA_BG_COLOR_EVEN' =&gt; 'latextbl!10',
          'DEFINE_COLORS'      =&gt; '\definecolor{latextbl}{RGB}{93,127,114}',
          'HEADER_CENTERED'    =&gt; 1,
          'VERTICAL_RULES'     =&gt; [ 1, 0, 0 ],
          'HORIZONTAL_RULES'   =&gt; [ 1, 1, 0 ],
          'BOOKTABS'           =&gt; 0,
          'EXTRA_ROW_HEIGHT'   =&gt; '1pt',
      }};
  }
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This is the theme interface (or Moose role), that all theme objects must use.</p> <h2>CREATING THEMES</h2>
<p>A theme is defined as an hash reference containing all options:</p>

<pre>  # a very ugly theme...
  my $theme = { 
              'Duisburg' =&gt; {
                  'HEADER_FONT_STYLE'  =&gt; 'sc',
                  'HEADER_FONT_COLOR'  =&gt; 'white',
                  'HEADER_BG_COLOR'    =&gt; 'blue',
                  'HEADER_CENTERED'    =&gt; 1,
                  'DATA_BG_COLOR_ODD'  =&gt; 'blue!30',
                  'DATA_BG_COLOR_EVEN' =&gt; 'blue!10',
                  'CAPTION_FONT_STYLE' =&gt; 'sc',
                  'VERTICAL_RULES'     =&gt; [ 1, 2, 1 ],
                  'HORIZONTAL_RULES'   =&gt; [ 1, 2, 0 ],
                  'EXTRA_ROW_HEIGHT'   =&gt; '2pt',
                  'BOOKTABS'           =&gt; 0,
              },
          };
</pre>
<dl> 
<dt>Fonts</dt> 
<dd>&quot;HEADER_FONT_STYLE&quot;, &quot;CAPTION_FONT_STYLE&quot;. Valid values are <i>bf</i> (bold), <i>it</i> (italics), <i>sc</i> (caps) and <i>tt</i> (typewriter). When this option is undef, then header (or caption, respectively) is written in normal font.</dd> 
<dt>Colors</dt> 
<dd>&quot;HEADER_FONT_COLOR&quot; can be used to specify a different font color for the header. Requires the &quot;xcolor&quot; LaTeX package. <p>Set &quot;HEADER_BG_COLOR&quot; to use a background color in the header, &quot;DATA_BG_COLOR_EVEN&quot; and &quot;DATA_BG_COLOR_ODD&quot; for even and odd data rows. Requires the &quot;colortbl&quot; and the &quot;xcolor&quot; LaTeX package.</p> <p>You can define colors with &quot;DEFINE_COLORS&quot;, for example:</p>  <pre>  'DEFINE_COLORS'      =&gt; '\definecolor{latextbl}{RGB}{78,130,190}',
    </pre> </dd> 
<dt>Rules</dt> 

</dl> <dl> 
<dt>&quot;VERTICAL_RULES&quot;, &quot;HORIZONTAL_RULES&quot;</dt> 
<dd>A reference to an array with three integers, e.g. &quot;[ 1, 2, 0 ]&quot;. The first integer defines the number of outer rules. The second the number of rules after the header and after the first column. The third is the number of inner rules. For example <i>Dresden</i> is defined as:  <pre>  'Dresden' =&gt; {
      ...  
      'VERTICAL_RULES'     =&gt; [ 1, 2, 1 ],
      'HORIZONTAL_RULES'   =&gt; [ 1, 2, 0 ],
  }
    </pre> <p>The first integers define one outer rule - vertical and horizontal. So a box is drawn around the table. The second integers define two rules between header and table and two vertical rules between first and second column. And finally the third integers define that columns are separated by a single vertical rule whereas rows are not separated by horizontal lines.</p> </dd> 
<dt>&quot;RULES_COLOR_GLOBAL&quot;</dt> 
<dd>If your theme uses the &quot;colortbl&quot; LaTeX package, this command should handle the coloring of the rules. See the &quot;colortbl&quot; documentation.  <pre>  'RULES_COLOR_GLOBAL' =&gt;
      '\arrayrulecolor{white}\doublerulesepcolor{black}',
    </pre> </dd> 
<dt>&quot;RULES_WIDTH_GLOBAL&quot;</dt> 
<dd>Code that controls the width of the rules. See for example the &quot;colortbl&quot; documentation.  <pre> 'RULES_WIDTH_GLOBAL' =&gt;
     '\setlength\arrayrulewidth{1pt}\setlength\doublerulesep{0pt}',
    </pre> </dd> 
<dt>&quot;RULES_CMD&quot;</dt> 
<dd>A reference to an array with four LaTeX commands for the top, mid (between header and data), inner and bottom rules.  <pre>  RULES_CMD =&gt; [ '\toprule', '\midrule', '\midrule', '\bottomrule' ];
    </pre> </dd> 
<dt>&quot;BOOKTABS&quot;</dt> 
<dd>Use the &quot;booktabs&quot; LaTeX package for &quot;Publication quality tables&quot;. Instead of &quot;\hline&quot;, &quot;LaTeX::Table&quot; then uses &quot;\toprule&quot;, &quot;\midrule&quot; and &quot;\bottomrule&quot;. 0 (don't use this package) or 1 (use it). A shortcut for  <pre>  RULES_CMD =&gt; [ '\toprule', '\midrule', '\midrule', '\bottomrule' ];
    </pre> </dd>
</dl> 
<dl> 
<dt>Misc</dt> 

</dl> <dl> 
<dt>&quot;EXTRA_ROW_HEIGHT&quot;</dt> 
<dd>Will set &quot;\extrarowheight&quot; in the floating environment. Requires the &quot;array&quot; LaTeX package.</dd> 
<dt>&quot;STUB_ALIGN&quot;</dt> 
<dd>Defines how the left-hand column, the stub, is aligned. Default is 'l' (left aligned).</dd> 
<dt>&quot;HEADER_CENTERED&quot;</dt> 
<dd>This controls the alignment of the header columns, excluding the stub when &quot;STUB_ALIGN&quot; is defined. Valid values are 0 (not centered) or 1 (centered). Typically, it is recommended to center headers, but sometimes this does not look right. In this case, (left) align the header manually.</dd>
</dl> 
<p>You can either quickly add themes after initiation of an LaTeX::Table:</p>

<pre>  $table-&gt;set_custom_themes($theme);
</pre>
<p>Or, you can build a &quot;THEME MODULE&quot; and extend the list of predefined themes.</p> <h2>THEME MODULE</h2>
<p>Now, to build a theme that you can easily load, take the &quot;SYNOPSIS&quot; template, change it and then make it accessible in &quot;LaTeX::Table&quot; by saving it under the &quot;LaTeX::Table::Themes::*&quot; namespace.</p>
<p>Alternatively, you can use the <b>search_path()</b> method to add custom paths. For example save the &quot;SYNOPSIS&quot; module as &quot;./MyThemes/Custom.pm&quot; and then add &quot;MyThemes&quot; in the script that uses the new theme:</p>

<pre>  # in ./script.pl
  $table-&gt;search_path( add =&gt; 'MyThemes');
</pre>
<p>If your theme looks nice, please contribute it.</p> <h2>SEE ALSO</h2>
<p>LaTeX::Table</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010 &quot;&lt;limaone@cpan.org&gt;&quot;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>

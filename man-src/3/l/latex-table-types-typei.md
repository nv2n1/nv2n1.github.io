---
title: "LaTeX::Table::Types::TypeI(3)"
name: "latex-table-types-typei"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-table-types-typei/"
description: "LaTeX::Table::Types::TypeI – Interface for LaTeX table types."
---

<p>LaTeX::Table::Types::TypeI – Interface for LaTeX table types.</p> <h2>DESCRIPTION</h2>
<p>This is the type interface (or Moose role), that all type objects must use. LaTeX::Table delegates the LaTeX code generation to type objects. It stores all information we have in easy to use &quot;TEMPLATE VARIABLES&quot;. LaTeX::Table ships with very flexible templates, but it is possible to use the template variables defined here to build custom templates.</p> <h2>INTERFACE</h2>
<dl> 
<dt>&quot;generate_latex_code&quot;</dt> 

</dl> <h2>TEMPLATE VARIABLES</h2>
<p>Most options are accessible here:</p>
<dl> 
<dt>&quot;CENTER, LEFT, RIGHT&quot;</dt> 
<dd>Example:  <pre>  [% IF CENTER %]\centering
  [% END %]
    </pre> </dd> 
<dt>&quot;ENVIRONMENT, STAR, POSITION, SIDEWAYS&quot;</dt> 
<dd>These options for floating environments are typically used like:  <pre>  [% IF ENVIRONMENT %]\begin{[% ENVIRONMENT %][% IF STAR %]*[% END %]}[% IF POSITION %][[% POSITION %]][% END %]
  ...
  [% END %]
  # the tabular environment here
  ...
  [% IF ENVIRONMENT %] ...
  \end{[% ENVIRONMENT %][% IF STAR %]*[% END %]}[% END %]
    </pre> </dd> 
<dt>&quot;CAPTION_TOP, CAPTION_CMD, SHORTCAPTION, CAPTION, CONTINUED, CONTINUEDMSG&quot;</dt> 
<dd>The variables to build the caption command. Note that there is NO template for the &quot;maincaption&quot; option. &quot;CAPTION&quot; already includes this maincaption if specified.</dd> 
<dt>&quot;LABEL&quot;</dt> 
<dd>The label:  <pre> [% IF LABEL %]\label{[% LABEL %]}[% END %]
    </pre> </dd> 
<dt>&quot;TABULAR_ENVIRONMENT, WIDTH, COLDEF&quot;</dt> 
<dd>These three options define the tabular environment:  <pre>  \begin{[% TABULAR_ENVIRONMENT %]}[% IF WIDTH %]{[% WIDTH %]}[% END %]{[% COLDEF %]}
    </pre> </dd> 
<dt>&quot;FONTFAMILY, FONTSIZE&quot;</dt> 
<dd>Example:  <pre>  [% IF FONTSIZE %]\[% FONTSIZE %]
  [% END %][% IF FONTFAMILY %]\[% FONTFAMILY %]family
  [% END %]
    </pre> </dd> 
<dt>&quot;TABLEHEADMSG, TABLETAIL, TABLELASTTAIL, XENTRYSTRETCH&quot;</dt> 
<dd>For the multi-page tables.</dd> 
<dt>&quot;MAXWIDTH, FOOTTABLE&quot;</dt> 
<dd>Currently only used by LaTeX::Table::Types::Ctable.</dd>
</dl>
<p>In addition, some variables already contain formatted LaTeX code:</p>
<dl> 
<dt>&quot;HEADER_CODE&quot;</dt> 
<dd>The formatted header:  <pre>  \toprule
  \multicolumn{2}{c}{Item} &amp;             \\
  \cmidrule(r){1-2}
  Animal                   &amp; Description &amp; Price \\
  \midrule
    </pre> </dd> 
<dt>&quot;DATA_CODE&quot;</dt> 
<dd>The formatted data:  <pre>  Gnat      &amp; per gram &amp; 13.65 \\
            &amp; each     &amp; 0.01  \\
  Gnu       &amp; stuffed  &amp; 92.59 \\
  Emu       &amp; stuffed  &amp; 33.33 \\
  Armadillo &amp; frozen   &amp; 8.99  \\
  \bottomrule
    </pre> </dd> 
<dt>&quot;RESIZEBOX_BEGIN_CODE, RESIZEBOX_END_CODE&quot;</dt> 
<dd>Everything between these two template variables is resized according the &quot;resizebox&quot; option.</dd> 
<dt>&quot;EXTRA_ROW_HEIGHT_CODE, DEFINE_COLORS_CODE, RULES_COLOR_GLOBAL_CODE, RULES_WIDTH_GLOBAL_CODE&quot;</dt> 
<dd>Specified by the theme. &quot;EXTRA_ROW_HEIGHT_CODE&quot; will contain the corresponding LaTeX extrarowheight command, e.g for '1pt':  <pre>    \setlength{\extrarowheight}{1pt}
    </pre> <p>Otherwise it will contain the empty string. The other template variables will contain the command specified by the corresponding theme option.</p> </dd>
</dl>
<p>Finally, some variables allow access to internal &quot;LaTeX::Table&quot; variables:</p>
<dl> 
<dt>&quot;LT_NUM_COLUMNS&quot;</dt> 
<dd>Contains the number of columns of the table.</dd> 
<dt>&quot;LT_BOTTOM_RULE_CODE&quot;</dt> 
<dd>Code that draws the rules at the bottom of the table according the theme options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>LaTeX::Table</p>
<p>The predefined templates: LaTeX::Table::Types::Std, LaTeX::Table::Types::Ctable, LaTeX::Table::Types::Longtable, LaTeX::Table::Types::Xtab</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010 &quot;&lt;limaone@cpan.org&gt;&quot;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>

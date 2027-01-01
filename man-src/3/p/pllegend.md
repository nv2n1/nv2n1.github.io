---
title: "pllegend(3)"
name: "pllegend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pllegend/"
description: "pllegend – Plot legend using discretely annotated filled boxes, lines, and/or lines of symbols"
---

<p><b>pllegend</b> - Plot legend using discretely annotated filled boxes, lines, and/or lines of symbols</p> <h2>SYNOPSIS</h2>
<pre><code>pllegend(p_legend_width, p_legend_height, opt, position, x, y, plot_width, bg_color, bb_color, bb_style, nrow, ncolumn, nlegend, opt_array, text_offset, text_scale, text_spacing, test_justification, text_colors, text, box_colors, box_patterns, box_scales, box_line_widths, line_colors, line_styles, line_widths, symbol_colors, symbol_scales, symbol_numbers, symbols)</code></pre><h2>DESCRIPTION</h2>
<p>Routine for creating a discrete plot legend with a plotted filled box, line, and/or line of symbols for each annotated legend entry. (See <b>plcolorbar</b>(3plplot) for similar functionality for creating continuous color bars.) The arguments of pllegend provide control over the location and size of the legend as well as the location and characteristics of the elements (most of which are optional) within that legend. The resulting legend is clipped at the boundaries of the current subpage. (N.B. the adopted coordinate system used for some of the parameters is defined in the documentation of the <i>position</i> parameter.)</p>
<p>Redacted form: <b>pllegend(p_legend_width, p_legend_height, opt, position, x, y, plot_width, bg_color, bb_color, bb_style, nrow, ncolumn, opt_array, text_offset, text_scale, text_spacing, test_justification, text_colors, text, box_colors, box_patterns, box_scales, box_line_widths, line_colors, line_styles, line_widths, symbol_colors, symbol_scales, symbol_numbers, symbols)</b></p>
<p>This function is used in examples 4, 26, and 33.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_legend_width</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the legend width in adopted coordinates. This quantity is calculated from <i>plot_width</i>, <i>text_offset</i>, <i>ncolumn</i> (possibly modified inside the routine depending on <i>nlegend</i> and <i>nrow</i>), and the length (calculated internally) of the longest text string.</dd> 
<dt><i>p_legend_height</i> (<b>PLFLT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the legend height in adopted coordinates. This quantity is calculated from <i>text_scale</i>, <i>text_spacing</i>, and <i>nrow</i> (possibly modified inside the routine depending on <i>nlegend</i> and <i>nrow</i>).</dd> 
<dt><i>opt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd><i>opt</i> contains bits controlling the overall legend. If the PL_LEGEND_TEXT_LEFT bit is set, put the text area on the left of the legend and the plotted area on the right. Otherwise, put the text area on the right of the legend and the plotted area on the left. If the PL_LEGEND_BACKGROUND bit is set, plot a (semitransparent) background for the legend. If the PL_LEGEND_BOUNDING_BOX bit is set, plot a bounding box for the legend. If the PL_LEGEND_ROW_MAJOR bit is set and (both of the possibly internally transformed) <i>nrow</i> &gt; 1 and <i>ncolumn</i> &gt; 1, then plot the resulting array of legend entries in row-major order. Otherwise, plot the legend entries in column-major order.</dd> 
<dt><i>position</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd><i>position</i> contains bits which control the overall position of the legend and the definition of the adopted coordinates used for positions just like what is done for the position argument for <b>plcolorbar</b>(3plplot). However, note that the defaults for the position bits (see below) are different than the <b>plcolorbar</b>(3plplot) case. The combination of the PL_POSITION_LEFT, PL_POSITION_RIGHT, PL_POSITION_TOP, PL_POSITION_BOTTOM, PL_POSITION_INSIDE, and PL_POSITION_OUTSIDE bits specifies one of the 16 possible standard positions (the 4 corners and centers of the 4 sides for both the inside and outside cases) of the legend relative to the adopted coordinate system. The corner positions are specified by the appropriate combination of two of the PL_POSITION_LEFT, PL_POSITION_RIGHT, PL_POSITION_TOP, and PL_POSITION_BOTTOM bits while the sides are specified by a single value of one of those bits. The adopted coordinates are normalized viewport coordinates if the PL_POSITION_VIEWPORT bit is set or normalized subpage coordinates if the PL_POSITION_SUBPAGE bit is set. Default position bits: If none of PL_POSITION_LEFT, PL_POSITION_RIGHT, PL_POSITION_TOP, or PL_POSITION_BOTTOM are set, then use the combination of PL_POSITION_RIGHT and PL_POSITION_TOP. If neither of PL_POSITION_INSIDE or PL_POSITION_OUTSIDE is set, use PL_POSITION_INSIDE. If neither of PL_POSITION_VIEWPORT or PL_POSITION_SUBPAGE is set, use PL_POSITION_VIEWPORT.</dd> 
<dt><i>x</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>X offset of the legend position in adopted coordinates from the specified standard position of the legend. For positive x, the direction of motion away from the standard position is inward/outward from the standard corner positions or standard left or right positions if the PL_POSITION_INSIDE/PL_POSITION_OUTSIDE bit is set in <i>position</i>. For the standard top or bottom positions, the direction of motion is toward positive X.</dd> 
<dt><i>y</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Y offset of the legend position in adopted coordinates from the specified standard position of the legend. For positive y, the direction of motion away from the standard position is inward/outward from the standard corner positions or standard top or bottom positions if the PL_POSITION_INSIDE/PL_POSITION_OUTSIDE bit is set in <i>position</i>. For the standard left or right positions, the direction of motion is toward positive Y.</dd> 
<dt><i>plot_width</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Horizontal width in adopted coordinates of the plot area (where the colored boxes, lines, and/or lines of symbols are drawn) of the legend.</dd> 
<dt><i>bg_color</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The cmap0 color of the background for the legend (PL_LEGEND_BACKGROUND).</dd> 
<dt><i>bb_color</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The cmap0 color of the bounding-box line for the legend (PL_LEGEND_BOUNDING_BOX).</dd> 
<dt><i>bb_style</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The pllsty style number for the bounding-box line for the legend (PL_LEGEND_BACKGROUND).</dd> 
<dt><i>nrow</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of rows in the matrix used to render the <i>nlegend</i> legend entries. For internal transformations of <i>nrow</i>, see further remarks under <i>nlegend</i>.</dd> 
<dt><i>ncolumn</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>The number of columns in the matrix used to render the <i>nlegend</i> legend entries. For internal transformations of <i>ncolumn</i>, see further remarks under <i>nlegend</i>.</dd> 
<dt><i>nlegend</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Number of legend entries. The above <i>nrow</i> and <i>ncolumn</i> values are transformed internally to be consistent with <i>nlegend</i>. If either <i>nrow</i> or <i>ncolumn</i> is non-positive it is replaced by 1. If the resulting product of <i>nrow</i> and <i>ncolumn</i> is less than <i>nlegend</i>, the smaller of the two (or <i>nrow</i>, if <i>nrow</i> == <i>ncolumn</i>) is increased so the product is &gt;= <i>nlegend</i>. Thus, for example, the common <i>nrow</i> = 0, <i>ncolumn</i> = 0 case is transformed internally to <i>nrow</i> = <i>nlegend</i>, <i>ncolumn</i> = 1; i.e., the usual case of a legend rendered as a single column.</dd> 
<dt><i>opt_array</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector of <i>nlegend</i> values of options to control each individual plotted area corresponding to a legend entry. If the <i>PL_LEGEND_NONE</i> bit is set, then nothing is plotted in the plotted area. If the <i>PL_LEGEND_COLOR_BOX</i>, <i>PL_LEGEND_LINE</i>, and/or <i>PL_LEGEND_SYMBOL</i> bits are set, the area corresponding to a legend entry is plotted with a colored box; a line; and/or a line of symbols.</dd> 
<dt><i>text_offset</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Offset of the text area from the plot area in units of character width.</dd> 
<dt><i>text_scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Character height scale for text annotations.</dd> 
<dt><i>text_spacing</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Vertical spacing in units of the character height from one legend entry to the next.</dd> 
<dt><i>text_justification</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Justification parameter used for text justification. The most common values of text_justification are 0., 0.5, or 1. corresponding to a text that is left justified, centred, or right justified within the text area, but other values are allowed as well.</dd> 
<dt><i>text_colors</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> cmap0 text colors.</dd> 
<dt><i>text</i> (<b>PLCHAR_MATRIX</b>(3plplot), input)</dt> 
<dd>A vector of <i>nlegend</i> UTF-8 character strings containing the legend annotations.</dd> 
<dt><i>box_colors</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> cmap0 colors for the discrete colored boxes (<i>PL_LEGEND_COLOR_BOX</i>).</dd> 
<dt><i>box_patterns</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> patterns (plpsty indices) for the discrete colored boxes (<i>PL_LEGEND_COLOR_BOX</i>).</dd> 
<dt><i>box_scales</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> scales (units of fraction of character height) for the height of the discrete colored boxes (<i>PL_LEGEND_COLOR_BOX</i>).</dd> 
<dt><i>box_line_widths</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> line widths for the patterns specified by box_patterns (<i>PL_LEGEND_COLOR_BOX</i>).</dd> 
<dt><i>line_colors</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> cmap0 line colors (<i>PL_LEGEND_LINE</i>).</dd> 
<dt><i>line_styles</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> line styles (plsty indices) (<i>PL_LEGEND_LINE</i>).</dd> 
<dt><i>line_widths</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> line widths (<i>PL_LEGEND_LINE</i>).</dd> 
<dt><i>symbol_colors</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> cmap0 symbol colors (<i>PL_LEGEND_SYMBOL</i>).</dd> 
<dt><i>symbol_scales</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> scale values for the symbol height (<i>PL_LEGEND_SYMBOL</i>).</dd> 
<dt><i>symbol_numbers</i> (<b>PLINT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing <i>nlegend</i> numbers of symbols to be drawn across the width of the plotted area (<i>PL_LEGEND_SYMBOL</i>).</dd> 
<dt><i>symbols</i> (<b>PLCHAR_MATRIX</b>(3plplot), input)</dt> 
<dd>A vector of <i>nlegend</i> UTF-8 character strings containing the legend symbols. (<i>PL_LEGEND_SYMBOL</i>).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

---
title: "Excel::Template::Container::Format(3)"
name: "excel-template-container-format"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-format/"
description: "Excel::Template::Container::Format – Excel::Template::Container::Format"
---

<p>Excel::Template::Container::Format – Excel::Template::Container::Format</p> <h2>PURPOSE</h2>
<p>To format all children according to the parameters</p> <h2>NODE NAME</h2>
<p>FORMAT</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container</p> <h2>ATTRIBUTES</h2>
<p>Boolean attributes should be set to 1, 0, true, or false.</p>
<p>Color values can be the color name or the color index. See &quot;COLOURS IN EXCEL&quot; in Spreadsheet::WriteExcel</p>
<ul> <li>align <p>Set to either left, center, right, fill, or justify. Default is left. See also valign.</p> </li> <li>bg_color <p>Set to a color value. Default is none.</p> </li> <li>bold <p>This will set bold to on or off, depending on the boolean value.</p> </li> <li>border <p>Set the border for all for edges of a cell. Also see bottom, top, left, and right. Valid values are 0 - 7.</p> <p>See &quot;<b>set_border()</b>&quot; in Spreadsheet::WriteExcel</p> </li> <li>border_color <p>Sets the color value for the border. See also border, top_color, bottom_color, left_color and right_color.</p> </li> <li>bottom <p>See border.</p> </li> <li>bottom_color <p>See border_color</p> </li> <li>color <p>This will set the color of the text, depending on color value. Default is black.</p> </li> <li>fg_color <p>Set to a color value. This color will be used in foreground of some patterns. See color to change the color of text. Also see bg_color and pattern.</p> </li> <li>font <p>This will sent the font face. Default is Arial.</p> </li> <li>font_outline <p>This will set font_outline to on or off, depending on the boolean value. (q.v. OUTLINE tag)</p> </li> <li>font_shadow <p>This will set font_shadow to on or off, depending on the boolean value. (q.v. SHADOW tag). This only applies to Excel for Macintosh.</p> </li> <li>font_strikeout <p>This will set font_strikeout to on or off, depending on the boolean value. (q.v. STRIKEOUT tag)</p> </li> <li>hidden <p>This will set whether the cell is hidden to on or off, depending on the boolean value.</p> </li> <li>indent <p>Set the indentation level for a cell. Positive integers are allowed.</p> </li> <li>italic <p>This will set italic to on or off, depending on the boolean value. (q.v. ITALIC tag)</p> </li> <li>left <p>See border.</p> </li> <li>left_color <p>See border_color.</p> </li> <li>num_format <p>Set to the index of one of Excel's built-in number formats. See &quot;<b>set_num_format()</b>&quot; in Spreadsheet::WriteExcel</p> </li> <li>pattern <p>Set to an integer, 0 - 18. Sets the background fill pattern of a ell. Default is 1, solid.</p> </li> <li>right <p>See border.</p> </li> <li>right_color <p>See border color.</p> </li> <li>rotation <p>Set the rotation of the text in a cell. The rotation can be any angle in the range -90 to 90 degrees. The angle 270 is also supported. This indicates text where the letters run from top to bottom.</p> </li> <li>shrink <p>A boolean value. If true, text will shrink to fit a cell.</p> </li> <li>size <p>This will set the size of the font. Default is 10. Unless a row height is specifically set, the row will grow taller as necessary.</p> </li> <li>text_justlast <p>A boolean value to justify the last line. Only applies to Far Eastern versions of Excel.</p> </li> <li>text_wrap <p>A boolean value. When set to true, text will wrap in a cell instead of crossing over into empty cells. If the row height is not set, the row will grow taller to accommodate the wrapping text.</p> </li> <li>top <p>See border.</p> </li> <li>top_color <p>See border_color</p> </li> <li>valign <p>Set to top, vcenter, bottom, or vjustify. Default is vcenter. See also align.</p> </li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;format bold=&quot;1&quot;&gt;
    ... Children here
  &lt;/format&gt;
</pre>
<p>In the above example, the children will be displayed (if they are displaying elements) in a bold format. All other formatting will remain the same and the &quot;bold&quot;-ness will end at the end tag.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>BOLD, HIDDEN, ITALIC, OUTLINE, SHADOW, STRIKEOUT</p>

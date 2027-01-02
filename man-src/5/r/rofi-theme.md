---
title: "rofi-theme(5)"
name: "rofi-theme"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-theme/"
description: "rofi-theme – Rofi theme format files"
---

<p><b>rofi-theme</b> - Rofi theme format files</p> <h2>Getting started with theming</h2>
<p>The easiest way to get started theming rofi is by modifying your existing theme.</p>
<p>Themes can be modified/tweaked by adding theming elements to the end of the</p>
<p>config file. The default location of this file is <b>~/.config/rofi/config.rasi</b>, if the file does not exists, you can create it.</p>
<p>A basic config:</p>
<dl> 
 
<dd> <pre>configuration {
  modes: [ combi ];
  combi-modes: [ window, drun, run ];
}
@theme &quot;gruvbox-light&quot;
 
/* Insert theme modifications after this */
    </pre> </dd>
</dl>
<p>For example if we want to change the <b>Type to filter</b> text in the entry box we append the following:</p>
<dl> 
 
<dd> <pre>entry {
    placeholder: &quot;Type here&quot;;
}
    </pre> </dd>
</dl>
<p>In the above section, <b>entry</b> indicates the widget, <b>placeholder</b> is the property we want to modify and we set it to the string <b>&quot;Type here&quot;</b>. To find the commonly available widgets in rofi, see the `Basic structure' section.</p>
<p>To change the mouse over cursor to a pointer, add:</p>
<dl> 
 
<dd> <pre>entry {
    placeholder: &quot;Type here&quot;;
    cursor: pointer;
}
    </pre> </dd>
</dl>
<p>For the next modification, we want to add the icon after each text element and increase the size. First we start by modifying the <b>element</b> widget:</p>
<dl> 
 
<dd> <pre>element {
  orientation: horizontal;
  children: [ element-text, element-icon ];
  spacing: 5px;
}
    </pre> </dd>
</dl>
<p>Resulting in the following packing:</p>
<dl> 
 
<dd> <pre>┌─────────────────────────────────────────────────────────────────────┐ 
│ element                                                             │ 
│ ┌─────────────────────────────────────────────┐ ┌─────────────────┐ │ 
│ │element─text                                 │ │ element─icon    │ │ 
│ └─────────────────────────────────────────────┘ └─────────────────┘ │ 
└─────────────────────────────────────────────────────────────────────┘ 
    </pre> </dd>
</dl>
<p>The <b>element</b> (container) widget hold each entry in the <b>listview</b>, we add the two pre-defined children in the order we want to show. We also specify the packing direction (<b>orientation</b>) and the spacing between the children (<b>spacing</b>). We specify the space between the two children in absolute pixels (<b>px</b>).</p>
<p>To increase the icon-size, we need to modify the <b>element-icon</b> widget.</p>
<dl> 
 
<dd> <pre>element-icon {
    size: 2.5em;
}
    </pre> </dd> 
 
<dd> <pre>┌─────────────────────────────────────────────────────────────────────┐ 
│ element                                                             │ 
│ ┌─────────────────────────────────────────────┐ ┌─────────────────┐ │ 
│ │element─text                                 │ │    element      │ │ 
│ │                                             │ │       ─         │ │ 
│ │                                             │ │     icon        │ │ 
│ └─────────────────────────────────────────────┘ └─────────────────┘ │ 
└─────────────────────────────────────────────────────────────────────┘ 
    </pre> </dd>
</dl>
<p>In this example we specify the size in the em (https://www.w3.org/Style/LieBos3e/em) unit.</p>
<p>Now lets change the text color of both the <b>entry</b> and the <b>element-text</b> widget to red and background to blue.</p>
<dl> 
 
<dd> <pre>entry, element-text {
  text-color: red;
  background-color: rgb(0,0,255);
}
    </pre> </dd>
</dl>
<p>Here we use two different methods of writing down the color, for <b>text-color</b> we used a named color, for <b>background-color</b> we specify it in <b>rgb</b>. We also specify the property for multiple widgets by passing a comma separated list of widget names.</p>
<p>If you want to center the text relative to the icon, we can set this:</p>
<dl> 
 
<dd> <pre>element-text {
    vertical-align: 0.5;
}
    </pre> </dd> 
 
<dd> <pre>┌─────────────────────────────────────────────────────────────────────┐ 
│ element                                                             │ 
│ ┌─────────────────────────────────────────────┐ ┌─────────────────┐ │ 
│ │                                             │ │    element      │ │ 
│ │element-text                                 │ │       ─         │ │ 
│ │                                             │ │     icon        │ │ 
│ └─────────────────────────────────────────────┘ └─────────────────┘ │ 
└─────────────────────────────────────────────────────────────────────┘ 
    </pre> </dd>
</dl>
<p>We can also customize the cursor’s color, width, and choose to hide it when the input box is empty. You could, for example, create a crimson block cursor that only appears when text is entered, like this:</p>
<dl> 
 
<dd> <pre>entry {
  cursor-color: rgb(220,20,60);
  cursor-width: 8px;
  hide-cursor-on-empty: true;
}
    </pre> </dd>
</dl>
<p>By default, the <b>cursor-color</b> will be the same as the <b>text-color</b>. The <b>cursor-width</b> will always default to 2 pixels and <b>hide-cursor-on-empty</b> is set to false.</p>
<p>If you want to see the complete theme, including the modification you can run:</p>
<dl> 
 
<dd> <pre>rofi -dump-theme
    </pre> </dd>
</dl> <h2>Default theme loading</h2>
<p>By default, rofi loads the default theme. This theme is <b>always</b> loaded. The default configuration contains:</p>
<dl> 
 
<dd> <pre>@theme &quot;default&quot;
    </pre> </dd>
</dl>
<p>To unload the default theme, and load another theme, add the <b>@theme</b> statement to your <b>config.rasi</b> file.</p>
<p>If you have a theme loaded via <b>@theme</b> or use the default theme, you can tweak it by adding overriding elements at the end of your <b>config.rasi</b> file.</p>
<p>For the difference between <b>@import</b> and <b>@theme</b> see the <b>Multiple file handling</b> section in this manpage.</p>
<p>To see the default theme, run the following command:</p>
<dl> 
 
<dd> <pre>rofi -no-config -dump-theme
    </pre> </dd>
</dl> <h2>Description</h2>
<p>The need for a new theme format was motivated by the fact that the way rofi handled widgets has changed. From a very static drawing of lines and text to a nice structured form of packing widgets. This change made it possible to provide a more flexible theme framework. The old theme format and config file are not flexible enough to expose these options in a user-friendly way. Therefore, a new file format has been created, replacing the old one.</p>  <h2>Encoding</h2>
<p>The encoding of the file is UTF-8. Both unix (<b>\n</b>) and windows (<b>\r\n</b>) newlines format are supported. But unix is preferred.</p> <h2>Comments</h2>
<p>C and C++ file comments are supported.</p>
<dl> 
<dt>•</dt> 
<dd>Anything after <b>//</b> and before a newline is considered a comment.</dd> 
<dt>•</dt> 
<dd>Everything between <b>/*</b> and <b>*/</b> is a comment, this comment can span multiple lines.</dd>
</dl>
<p>Comments can be nested and the C comments can be inline.</p>
<p>The following is valid:</p>
<dl> 
 
<dd> <pre>// Magic comment.
property: /* comment */ value;
    </pre> </dd>
</dl>
<p>However, this is not:</p>
<dl> 
 
<dd> <pre>prop/*comment*/erty: value;
    </pre> </dd>
</dl> <h2>White space</h2>
<p>White space and newlines, like comments, are ignored by the parser.</p>
<p>This:</p>
<dl> 
 
<dd> <pre>property: name;
    </pre> </dd>
</dl>
<p>Is identical to:</p>
<dl> 
 
<dd> <pre>     property             :
name
;
    </pre> </dd>
</dl> <h2>File extension</h2>
<p>The preferred file extension for the new theme format is <b>rasi</b>. This is an abbreviation for <b>r</b>ofi <b>a</b>dvanced <b>s</b>tyle <b>i</b>nformation. If a theme file is split over multiple files, include files can have the: <b>rasinc</b> extension.</p> <h2>Basic Structure</h2>
<p>Each element has a section with defined properties. Global properties can be defined in section <b>* { }</b>. Sub-section names begin with an optional hash symbol <b>#</b>.</p>
<p>It is advised to define the <i>global properties section</i> on top of the file to make inheritance of properties clearer.</p>
<dl> 
 
<dd> <pre>/* Global properties section */
* {
    // list of properties
}
/* Element theme section. */
{element path} {
    // list of properties
}
{elements... } {
    // list of properties
}
    </pre> </dd>
</dl>
<p>If there are multiple sections with the same name, they are merged. Duplicate properties are overwritten and the last parsed entry kept.</p> <h2>Global properties section</h2>
<p>A theme can have one or more global properties sections. If there is more than one, they will be merged.</p>
<p>The global properties section denotes the defaults for each element. Each property of this section can be referenced with <b>@{identifier}</b> (See Properties section)</p>
<p>A global properties section is indicated with a <b>*</b> as element path.</p> <h2>Element theme section</h2>
<p>A theme can have multiple element theme sections.</p>
<p>The element path can consist of multiple names separated by whitespace or dots. Each element may contain any number of letters, numbers and <b>-</b>’s. The first element in the element path can optionally start with a <b>#</b> (for historic reasons). Multiple elements can be specified by a <b>,</b>.</p>
<p>This is a valid element name:</p>
<dl> 
 
<dd> <pre>element normal.normal {
    background-color: blue;
}
button {
    background-color: blue;
}
    </pre> </dd>
</dl>
<p>And is identical to:</p>
<dl> 
 
<dd> <pre>element normal normal, button {
    background-color: blue;
}
    </pre> </dd>
</dl>
<p>Each section inherits the global properties. Properties can be explicitly inherited from their parent with the <b>inherit</b> keyword. In the following example:</p>
<dl> 
 
<dd> <pre>window {
 a: 1;
 b: 2;
 children: [ mainbox ];
}
mainbox {
    a: inherit;
    b: 4;
    c: 8;
}
    </pre> </dd>
</dl>
<p>The element <b>mainbox</b> will have the following set of properties (if <b>mainbox</b> is a child of <b>window</b>):</p>
<dl> 
 
<dd> <pre>a: 1;
b: 4;
c: 8;
    </pre> </dd>
</dl>
<p>If multiple sections are defined with the same name, they are merged by the parser. If multiple properties with the same name are defined in one section, the last encountered property is used.</p> <h2>Properties Format</h2>
<p>The properties in a section consist of:</p>
<dl> 
 
<dd> <pre>{identifier}: {value};
    </pre> </dd>
</dl>
<p>Both fields are mandatory for a property.</p>
<p>The <b>identifier</b> names the specified property. Identifiers can consist of any combination of numbers, letters and `-'. It must not contain any whitespace. The structure of the <b>value</b> defines the type of the property. The current parser does not define or enforce a certain type of a particular <b>identifier</b>. When used, values with the wrong type that cannot be converted are ignored.</p>
<p>The current theme format supports different types:</p>
<dl> 
<dt>•</dt> 
<dd>a string</dd> 
<dt>•</dt> 
<dd>an integer number</dd> 
<dt>•</dt> 
<dd>a fractional number</dd> 
<dt>•</dt> 
<dd>a boolean value</dd> 
<dt>•</dt> 
<dd>a color</dd> 
<dt>•</dt> 
<dd>image</dd> 
<dt>•</dt> 
<dd>text style</dd> 
<dt>•</dt> 
<dd>line style</dd> 
<dt>•</dt> 
<dd>a distance</dd> 
<dt>•</dt> 
<dd>a padding</dd> 
<dt>•</dt> 
<dd>a border</dd> 
<dt>•</dt> 
<dd>a position</dd> 
<dt>•</dt> 
<dd>a reference</dd> 
<dt>•</dt> 
<dd>an orientation</dd> 
<dt>•</dt> 
<dd>a cursor</dd> 
<dt>•</dt> 
<dd>a list of keywords</dd> 
<dt>•</dt> 
<dd>an array of values</dd> 
<dt>•</dt> 
<dd>an environment variable</dd> 
<dt>•</dt> 
<dd>Inherit</dd>
</dl>
<p>Some of these types are a combination of other types.</p> <h3>String</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>([&quot;'])[:print:]+\1</b></dd>
</dl>
<p>Strings are always surrounded by double (<b>&quot;</b>) or single (<b>'</b>, apostrophe) quotes. Between the quotes there can be any printable character.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>font: &quot;Awasome 12&quot;;
    </pre> </dd>
</dl>
<p>The string must be valid UTF-8, special characters can be escaped:</p>
<dl> 
 
<dd> <pre>text { content: &quot;Line one\n\tIndented line two 'Quoted text'&quot;; }
text { content: 'Line one\n\tIndented line two &quot;Quoted text&quot;'; }
text { content: &quot;Line one\n\tIndented line two \&quot;Quoted text\&quot;&quot;; }
    </pre> </dd>
</dl>
<p>The following special characters can be escaped: <b>\b</b>, <b>\f</b>, <b>\n</b>, <b>\r</b>, <b>\t</b>, <b>\v</b>, <b>\</b>, <b>&quot;</b> and <b>'</b> (double quotes inside single-quotes or in reverse don’t need escape).</p> <h3>Integer</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>[-+]?[:digit:]+</b></dd>
</dl>
<p>An integer may contain any number.</p>
<p>For examples:</p>
<dl> 
 
<dd> <pre>lines: 12;
    </pre> </dd>
</dl> <h3>Real</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>[-+]?[:digit:]+(\.[:digit:]+)?</b></dd>
</dl>
<p>A real is an integer with an optional fraction.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>real: 3.4;
    </pre> </dd>
</dl>
<p>The following is not valid: <b>.3</b>, <b>3.</b> or scientific notation: <b>3.4e-3</b>.</p> <h3>Boolean</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>(true|false)</b></dd>
</dl>
<p>Boolean value is either <b>true</b> or <b>false</b>. This is case-sensitive.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>dynamic: false;
    </pre> </dd>
</dl> <h3>Image</h3>
<p><b>rofi</b> support a limited set of background-image formats.</p>
<dl> 
<dt>•</dt> 
<dd>Format: url(“path to image”);</dd> 
<dt>•</dt> 
<dd>Format: url(“path to image”, scale); where scale is: none, both, width, height</dd> 
<dt>•</dt> 
<dd>Format: linear-gradient(stop color,stop1, color, stop2 color, ...);</dd> 
<dt>•</dt> 
<dd>Format: linear-gradient(to direction, stop color,stop1, color, stop2 color, ...); where direction is: top,left,right,bottom.</dd> 
<dt>•</dt> 
<dd>Format: linear-gradient(angle, stop color,stop1, color, stop2 color, ...); Angle in deg,rad,grad (as used in color).</dd>
</dl>
<p>Where the <b>path</b> is a string, and <b>stop</b> color is of type color.</p> <h3>Color</h3>
<p><b>rofi</b> supports the color formats as specified in the CSS standard (1,2,3 and some of CSS 4)</p>
<dl> 
<dt>•</dt> 
<dd>Format: <b>#{HEX}{3}</b> (rgb)</dd> 
<dt>•</dt> 
<dd>Format: <b>#{HEX}{4}</b> (rgba)</dd> 
<dt>•</dt> 
<dd>Format: <b>#{HEX}{6}</b> (rrggbb)</dd> 
<dt>•</dt> 
<dd>Format: <b>#{HEX}{8}</b> (rrggbbaa)</dd> 
<dt>•</dt> 
<dd>Format: <b>rgb[a]({INTEGER},{INTEGER},{INTEGER}[, {PERCENTAGE}])</b></dd> 
<dt>•</dt> 
<dd>Format: <b>rgb[a]({INTEGER}%,{INTEGER}%,{INTEGER}%[,</b> <b>{PERCENTAGE}])</b></dd> 
<dt>•</dt> 
<dd>Format: <b>hsl[a]( {ANGLE}, {PERCENTAGE}, {PERCENTAGE} [,</b> <b>{PERCENTAGE}])</b></dd> 
<dt>•</dt> 
<dd>Format: <b>hwb[a]( {ANGLE}, {PERCENTAGE}, {PERCENTAGE} [,</b> <b>{PERCENTAGE}])</b></dd> 
<dt>•</dt> 
<dd>Format: <b>cmyk( {PERCENTAGE}, {PERCENTAGE}, {PERCENTAGE},</b> <b>{PERCENTAGE} [, {PERCENTAGE} ])</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{named-color} [ / {PERCENTAGE} ]</b></dd>
</dl>
<p>The white-space format proposed in CSS4 is also supported.</p>
<p>The different values are:</p>
<dl> 
<dt>•</dt> 
<dd><b>{HEX}</b> is a hexadecimal number (`0-9a-f' case insensitive).</dd> 
<dt>•</dt> 
<dd><b>{INTEGER}</b> value can be between 0 and 255 or 0-100 when representing percentage.</dd> 
<dt>•</dt> 
<dd><b>{ANGLE}</b> is the angle on the color wheel, can be in <b>deg</b>, <b>rad</b>, <b>grad</b> or <b>turn</b>. When no unit is specified, degrees is assumed.</dd> 
<dt>•</dt> 
<dd><b>{PERCENTAGE}</b> can be between 0-1.0, or 0%-100%</dd> 
<dt>•</dt> 
<dd><b>{named-color}</b> is one of the following colors:</dd>
</dl> <p>AliceBlue, AntiqueWhite, Aqua, Aquamarine, Azure, Beige, Bisque, Black, BlanchedAlmond, Blue, BlueViolet, Brown, BurlyWood, CadetBlue, Chartreuse, Chocolate, Coral, CornflowerBlue, Cornsilk, Crimson, Cyan, DarkBlue, DarkCyan, DarkGoldenRod, DarkGray, DarkGrey, DarkGreen, DarkKhaki, DarkMagenta, DarkOliveGreen, DarkOrange, DarkOrchid, DarkRed, DarkSalmon, DarkSeaGreen, DarkSlateBlue, DarkSlateGray, DarkSlateGrey, DarkTurquoise, DarkViolet, DeepPink, DeepSkyBlue, DimGray, DimGrey, DodgerBlue, FireBrick, FloralWhite, ForestGreen, Fuchsia, Gainsboro, GhostWhite, Gold, GoldenRod, Gray, Grey, Green, GreenYellow, HoneyDew, HotPink, IndianRed, Indigo, Ivory, Khaki, Lavender, LavenderBlush, LawnGreen, LemonChiffon, LightBlue, LightCoral, LightCyan, LightGoldenRodYellow, LightGray, LightGrey, LightGreen, LightPink, LightSalmon, LightSeaGreen, LightSkyBlue, LightSlateGray, LightSlateGrey, LightSteelBlue, LightYellow, Lime, LimeGreen, Linen, Magenta, Maroon, MediumAquaMarine, MediumBlue, MediumOrchid, MediumPurple, MediumSeaGreen, MediumSlateBlue, MediumSpringGreen, MediumTurquoise, MediumVioletRed, MidnightBlue, MintCream, MistyRose, Moccasin, NavajoWhite, Navy, OldLace, Olive, OliveDrab, Orange, OrangeRed, Orchid, PaleGoldenRod, PaleGreen, PaleTurquoise, PaleVioletRed, PapayaWhip, PeachPuff, Peru, Pink, Plum, PowderBlue, Purple, RebeccaPurple, Red, RosyBrown, RoyalBlue, SaddleBrown, Salmon, SandyBrown, SeaGreen, SeaShell, Sienna, Silver, SkyBlue, SlateBlue, SlateGray, SlateGrey, Snow, SpringGreen, SteelBlue, Tan, Teal, Thistle, Tomato, Turquoise, Violet, Wheat, White, WhiteSmoke, Yellow, YellowGreen,transparent</p> <p>For example:</p>
<dl> 
 
<dd> <pre>background-color: #FF0000;
border-color: rgba(0,0,1, 0.5);
text-color: SeaGreen;
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>background-color: transparent;
text-color: Black;
    </pre> </dd>
</dl> <h3>Text style</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>(bold|italic|underline|strikethrough|none)</b></dd>
</dl>
<p>Text style indicates how the highlighted text is emphasized. <b>None</b> indicates that no emphasis should be applied.</p>
<dl> 
<dt>•</dt> 
<dd><b>bold</b>: make the text thicker then the surrounding text.</dd> 
<dt>•</dt> 
<dd><b>italic</b>: put the highlighted text in script type (slanted).</dd> 
<dt>•</dt> 
<dd><b>underline</b>: put a line under the text.</dd> 
<dt>•</dt> 
<dd><b>strikethrough</b>: put a line through the text.</dd>
</dl>
<p>The following options are available on pango 1.50.0 and up:</p>
<dl> 
<dt>•</dt> 
<dd><b>uppercase</b>: Uppercase the text.</dd> 
<dt>•</dt> 
<dd><b>lowercase</b>: Lowercase the text.</dd>
</dl>
<p>The following option is disabled as pango crashes on this if there is eel upsizing or wrapping. This will be re-enabled once fixed:</p>
<dl> 
<dt>•</dt> 
<dd><b>capitalize</b>: Capitalize the text.</dd>
</dl> <h3>Line style</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>(dash|solid)</b></dd>
</dl>
<p>Indicates how a line should be drawn. It currently supports:</p>
<dl> 
<dt>•</dt> 
<dd><b>dash</b>: a dashed line, where the gap is the same width as the dash</dd> 
<dt>•</dt> 
<dd><b>solid</b>: a solid line</dd>
</dl> <h3>Distance</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>{Integer}px</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Real}em</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Real}ch</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Real}%</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Real}mm</b></dd>
</dl>
<p>A distance can be specified in 3 different units:</p>
<dl> 
<dt>•</dt> 
<dd><b>px</b>: Screen pixels.</dd> 
<dt>•</dt> 
<dd><b>em</b>: Relative to text height.</dd> 
<dt>•</dt> 
<dd><b>ch</b>: Relative to width of a single number.</dd> 
<dt>•</dt> 
<dd><b>mm</b>: Actual size in millimeters (based on dpi).</dd> 
<dt>•</dt> 
<dd><b>%</b>: Percentage of the <b>monitor</b> size.</dd>
</dl>
<p>Distances used in the horizontal direction use the monitor width. Distances in the vertical direction use the monitor height. For example:</p>
<dl> 
 
<dd> <pre>   padding: 10%;
    </pre> </dd>
</dl>
<p>On a full-HD (1920x1080) monitor, it defines a padding of 192 pixels on the left and right side and 108 pixels on the top and bottom.</p> <h3>Calculating sizes</h3>
<p>Rofi supports some maths in calculating sizes. For this it uses the CSS syntax:</p>
<dl> 
 
<dd> <pre>width: calc( 100% - 37px );
    </pre> </dd> 
 
<dd> <pre>width: calc( 20% min 512 );
    </pre> </dd>
</dl>
<p>It supports the following operations:</p>
<dl> 
<dt>•</dt> 
<dd><b>+</b> : Add</dd> 
<dt>•</dt> 
<dd><b>-</b> : Subtract</dd> 
<dt>•</dt> 
<dd><b>/</b> : Divide</dd> 
<dt>•</dt> 
<dd><b>-</b> : Multiply</dd> 
<dt>•</dt> 
<dd><b>modulo</b> : Modulo</dd> 
<dt>•</dt> 
<dd><b>min</b> : Minimum of lvalue or rvalue;</dd> 
<dt>•</dt> 
<dd><b>max</b> : Maximum of lvalue or rvalue;</dd> 
<dt>•</dt> 
<dd><b>floor</b> : Round down lvalue to the next multiple of rvalue</dd> 
<dt>•</dt> 
<dd><b>ceil</b> : Round up lvalue to the next multiple of rvalue</dd> 
<dt>•</dt> 
<dd><b>round</b> : Round lvalue to the next multiple of rvalue</dd>
</dl>
<p>It uses the C precedence ordering.</p> <h3>Padding</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>{Integer}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance} {Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance} {Distance} {Distance}</b></dd>
</dl>
<p>If no unit is specified, pixels are assumed.</p>
<p>The different number of fields in the formats are parsed like:</p>
<dl> 
<dt>•</dt> 
<dd>1 field: <b>all</b></dd> 
<dt>•</dt> 
<dd>2 fields: <b>top&amp;bottom</b> <b>left&amp;right</b></dd> 
<dt>•</dt> 
<dd>3 fields: <b>top</b>, <b>left&amp;right</b>, <b>bottom</b></dd> 
<dt>•</dt> 
<dd>4 fields: <b>top</b>, <b>right</b>, <b>bottom</b>, <b>left</b></dd>
</dl> <h3>Border</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>{Integer}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance} {Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Distance} {Distance} {Distance}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Line style}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Line style} {Distance} {Line style}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Line style} {Distance} {Line style} {Distance}</b> <b>{Line style}</b></dd> 
<dt>•</dt> 
<dd>Format: <b>{Distance} {Line style} {Distance} {Line style} {Distance}</b> <b>{Line style} {Distance} {Line style}</b></dd>
</dl>
<p>Borders are identical to padding, except that each distance field has a line style property.</p> <p>When no unit is specified, pixels are assumed.</p> <h3>Position</h3>
<p>Indicate a place on the window/monitor.</p>
<dl> 
 
<dd> <pre>┌─────────────┬─────────────┬─────────────┐
│ north west  │    north    │  north east │
├─────────────┼─────────────┼─────────────┤
│   west      │   center    │     east    │
├─────────────┼─────────────┼─────────────┤
│ south west  │    south    │  south east │
└─────────────┴─────────────┴─────────────┘
    </pre> </dd> 
<dt>•</dt> 
<dd>Format: <b>(center|east|north|west|south|north east|north west|south</b> <b>west|south east)</b></dd>
</dl> <h3>Visibility</h3>
<p>It is possible to hide widgets:</p>
<dl> 
 
<dd> <pre>inputbar {
    enabled: false;
}
    </pre> </dd>
</dl> <h3>Reference</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>@{PROPERTY NAME}</b></dd>
</dl>
<p>A reference can point to another reference. Currently, the maximum number of redirects is 20. A property always refers to another property. It cannot be used for a subpart of the property. For example, this is not valid:</p>
<dl> 
 
<dd> <pre>highlight: bold @pink;
    </pre> </dd>
</dl>
<p>But this is:</p>
<dl> 
 
<dd> <pre>* {
    myhigh: bold #FAA;
}
window {
    highlight: @myhigh;
}
    </pre> </dd> 
<dt>•</dt> 
<dd>Format: <b>var(PROPERTY NAME, DEFAULT)</b></dd>
</dl>
<p>A reference can point to another reference. Currently, the maximum number of redirects is 20. A property always refers to another property. It cannot be used for a subpart of the property.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>window {
    width: var( width, 30%);
}
    </pre> </dd>
</dl>
<p>If the property <b>width</b> is set globally (<b>*{}</b>) that value is used, if the property <b>width</b> is not set, the default value is used.</p> <h3>Orientation</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>(horizontal|vertical)</b></dd>
</dl>
<p>Specify the orientation of the widget.</p> <h3>Cursor</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>(default|pointer|text)</b></dd>
</dl>
<p>Specify the type of mouse cursor that is set when the mouse pointer is over the widget.</p> <h3>List of keywords</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>[ keyword, keyword ]</b></dd>
</dl>
<p>A list starts with a `[’ and ends with a ’]'. The entries in the list are comma-separated. The <b>keyword</b> in the list refers to an widget name.</p> <h3>List of values</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>[ value, value, ...</b> <b>]</b></dd>
</dl>
<p>An list starts with a `[’ and ends with a ’]'. The entries in the list are comma-separated.</p> <h3>Environment variable</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>${:alnum:}</b></dd>
</dl>
<p>This will parse the environment variable as the property value. (that then can be any of the above types). The environment variable should be an alphanumeric string without white-space.</p>
<dl> 
 
<dd> <pre>* {
    background-color: ${BG};
}
    </pre> </dd> 
<dt>•</dt> 
<dd>Format: <b>env(ENVIRONMENT, default)</b></dd>
</dl>
<p>This will parse the environment variable as the property value. (that then can be any of the above types). The environment variable should be an alphanumeric string without white-space. If the environment value is not found, the default value is used.</p>
<dl> 
 
<dd> <pre>window {
    width: env(WIDTH, 40%);
}
    </pre> </dd>
</dl>
<p>If environment WIDTH is set, then that value is parsed, otherwise the default value (<b>40%</b>).</p> <h3>Inherit</h3>
<dl> 
<dt>•</dt> 
<dd>Format: <b>inherit</b></dd>
</dl>
<p>Inherits the property from its parent widget.</p>
<dl> 
 
<dd> <pre>mainbox {
    border-color: inherit;
}
    </pre> </dd>
</dl> <h2>Elements paths</h2>
<p>Element paths exists of two parts, the first part refers to the actual widget by name. Some widgets have an extra state.</p>
<p>For example:</p>
<dl> 
 
<dd> <pre>element selected {
}
    </pre> </dd>
</dl>
<p>Here <b>element selected</b> is the name of the widget, <b>selected</b> is the state of the widget.</p>
<p>The difference between dots and spaces is purely cosmetic. These are all the same:</p>
<dl> 
 
<dd> <pre>element .selected {
element.selected {
}
element selected {
}
    </pre> </dd>
</dl> <h3>Supported element paths</h3> <h3>Base widgets</h3>
<p>The default widgets available in <b>rofi</b> and the default hierarchic:</p>
<dl> 
<dt>•</dt> 
<dd><b>window</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>overlay</b>: the overlay widget.</dd> 
<dt>•</dt> 
<dd><b>mainbox</b>: The mainbox box.</dd> 
<dt>•</dt> 
<dd><b>inputbar</b>: The input bar box.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>box</b>: the horizontal @box packing the widgets</dd> 
<dt>•</dt> 
<dd><b>case-indicator</b>: the case/sort indicator @textbox</dd> 
<dt>•</dt> 
<dd><b>prompt</b>: the prompt @textbox</dd> 
<dt>•</dt> 
<dd><b>entry</b>: the main entry @textbox</dd> 
<dt>•</dt> 
<dd><b>num-rows</b>: Shows the total number of rows.</dd> 
<dt>•</dt> 
<dd><b>num-filtered-rows</b>: Shows the total number of rows after filtering.</dd> 
<dt>•</dt> 
<dd><b>textbox-current-entry</b>: Shows the text of the currently selected entry.</dd> 
<dt>•</dt> 
<dd><b>icon-current-entry</b>: Shows the icon of the currently selected entry.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>listview</b>: The listview.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>scrollbar</b>: the listview scrollbar</dd> 
<dt>•</dt> 
<dd><b>element</b>: a box in the listview holding the entries</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>element-icon</b>: the widget in the listview’s entry showing the (optional) icon</dd> 
<dt>•</dt> 
<dd><b>element-index</b>: the widget in the listview’s entry keybindable index (1,2,3..0)</dd> 
<dt>•</dt> 
<dd><b>element-text</b>: the widget in the listview’s entry showing the text.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>mode-switcher</b>: the main horizontal @box packing the buttons.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>button</b>: the buttons @textbox for each mode</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>message</b>: The container holding the textbox.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>textbox</b>: the message textbox</dd>
</dl> <p>Note that these path names match the default theme. Themes that provide a custom layout will have different elements, and structure.</p> <h3>State</h3>
<p>State: State of widget</p>
<p>Optional flag(s) indicating state of the widget, used for theming.</p>
<p>These are appended after the name or class of the widget.</p> <h3>Example</h3>
<dl> 
 
<dd> <pre>button selected.normal { }
element selected.urgent { }
    </pre> </dd>
</dl>
<p>Currently only the entrybox and scrollbar have states:</p> <h3>Entrybox</h3>
<dl> 
 
<dd> <pre>{visible modifier}.{state}
    </pre> </dd>
</dl>
<p>Where <b>visible modifier</b> can be:</p>
<dl> 
<dt>•</dt> 
<dd>normal: no modification</dd> 
<dt>•</dt> 
<dd>selected: the entry is selected/highlighted by user</dd> 
<dt>•</dt> 
<dd>alternate: the entry is at an alternating row (uneven row)</dd>
</dl>
<p>Where <b>state</b> is:</p>
<dl> 
<dt>•</dt> 
<dd>normal: no modification</dd> 
<dt>•</dt> 
<dd>urgent: this entry is marked urgent</dd> 
<dt>•</dt> 
<dd>active: this entry is marked active</dd>
</dl>
<p>These can be mixed.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>nametotextbox selected.active {
    background-color: #003642;
    text-color: #008ed4;
}
    </pre> </dd>
</dl>
<p>Sets all selected textboxes marked active to the given text and background color. Note that a state modifies the original element, it therefore contains all the properties of that element.</p> <h3>Scrollbar</h3>
<p>The scrollbar uses the <b>handle</b> state when drawing the small scrollbar handle. This allows the colors used for drawing the handle to be set independently.</p> <h2>Widget properties</h2>
<p>The following properties are currently supported:</p> <h3>all widgets</h3>
<dl> 
<dt>•</dt> 
<dd><b>enabled</b>: enable/disable rendering of the widget</dd> 
<dt>•</dt> 
<dd><b>padding</b>: padding Padding on the inside of the widget</dd> 
<dt>•</dt> 
<dd><b>margin</b>: padding Margin on the outside of the widget</dd> 
<dt>•</dt> 
<dd><b>border</b>: border Border around the widget (between padding and margin)/</dd> 
<dt>•</dt> 
<dd><b>border-radius</b>: padding Sets a radius on the corners of the borders.</dd> 
<dt>•</dt> 
<dd>border-aa: boolean Disable aliasing on the border line. Disabling fixes some drawing issues because of nvidia broken driver workaround.</dd> 
<dt>•</dt> 
<dd>border-disable-nvidia-workaround: boolean Disable work-around for nvidia driver breaking.</dd> 
<dt>•</dt> 
<dd><b>background-color</b>: color Background color</dd> 
<dt>•</dt> 
<dd><b>background-image</b>: image Background image</dd> 
<dt>•</dt> 
<dd><b>border-color</b>: color Color of the border</dd> 
<dt>•</dt> 
<dd><b>cursor</b>: cursor Type of mouse cursor that is set when the mouse pointer is hovered over the widget.</dd>
</dl> <h3>window</h3>
<dl> 
<dt>•</dt> 
<dd><b>font</b>: string The font used in the window</dd> 
<dt>•</dt> 
<dd><b>transparency</b>: string Indicating if transparency should be used and what type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>real</b> - True transparency. Only works with a compositor.</dd> 
<dt>•</dt> 
<dd><b>background</b> - Take a screenshot of the background image and use that.</dd> 
<dt>•</dt> 
<dd><b>screenshot</b> - Take a screenshot of the screen and use that.</dd> 
<dt>•</dt> 
<dd><b>Path</b> to png file - Use an image.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>location</b>: position The place of the anchor on the monitor</dd> 
<dt>•</dt> 
<dd><b>anchor</b>: anchor The anchor position on the window</dd> 
<dt>•</dt> 
<dd><b>fullscreen</b>: boolean Window is fullscreen.</dd> 
<dt>•</dt> 
<dd><b>width</b>: distance The width of the window</dd> 
<dt>•</dt> 
<dd><b>x-offset</b>: distance</dd> 
<dt>•</dt> 
<dd><b>y-offset</b>: distance The offset of the window to the anchor point, allowing you to push the window left/right/up/down</dd>
</dl> <h3>scrollbar Properties</h3>
<dl> 
<dt>•</dt> 
<dd><b>background-color</b>: color</dd> 
<dt>•</dt> 
<dd><b>handle-width</b>: distance</dd> 
<dt>•</dt> 
<dd><b>handle-color</b>: color</dd> 
<dt>•</dt> 
<dd><b>border-color</b>: color</dd> 
<dt>•</dt> 
<dd><b>handle-rounded-corners</b>: boolean for rounded scrollbar</dd>
</dl> <h3>box</h3>
<dl> 
<dt>•</dt> 
<dd><b>orientation</b>: orientation Set the direction the elements are packed.</dd> 
<dt>•</dt> 
<dd><b>spacing</b>: distance Distance between the packed elements.</dd>
</dl> <h3>textbox</h3>
<dl> 
<dt>•</dt> 
<dd><b>background-color</b>: color</dd> 
<dt>•</dt> 
<dd><b>border-color</b>: the color used for the border around the widget.</dd> 
<dt>•</dt> 
<dd><b>font</b>: the font used by this textbox (string).</dd> 
<dt>•</dt> 
<dd><b>str</b>/<b>content</b>: the string to display by this textbox (string).</dd> 
<dt>•</dt> 
<dd><b>vertical-align</b>: Vertical alignment of the text. A number between 0 (top) and 1 (bottom).</dd> 
<dt>•</dt> 
<dd><b>horizontal-align</b>: Horizontal alignment of the text. A number between 0 (left) and 1 (right).</dd> 
<dt>•</dt> 
<dd><b>text-color</b>: the text color to use.</dd> 
<dt>•</dt> 
<dd><b>text-transform</b>: text style {color} for the whole text.</dd> 
<dt>•</dt> 
<dd><b>highlight</b>: text style {color}. color is optional, multiple highlight styles can be added like: bold underline italic #000000; This option is only available on the <b>element-text</b> widget.</dd> 
<dt>•</dt> 
<dd><b>width</b>: override the desired width for the textbox.</dd> 
<dt>•</dt> 
<dd><b>content</b>: Set the displayed text (String).</dd> 
<dt>•</dt> 
<dd><b>placeholder</b>: Set the displayed text (String) when nothing is entered.</dd> 
<dt>•</dt> 
<dd><b>placeholder-markup</b>: If true, placeholder text supports pango markup for stylizing.</dd> 
<dt>•</dt> 
<dd><b>placeholder-color</b>: Color of the placeholder text.</dd> 
<dt>•</dt> 
<dd><b>blink</b>: Enable/Disable blinking on an input textbox (Boolean).</dd> 
<dt>•</dt> 
<dd><b>markup</b>: Force markup on, beware that only valid pango markup strings are shown.</dd> 
<dt>•</dt> 
<dd><b>tab-stops</b>: array of distances. Set the location of tab stops by their distance from the beginning of the line. Each distance should be greater than the previous one. The text appears to the right of the tab stop position (other alignments are not supported yet).</dd> 
<dt>•</dt> 
<dd><b>cursor-width</b>: The width of the cursor.</dd> 
<dt>•</dt> 
<dd><b>cursor-color</b>: The color used to draw the cursor.</dd> 
<dt>•</dt> 
<dd><b>hide-cursor-on-empty</b>: Hides the cursor when the search field is empty. (Boolean)</dd> 
<dt>•</dt> 
<dd><b>cursor-outline</b>: Enable a border (outline) around the cursor. (Boolean)</dd> 
<dt>•</dt> 
<dd><b>cursor-outline-width</b>: The width of the border around the cursor. (Double)</dd> 
<dt>•</dt> 
<dd><b>cursor-outline-color</b>: The color to use for the cursor outline. (Color)</dd> 
<dt>•</dt> 
<dd><b>text-outline</b>: Enable a border (outline) around the text. (Boolean)</dd> 
<dt>•</dt> 
<dd><b>text-outline-width</b>: The width of the border around the text. (Double)</dd> 
<dt>•</dt> 
<dd><b>text-outline-color</b>: The color to use for the text outline. (Color)</dd>
</dl> <h3>listview</h3>
<dl> 
<dt>•</dt> 
<dd><b>columns</b>: integer Number of columns to show (at least 1)</dd> 
<dt>•</dt> 
<dd><b>fixed-height</b>: boolean Always show <b>lines</b> rows, even if fewer elements are available.</dd> 
<dt>•</dt> 
<dd><b>dynamic</b>: boolean <b>True</b> if the size should change when filtering the list, <b>False</b> if it should keep the original height.</dd> 
<dt>•</dt> 
<dd><b>scrollbar</b>: boolean If the scrollbar should be enabled/disabled.</dd> 
<dt>•</dt> 
<dd><b>scrollbar-width</b>: distance Width of the scrollbar</dd> 
<dt>•</dt> 
<dd><b>cycle</b>: boolean When navigating, it should wrap around</dd> 
<dt>•</dt> 
<dd><b>spacing</b>: distance Spacing between the elements (both vertical and horizontal)</dd> 
<dt>•</dt> 
<dd><b>lines</b>: integer Number of rows to show in the list view.</dd> 
<dt>•</dt> 
<dd><b>layout</b>: orientation Indicate how elements are stacked. Horizontal implements the dmenu style.</dd> 
<dt>•</dt> 
<dd><b>reverse</b>: boolean Reverse the ordering (top down to bottom up).</dd> 
<dt>•</dt> 
<dd><b>flow</b>: orientation The order the elements are layed out. Vertical is the original `column' view.</dd> 
<dt>•</dt> 
<dd><b>fixed-columns</b>: boolean Do not reduce the number of columns shown when number of visible elements is not enough to fill them all.</dd> 
<dt>•</dt> 
<dd><b>require-input</b>: boolean Listview requires user input to be unhidden. The list is still present and hitting accept will activate the first entry.</dd>
</dl> <h3>Overlay widget</h3>
<dl> 
<dt>•</dt> 
<dd><b>timeout</b>: The time the widget is visible when showing a temporary message.</dd>
</dl> <h2>Listview widget</h2>
<p>The listview widget is special container widget. It has the following fixed children widgets:</p>
<dl> 
<dt>•</dt> 
<dd>0 or more <b>element</b> widgets of the type box.</dd> 
<dt>•</dt> 
<dd>An optional <b>scrollbar</b> widget. This can be enabled using the scrollbar property.</dd>
</dl>
<p>These cannot be changed using the <b>children</b> property.</p>
<p>Each Entry displayed by listview is captured by a <b>box</b> called <b>element</b>. An <b>element</b> widget can contain the following special child widgets:</p>
<dl> 
<dt>•</dt> 
<dd><b>element-icon</b>: An icon widget showing the icon associated to the entry.</dd> 
<dt>•</dt> 
<dd><b>element-text</b>: A textbox widget showing the text associated to the entry.</dd> 
<dt>•</dt> 
<dd><b>element-index</b>: A textbox widget that shows the shortcut keybinding number.</dd>
</dl>
<p>By default the <b>element-icon</b> and <b>element-text</b> child widgets are added to the <b>element</b>. This can be modified using the <b>children</b> property or the <b>[no]-show-icons</b> option.</p>
<p>A child added with another name is treated the same as the special widget described in the advanced layout section.</p> <h3>listview text highlight</h3>
<p>The <b>element-text</b> widget in the <b>listview</b> is the one used to show the text. On this widget set the <b>highlight</b> property (only place this property is used) to change the style of highlighting. The <b>highlight</b> property consist of the <b>text-style</b> property and a color.</p>
<p>To disable highlighting:</p>
<dl> 
 
<dd> <pre>  element-text {
    highlight: None;
  }
    </pre> </dd>
</dl>
<p>To set to red underlined:</p>
<dl> 
 
<dd> <pre>  element-text {
    highlight: underline red;
  }
    </pre> </dd>
</dl> <h2>Layout</h2>
<p>The new format allows the layout of the <b>rofi</b> window to be tweaked extensively. For each widget, the themer can specify padding, margin, border, font, and more. It even allows, as an advanced feature, to pack widgets in a custom structure.</p> <h3>Basic layout structure</h3>
<p>The whole view is made out of boxes that pack other boxes or widgets. The box can be vertical or horizontal. This is loosely inspired by GTK (http://gtk.org/).</p>
<p>The current layout of <b>rofi</b> is structured as follows:</p>
<dl> 
 
<dd> <pre>┌────────────────────────────────────────────────────────────────────────────────────┐
│ window {BOX:vertical}                                                              │
│ ┌───────────────────────────────────────────────────────────────────────────────┐  │
│ │ mainbox  {BOX:vertical}                                                       │  │
│ │ ┌───────────────────────────────────────────────────────────────────────────┐ │  │
│ │ │ inputbar {BOX:horizontal}                                                 │ │  │
│ │ │ ┌─────────┐ ┌─┐ ┌───────────────────────────────┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐ │ │  │
│ │ │ │ prompt  │ │:│ │ entry                         │ │#fr│ │ / │ │#ns│ │ci │ │ │  │
│ │ │ └─────────┘ └─┘ └───────────────────────────────┘ └───┘ └───┘ └───┘ └───┘ │ │  │
│ │ └───────────────────────────────────────────────────────────────────────────┘ │  │
│ │                                                                               │  │
│ │ ┌───────────────────────────────────────────────────────────────────────────┐ │  │
│ │ │ message                                                                   │ │  │
│ │ │ ┌───────────────────────────────────────────────────────────────────────┐ │ │  │
│ │ │ │ textbox                                                               │ │ │  │
│ │ │ └───────────────────────────────────────────────────────────────────────┘ │ │  │
│ │ └───────────────────────────────────────────────────────────────────────────┘ │  │
│ │                                                                               │  │
│ │ ┌───────────────────────────────────────────────────────────────────────────┐ │  │
│ │ │ listview                                                                  │ │  │
│ │ │ ┌─────────────────────────────────────────────────────────────────────┐   │ │  │
│ │ │ │ element                                                             │   │ │  │
│ │ │ │ ┌─────────────────┐ ┌─────────────────────────────────────────────┐ │   │ │  │
│ │ │ │ │element─icon     │ │element─text                                 │ │   │ │  │
│ │ │ │ └─────────────────┘ └─────────────────────────────────────────────┘ │   │ │  │
│ │ │ └─────────────────────────────────────────────────────────────────────┘   │ │  │
│ │ └───────────────────────────────────────────────────────────────────────────┘ │  │
│ │                                                                               │  │
│ │ ┌───────────────────────────────────────────────────────────────────────────┐ │  │
│ │ │  mode─switcher {BOX:horizontal}                                           │ │  │
│ │ │ ┌───────────────┐   ┌───────────────┐  ┌──────────────┐ ┌───────────────┐ │ │  │
│ │ │ │ Button        │   │ Button        │  │ Button       │ │ Button        │ │ │  │
│ │ │ └───────────────┘   └───────────────┘  └──────────────┘ └───────────────┘ │ │  │
│ │ └───────────────────────────────────────────────────────────────────────────┘ │  │
│ └───────────────────────────────────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────────────────────────────────┘
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>ci is the case-indicator</dd> 
<dt>•</dt> 
<dd>fr is the num-filtered-rows</dd> 
<dt>•</dt> 
<dd>ns is the num-rows</dd>
</dl> <h3>Error message structure</h3>
<dl> 
 
<dd> <pre>┌──────────────────────────────────────────────────────────────────────────────────┐
│ window {BOX:vertical}                                                            │
│ ┌─────────────────────────────────────────────────────────────────────────────┐  │
│ │ error─message {BOX:vertical}                                                │  │
│ │ ┌────────────────────────────────────────────────────────────────────────┐  │  │
│ │ │ textbox                                                                │  │  │
│ │ └────────────────────────────────────────────────────────────────────────┘  │  │
│ └─────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────────────────────┘
    </pre> </dd>
</dl> <h3>Advanced layout</h3>
<p>The layout of <b>rofi</b> can be tweaked by packing the `fixed' widgets in a custom structure.</p>
<p>The following widgets are fixed, as they provide core <b>rofi</b> functionality:</p>
<dl> 
<dt>•</dt> 
<dd>prompt</dd> 
<dt>•</dt> 
<dd>entry</dd> 
<dt>•</dt> 
<dd>overlay</dd> 
<dt>•</dt> 
<dd>case-indicator</dd> 
<dt>•</dt> 
<dd>message</dd> 
<dt>•</dt> 
<dd>listview</dd> 
<dt>•</dt> 
<dd>mode-switcher</dd> 
<dt>•</dt> 
<dd>num-rows</dd> 
<dt>•</dt> 
<dd>num-filtered-rows</dd>
</dl>
<p>The following keywords are defined and can be used to automatically pack a subset of the widgets. These are used in the default theme as depicted in the figure above.</p>
<dl> 
<dt>•</dt> 
<dd>mainbox Packs: <b>inputbar, message, listview, mode-switcher</b></dd> 
<dt>•</dt> 
<dd>inputbar Packs: <b>prompt,entry,case-indicator</b></dd>
</dl>
<p>Any widget name starting with <b>textbox</b> is a textbox widget, others are box widgets and can pack other widgets.</p>
<p>There are several special widgets that can be used by prefixing the name of the widget:</p> <h3>Textbox widget</h3>
<p>This is a read-only textbox widget. The displayed string can be set with <b>content</b>.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>textbox-custom {
  expand: false;
  content: &quot;My Message&quot;;
}
    </pre> </dd>
</dl> <h3>Icon</h3>
<p>This is an icon widget. The displayed icon can be set with <b>filename</b> and size with <b>size</b>. If the property <b>action</b> is set, it acts as a button. <b>action</b> can be set to a keybinding name and completes that action. (see rofi -show keys for a list).</p>
<p>If the <b>squared</b> property is set to <b>false</b> the widget height and width are not forced to be equal.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>icon-paste {
    expand: false;
    filename: &quot;gtk-paste&quot;;
    size: 24;
    vertical-align: 0.5;
    action: &quot;kb-primary-paste&quot;;
}
    </pre> </dd>
</dl> <h3>button</h3>
<p>This is a textbox widget that can have a `clickable' action. The <b>action</b> can be set to: <b>keybinding</b>: accepts a keybinding name and completes that action. (see rofi -show keys for a list).</p>
<dl> 
 
<dd> <pre>button-paste {
    expand: false;
    content: &quot;My Clickable Message&quot;;
    vertical-align: 0.5;
    action: &quot;kb-primary-paste&quot;;
}
    </pre> </dd>
</dl> <h3>Children</h3>
<p>To specify children, set the <b>children</b> property (this always happens on the <b>box</b> child, see example below):</p>
<dl> 
 
<dd> <pre>inputbar {
  children: [prompt,entry,overlay,case-indicator];
}
    </pre> </dd>
</dl>
<p>The theme needs to be updated to match the hierarchy specified.</p>
<p>Below is an example of a theme emulating dmenu:</p>
<dl> 
 
<dd> <pre>* {
    background-color:      Black;
    text-color:            White;
    border-color:          White;
    font:            &quot;Times New Roman 12&quot;;
}
window {
    anchor:     north;
    location:   north;
    width:      100%;
    padding:    4px;
    children:   [ horibox ];
}
horibox {
    orientation: horizontal;
    children:   [ prompt, entry, listview ];
}
listview {
    layout:     horizontal;
    spacing:    5px;
    lines:      10;
}
entry {
    expand:     false;
    width:      10em;
}
element {
    padding: 0px 2px;
}
element selected {
    background-color: SteelBlue;
}
    </pre> </dd>
</dl> <h3>Padding and margin</h3>
<p>Just like CSS, <b>rofi</b> uses the box model for each widget.</p>
<dl> 
 
<dd> <pre>┌──────────────────────────────────────────────────────────────────┐
│ margin                                                           │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ border                                                     │  │
│  │ ┌────────────────────────────────────────────────────────┐ │  │
│  │ │ padding                                                │ │  │
│  │ │ ┌────────────────────────────────────────────────────┐ │ │  │
│  │ │ │ content                                            │ │ │  │
│  │ │ └────────────────────────────────────────────────────┘ │ │  │
│  │ └────────────────────────────────────────────────────────┘ │  │
│  └────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────┘
    </pre> </dd>
</dl>
<p>Explanation of the different parts:</p>
<dl> 
<dt>•</dt> 
<dd>Content - The content of the widget.</dd> 
<dt>•</dt> 
<dd>Padding - Clears an area around the widget. The padding shows the background color of the widget.</dd> 
<dt>•</dt> 
<dd>Border - A border that goes around the padding and content. The border use the border-color of the widget.</dd> 
<dt>•</dt> 
<dd>Margin - Clears an area outside the border. The margin is transparent.</dd>
</dl>
<p>The box model allows us to add a border around elements, and to define space between elements.</p>
<p>The size of each margin, border, and padding can be set. For the border, a linestyle and radius can be set.</p> <h3>Spacing</h3>
<p>Widgets that can pack more then one child widget (currently box and listview) have the <b>spacing</b> property. This property sets the distance between the packed widgets (both horizontally and vertically).</p>
<dl> 
 
<dd> <pre>┌───────────────────────────────────────┐
│ ┌────────┐ s ┌────────┐ s ┌────────┐  │
│ │ child  │ p │ child  │ p │ child  │  │
│ │        │ a │        │ a │        │  │
│ │        │ c │        │ c │        │  │
│ │        │ i │        │ i │        │  │
│ │        │ n │        │ n │        │  │
│ └────────┘ g └────────┘ g └────────┘  │
└───────────────────────────────────────┘
    </pre> </dd>
</dl> <h3>Advanced box packing</h3>
<p>More dynamic spacing can be achieved by adding dummy widgets, for example to make one widget centered:</p>
<dl> 
 
<dd> <pre>┌────────────────────────────────────────────────────┐
│  ┌───────────────┐  ┌────────┐  ┌───────────────┐  │
│  │ dummy         │  │ child  │  │ dummy         │  │
│  │ expand: true; │  │        │  │ expand: true; │  │
│  │               │  │        │  │               │  │
│  │               │  │        │  │               │  │
│  │               │  │        │  │               │  │
│  └───────────────┘  └────────┘  └───────────────┘  │
└────────────────────────────────────────────────────┘
    </pre> </dd>
</dl>
<p>If both dummy widgets are set to expand, <b>child</b> will be centered. Depending on the <b>expand</b> flag of child the remaining space will be equally divided between both dummy and child widget (expand enabled), or both dummy widgets (expand disabled).</p> <h2>Debugging</h2>
<p>To get debug information from the parser, run rofi like:</p>
<dl> 
 
<dd> <pre>G_MESSAGES_DEBUG=Parser rofi -show run
    </pre> </dd>
</dl>
<p>Syntax errors are shown in a popup and printed out to command line with the above command.</p>
<p>To see the elements queried during running, run:</p>
<dl> 
 
<dd> <pre>G_MESSAGES_DEBUG=Theme rofi -show run
    </pre> </dd>
</dl>
<p>To test minor changes, part of the theme can be passed on the command line, for example to set it to full-screen:</p>
<dl> 
 
<dd> <pre>rofi -theme-str 'window { fullscreen:true;}' -show run
    </pre> </dd>
</dl>
<p>Another syntax to modify theme properties is:</p>
<dl> 
 
<dd> <pre>rofi -theme+window+fullscreen true -show run
    </pre> </dd>
</dl>
<p>To print the current theme, run:</p>
<dl> 
 
<dd> <pre>rofi -dump-theme
    </pre> </dd>
</dl> <h2>Media support</h2>
<p>Parts of the theme can be conditionally loaded, like the CSS <b>@media</b> option.</p>
<dl> 
 
<dd> <pre>@media ( min-width: 120 ) {
}
    </pre> </dd>
</dl>
<p>It supports the following keys as constraint:</p>
<dl> 
<dt>•</dt> 
<dd><b>min-width</b>: load when width is bigger or equal then value.</dd> 
<dt>•</dt> 
<dd><b>max-width</b>: load when width is smaller then value.</dd> 
<dt>•</dt> 
<dd><b>min-height</b>: load when height is bigger or equal then value.</dd> 
<dt>•</dt> 
<dd><b>max-height</b>: load when height is smaller then value.</dd> 
<dt>•</dt> 
<dd><b>min-aspect-ratio</b> load when aspect ratio is over value.</dd> 
<dt>•</dt> 
<dd><b>max-aspect-ratio</b>: load when aspect ratio is under value.</dd> 
<dt>•</dt> 
<dd><b>monitor-id</b>: The monitor id, see rofi -help for id’s.</dd> 
<dt>•</dt> 
<dd><b>enabled</b>: Boolean option to enable. Supports environment variable or DMENU to detect if in dmenu mode.</dd>
</dl>
<p>@media takes an integer number or a fraction, for integer number <b>px</b> can be added.</p>
<dl> 
 
<dd> <pre>@media ( min-width: 120 px ) {
}
    </pre> </dd> 
 
<dd> <pre>@media ( enabled: env(DO_LIGHT, false )) {
}
    </pre> </dd> 
 
<dd> <pre>@media ( enabled: DMENU) {
}
    </pre> </dd>
</dl> <h2>Conflicting constraints</h2>
<p>It is possible to define conflicting constraints in the theme. These conflicts are not explicitly reported. The most common example is forcing a specific window size, for example by enabling full-screen mode, having number of lines set in the listview and having the listview expand to available space. There is clearly a conflict in these 3 constraints. In this case, listview will not limit to the number of lines, but tries to fill the available space. It is up to the theme designer to make sure the theme handles this correctly.</p> <h2>Font Parsing</h2>
<p>Rofi uses pango (https://pango.gnome.org/) for font rendering. The font should be specified in a format that pango understands. This normally is the font name followed by the font size. For example:</p>
<dl> 
 
<dd> <pre>mono 18
    </pre> </dd>
</dl>
<p>Or</p>
<dl> 
 
<dd> <pre>FontAwesome 22
    </pre> </dd>
</dl>
<p>From the pango manpage:</p>
<p>The string must have the form</p>
<dl> 
 
<dd> <pre>\[FAMILY-LIST] \[STYLE-OPTIONS] \[SIZE] \[VARIATIONS]
    </pre> </dd>
</dl>
<p>where FAMILY-LIST is a comma-separated list of families optionally terminated by a comma, STYLE_OPTIONS is a whitespace-separated list of words where each word describes one of style, variant, weight, stretch, or gravity, and SIZE is a decimal number (size in points) or optionally followed by the unit modifier “px” for absolute size. VARIATIONS is a comma-separated list of font variation specifications of the form “<b>axis</b>=value” (the = sign is optional).</p>
<p>The following words are understood as styles: “Normal”, “Roman”, “Oblique”, “Italic”.</p>
<p>The following words are understood as variants: “Small-Caps”, “All-Small-Caps”, “Petite-Caps”, “All-Petite-Caps”, “Unicase”, “Title-Caps”.</p>
<p>The following words are understood as weights: “Thin”, “Ultra-Light”, “Extra-Light”, “Light”, “Semi-Light”, “Demi-Light”, “Book”, “Regular”, “Medium”, “Semi-Bold”, “Demi-Bold”, “Bold”, “Ultra-Bold”, “Extra-Bold”, “Heavy”, “Black”, “Ultra-Black”, “Extra-Black”.</p>
<p>The following words are understood as stretch values: “Ultra-Condensed”, “Extra-Condensed”, “Condensed”, “Semi-Condensed”, “Semi-Expanded”, “Expanded”, “Extra-Expanded”, “Ultra-Expanded”.</p>
<p>The following words are understood as gravity values: “Not-Rotated”, “South”, “Upside-Down”, “North”, “Rotated-Left”, “East”, “Rotated-Right”, “West”.</p>
<p>Any one of the options may be absent. If FAMILY-LIST is absent, then the family_name field of the resulting font description will be initialized to NULL. If STYLE-OPTIONS is missing, then all style options will be set to the default values. If SIZE is missing, the size in the resulting font description will be set to 0.</p>
<p>A typical example:</p>
<p>“Cantarell Italic Light 15 `wght`=200”</p> <h2>Icon Handling</h2>
<p>Rofi supports 3 ways of specifying an icon:</p>
<dl> 
<dt>•</dt> 
<dd>Filename</dd> 
<dt>•</dt> 
<dd>icon-name, this is looked up via the icon-theme.</dd> 
<dt>•</dt> 
<dd>Markup String. It renders a string as an icon.</dd>
</dl>
<p>For the first two options, GdkPixbuf is used to open and render the icons. This in general gives support for most required image formats. For the string option it uses Pango to render the string. The string needs to start with a <b>&lt;span</b> tag, that allows you to set color and font.</p>
<p>Markup string:</p>
<dl> 
 
<dd> <pre>echo -en &quot;testing\0icon\x1f&lt;span color='red'&gt;⏻&lt;/span&gt;&quot; | ./rofi -dmenu
    </pre> </dd>
</dl>
<p>Getting supported icon formats:</p>
<dl> 
 
<dd> <pre>G_MESSAGES_DEBUG=Helpers.IconFetcher rofi
    </pre> </dd>
</dl>
<p>This uses the debug framework and prints out a list of supported image file extensions.</p> <h2>Multiple file handling</h2>
<p>The rasi file format offers two methods of including other files. This can be used to modify existing themes, or have multiple variations on a theme.</p>
<dl> 
<dt>•</dt> 
<dd>import: Import and parse a second file.</dd> 
<dt>•</dt> 
<dd>theme: Discard theme, and load file as a fresh theme.</dd>
</dl>
<p>Syntax:</p>
<dl> 
 
<dd> <pre>@import &quot;myfile&quot;
@theme &quot;mytheme&quot;
    </pre> </dd>
</dl>
<p>The commandline option <b>-theme</b> is handled similarly to <b>@theme</b>.</p>
<p>The specified file can either by <i>name</i>, <i>filename</i>,<i>full path</i>.</p>
<p>If a filename is provided, it will try to resolve it in the following order:</p>
<dl> 
<dt>•</dt> 
<dd>If path is absolute and file exists, it will open the file. This includes expansion of `~' or `~user'</dd> 
<dt>•</dt> 
<dd>On an <b>@import</b> or <b>@theme</b> it looks in the directory of the file that tried to include it.</dd> 
<dt>•</dt> 
<dd><b>${XDG_CONFIG_HOME}/rofi/themes/</b></dd> 
<dt>•</dt> 
<dd><b>${XDG_CONFIG_HOME}/rofi/</b></dd> 
<dt>•</dt> 
<dd><b>${XDG_DATA_HOME}/rofi/themes/</b></dd> 
<dt>•</dt> 
<dd><b>${INSTALL PREFIX}/share/rofi/themes/</b></dd>
</dl>
<p>A name is resolved (if it has no valid extension) as a filename by appending the <b>.rasi</b> and the <b>.rasinc</b> extension. It will first look for files with <b>.rasi</b>, then for files with <b>.rasinc</b>.</p>
<p>If you want to do an optional import, e.g. no error when the file does not exists, you can do:</p>
<dl> 
 
<dd> <pre>?import &quot;myfile&quot;
    </pre> </dd>
</dl>
<p>This still throws an error on syntax error, but won’t abort parsing if file does not exists.</p> <h2>Examples</h2>
<p>Several examples are installed together with <b>rofi</b>. These can be found in <b>{datadir}/rofi/themes/</b>, where <b>{datadir}</b> is the install path of <b>rofi</b> data. When installed using a package manager, this is usually: <b>/usr/share/</b>.</p> <h2>SEE ALSO</h2>
<p>rofi(1), rofi-script(5), rofi-theme-selector(1)</p>

---

title: "ffmpeg-utils(1)"
name: "ffmpeg-utils"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpeg-utils/"
description: "ffmpeg-utils – FFmpeg utilities"
---

<p>ffmpeg-utils – FFmpeg utilities</p> <h2>DESCRIPTION</h2>
<p>This document describes some generic features and utilities provided by the libavutil library.</p> <h2>SYNTAX</h2>
<p>This section documents the syntax and formats employed by the FFmpeg libraries and tools.</p> <h3>Quoting and escaping</h3>
<p>FFmpeg adopts the following quoting and escaping mechanism, unless explicitly specified. The following rules are applied:</p>
<ul> <li><b>'</b> and <b>\</b> are special characters (respectively used for quoting and escaping). In addition to them, there might be other special characters depending on the specific syntax where the escaping and quoting are employed.</li> <li>A special character is escaped by prefixing it with a <b>\</b>.</li> <li>All characters enclosed between <b>''</b> are included literally in the parsed string. The quote character <b>'</b> itself cannot be quoted, so you may need to close the quote and escape it.</li> <li>Leading and trailing whitespaces, unless escaped or quoted, are removed from the parsed string.</li>
</ul>
<p>Note that you may need to add a second level of escaping when using the command line or a script, which depends on the syntax of the adopted shell language.</p>
<p>The function &quot;av_get_token&quot; defined in <i>libavutil/avstring.h</i> can be used to parse a token quoted or escaped according to the rules defined above.</p>
<p>The tool <i>tools/ffescape</i> in the FFmpeg source tree can be used to automatically quote or escape a string in a script.</p>
<p><i>Examples</i></p>
<ul> <li>Escape the string &quot;Crime d'Amour&quot; containing the &quot;'&quot; special character:  <pre>        Crime d\'Amour
    </pre> </li> <li>The string above contains a quote, so the &quot;'&quot; needs to be escaped when quoting it:  <pre>        'Crime d'\''Amour'
    </pre> </li> <li>Include leading or trailing whitespaces using quoting:  <pre>        '  this string starts and ends with whitespaces  '
    </pre> </li> <li>Escaping and quoting can be mixed together:  <pre>        ' The string '\'string\'' is a string '
    </pre> </li> <li>To include a literal <b>\</b> you can use either escaping or quoting:  <pre>        'c:\foo' can be written as c:\\foo
    </pre> </li>
</ul> <h3>Date</h3>
<p>The accepted syntax is:</p>

<pre>        [(YYYY-MM-DD|YYYYMMDD)[T|t| ]]((HH:MM:SS[.m...]]])|(HHMMSS[.m...]]]))[Z]
        now
</pre>
<p>If the value is &quot;now&quot; it takes the current time.</p>
<p>Time is local time unless Z is appended, in which case it is interpreted as UTC. If the year-month-day part is not specified it takes the current year-month-day.</p> <h3>Time duration</h3>
<p>There are two accepted syntaxes for expressing time duration.</p>

<pre>        [-][&lt;HH&gt;:]&lt;MM&gt;:&lt;SS&gt;[.&lt;m&gt;...]
</pre>
<p><i>HH</i> expresses the number of hours, <i>MM</i> the number of minutes for a maximum of 2 digits, and <i>SS</i> the number of seconds for a maximum of 2 digits. The <i>m</i> at the end expresses decimal value for <i>SS</i>.</p>
<p><i>or</i></p>

<pre>        [-]&lt;S&gt;+[.&lt;m&gt;...][s|ms|us]
</pre>
<p><i>S</i> expresses the number of seconds, with the optional decimal part <i>m</i>. The optional literal suffixes <b>s</b>, <b>ms</b> or <b>us</b> indicate to interpret the value as seconds, milliseconds or microseconds, respectively.</p>
<p>In both expressions, the optional <b>-</b> indicates negative duration.</p>
<p><i>Examples</i></p>
<p>The following examples are all valid time duration:</p>
<dl> 
<dt><b>55</b></dt> 
<dd>55 seconds</dd> 
<dt><b>0.2</b></dt> 
<dd>0.2 seconds</dd> 
<dt><b>200ms</b></dt> 
<dd>200 milliseconds, that's 0.2s</dd> 
<dt><b>200000us</b></dt> 
<dd>200000 microseconds, that's 0.2s</dd> 
<dt><b>12:03:45</b></dt> 
<dd>12 hours, 03 minutes and 45 seconds</dd> 
<dt><b>23.189</b></dt> 
<dd>23.189 seconds</dd>
</dl> <h3>Video size</h3>
<p>Specify the size of the sourced video, it may be a string of the form <i>width</i>x<i>height</i>, or the name of a size abbreviation.</p>
<p>The following abbreviations are recognized:</p>
<dl> 
<dt><b>ntsc</b></dt> 
<dd>720x480</dd> 
<dt><b>pal</b></dt> 
<dd>720x576</dd> 
<dt><b>qntsc</b></dt> 
<dd>352x240</dd> 
<dt><b>qpal</b></dt> 
<dd>352x288</dd> 
<dt><b>sntsc</b></dt> 
<dd>640x480</dd> 
<dt><b>spal</b></dt> 
<dd>768x576</dd> 
<dt><b>film</b></dt> 
<dd>352x240</dd> 
<dt><b>ntsc-film</b></dt> 
<dd>352x240</dd> 
<dt><b>sqcif</b></dt> 
<dd>128x96</dd> 
<dt><b>qcif</b></dt> 
<dd>176x144</dd> 
<dt><b>cif</b></dt> 
<dd>352x288</dd> 
<dt><b>4cif</b></dt> 
<dd>704x576</dd> 
<dt><b>16cif</b></dt> 
<dd>1408x1152</dd> 
<dt><b>qqvga</b></dt> 
<dd>160x120</dd> 
<dt><b>qvga</b></dt> 
<dd>320x240</dd> 
<dt><b>vga</b></dt> 
<dd>640x480</dd> 
<dt><b>svga</b></dt> 
<dd>800x600</dd> 
<dt><b>xga</b></dt> 
<dd>1024x768</dd> 
<dt><b>uxga</b></dt> 
<dd>1600x1200</dd> 
<dt><b>qxga</b></dt> 
<dd>2048x1536</dd> 
<dt><b>sxga</b></dt> 
<dd>1280x1024</dd> 
<dt><b>qsxga</b></dt> 
<dd>2560x2048</dd> 
<dt><b>hsxga</b></dt> 
<dd>5120x4096</dd> 
<dt><b>wvga</b></dt> 
<dd>852x480</dd> 
<dt><b>wxga</b></dt> 
<dd>1366x768</dd> 
<dt><b>wsxga</b></dt> 
<dd>1600x1024</dd> 
<dt><b>wuxga</b></dt> 
<dd>1920x1200</dd> 
<dt><b>woxga</b></dt> 
<dd>2560x1600</dd> 
<dt><b>wqsxga</b></dt> 
<dd>3200x2048</dd> 
<dt><b>wquxga</b></dt> 
<dd>3840x2400</dd> 
<dt><b>whsxga</b></dt> 
<dd>6400x4096</dd> 
<dt><b>whuxga</b></dt> 
<dd>7680x4800</dd> 
<dt><b>cga</b></dt> 
<dd>320x200</dd> 
<dt><b>ega</b></dt> 
<dd>640x350</dd> 
<dt><b>hd480</b></dt> 
<dd>852x480</dd> 
<dt><b>hd720</b></dt> 
<dd>1280x720</dd> 
<dt><b>hd1080</b></dt> 
<dd>1920x1080</dd> 
<dt><b>2k</b></dt> 
<dd>2048x1080</dd> 
<dt><b>2kflat</b></dt> 
<dd>1998x1080</dd> 
<dt><b>2kscope</b></dt> 
<dd>2048x858</dd> 
<dt><b>4k</b></dt> 
<dd>4096x2160</dd> 
<dt><b>4kflat</b></dt> 
<dd>3996x2160</dd> 
<dt><b>4kscope</b></dt> 
<dd>4096x1716</dd> 
<dt><b>nhd</b></dt> 
<dd>640x360</dd> 
<dt><b>hqvga</b></dt> 
<dd>240x160</dd> 
<dt><b>wqvga</b></dt> 
<dd>400x240</dd> 
<dt><b>fwqvga</b></dt> 
<dd>432x240</dd> 
<dt><b>hvga</b></dt> 
<dd>480x320</dd> 
<dt><b>qhd</b></dt> 
<dd>960x540</dd> 
<dt><b>2kdci</b></dt> 
<dd>2048x1080</dd> 
<dt><b>4kdci</b></dt> 
<dd>4096x2160</dd> 
<dt><b>uhd2160</b></dt> 
<dd>3840x2160</dd> 
<dt><b>uhd4320</b></dt> 
<dd>7680x4320</dd>
</dl> <h3>Video rate</h3>
<p>Specify the frame rate of a video, expressed as the number of frames generated per second. It has to be a string in the format <i>frame_rate_num</i>/<i>frame_rate_den</i>, an integer number, a float number or a valid video frame rate abbreviation.</p>
<p>The following abbreviations are recognized:</p>
<dl> 
<dt><b>ntsc</b></dt> 
<dd>30000/1001</dd> 
<dt><b>pal</b></dt> 
<dd>25/1</dd> 
<dt><b>qntsc</b></dt> 
<dd>30000/1001</dd> 
<dt><b>qpal</b></dt> 
<dd>25/1</dd> 
<dt><b>sntsc</b></dt> 
<dd>30000/1001</dd> 
<dt><b>spal</b></dt> 
<dd>25/1</dd> 
<dt><b>film</b></dt> 
<dd>24/1</dd> 
<dt><b>ntsc-film</b></dt> 
<dd>24000/1001</dd>
</dl> <h3>Ratio</h3>
<p>A ratio can be expressed as an expression, or in the form <i>numerator</i>:<i>denominator</i>.</p>
<p>Note that a ratio with infinite (1/0) or negative value is considered valid, so you should check on the returned value if you want to exclude those values.</p>
<p>The undefined value can be expressed using the &quot;0:0&quot; string.</p> <h3>Color</h3>
<p>It can be the name of a color as defined below (case insensitive match) or a &quot;[0x|#]RRGGBB[AA]&quot; sequence, possibly followed by @ and a string representing the alpha component.</p>
<p>The alpha component may be a string composed by &quot;0x&quot; followed by an hexadecimal number or a decimal number between 0.0 and 1.0, which represents the opacity value (<b>0x00</b> or <b>0.0</b> means completely transparent, <b>0xff</b> or <b>1.0</b> completely opaque). If the alpha component is not specified then <b>0xff</b> is assumed.</p>
<p>The string <b>random</b> will result in a random color.</p>
<p>The following names of colors are recognized:</p>
<dl> 
<dt><b>AliceBlue</b></dt> 
<dd>0xF0F8FF</dd> 
<dt><b>AntiqueWhite</b></dt> 
<dd>0xFAEBD7</dd> 
<dt><b>Aqua</b></dt> 
<dd>0x00FFFF</dd> 
<dt><b>Aquamarine</b></dt> 
<dd>0x7FFFD4</dd> 
<dt><b>Azure</b></dt> 
<dd>0xF0FFFF</dd> 
<dt><b>Beige</b></dt> 
<dd>0xF5F5DC</dd> 
<dt><b>Bisque</b></dt> 
<dd>0xFFE4C4</dd> 
<dt><b>Black</b></dt> 
<dd>0x000000</dd> 
<dt><b>BlanchedAlmond</b></dt> 
<dd>0xFFEBCD</dd> 
<dt><b>Blue</b></dt> 
<dd>0x0000FF</dd> 
<dt><b>BlueViolet</b></dt> 
<dd>0x8A2BE2</dd> 
<dt><b>Brown</b></dt> 
<dd>0xA52A2A</dd> 
<dt><b>BurlyWood</b></dt> 
<dd>0xDEB887</dd> 
<dt><b>CadetBlue</b></dt> 
<dd>0x5F9EA0</dd> 
<dt><b>Chartreuse</b></dt> 
<dd>0x7FFF00</dd> 
<dt><b>Chocolate</b></dt> 
<dd>0xD2691E</dd> 
<dt><b>Coral</b></dt> 
<dd>0xFF7F50</dd> 
<dt><b>CornflowerBlue</b></dt> 
<dd>0x6495ED</dd> 
<dt><b>Cornsilk</b></dt> 
<dd>0xFFF8DC</dd> 
<dt><b>Crimson</b></dt> 
<dd>0xDC143C</dd> 
<dt><b>Cyan</b></dt> 
<dd>0x00FFFF</dd> 
<dt><b>DarkBlue</b></dt> 
<dd>0x00008B</dd> 
<dt><b>DarkCyan</b></dt> 
<dd>0x008B8B</dd> 
<dt><b>DarkGoldenRod</b></dt> 
<dd>0xB8860B</dd> 
<dt><b>DarkGray</b></dt> 
<dd>0xA9A9A9</dd> 
<dt><b>DarkGreen</b></dt> 
<dd>0x006400</dd> 
<dt><b>DarkKhaki</b></dt> 
<dd>0xBDB76B</dd> 
<dt><b>DarkMagenta</b></dt> 
<dd>0x8B008B</dd> 
<dt><b>DarkOliveGreen</b></dt> 
<dd>0x556B2F</dd> 
<dt><b>Darkorange</b></dt> 
<dd>0xFF8C00</dd> 
<dt><b>DarkOrchid</b></dt> 
<dd>0x9932CC</dd> 
<dt><b>DarkRed</b></dt> 
<dd>0x8B0000</dd> 
<dt><b>DarkSalmon</b></dt> 
<dd>0xE9967A</dd> 
<dt><b>DarkSeaGreen</b></dt> 
<dd>0x8FBC8F</dd> 
<dt><b>DarkSlateBlue</b></dt> 
<dd>0x483D8B</dd> 
<dt><b>DarkSlateGray</b></dt> 
<dd>0x2F4F4F</dd> 
<dt><b>DarkTurquoise</b></dt> 
<dd>0x00CED1</dd> 
<dt><b>DarkViolet</b></dt> 
<dd>0x9400D3</dd> 
<dt><b>DeepPink</b></dt> 
<dd>0xFF1493</dd> 
<dt><b>DeepSkyBlue</b></dt> 
<dd>0x00BFFF</dd> 
<dt><b>DimGray</b></dt> 
<dd>0x696969</dd> 
<dt><b>DodgerBlue</b></dt> 
<dd>0x1E90FF</dd> 
<dt><b>FireBrick</b></dt> 
<dd>0xB22222</dd> 
<dt><b>FloralWhite</b></dt> 
<dd>0xFFFAF0</dd> 
<dt><b>ForestGreen</b></dt> 
<dd>0x228B22</dd> 
<dt><b>Fuchsia</b></dt> 
<dd>0xFF00FF</dd> 
<dt><b>Gainsboro</b></dt> 
<dd>0xDCDCDC</dd> 
<dt><b>GhostWhite</b></dt> 
<dd>0xF8F8FF</dd> 
<dt><b>Gold</b></dt> 
<dd>0xFFD700</dd> 
<dt><b>GoldenRod</b></dt> 
<dd>0xDAA520</dd> 
<dt><b>Gray</b></dt> 
<dd>0x808080</dd> 
<dt><b>Green</b></dt> 
<dd>0x008000</dd> 
<dt><b>GreenYellow</b></dt> 
<dd>0xADFF2F</dd> 
<dt><b>HoneyDew</b></dt> 
<dd>0xF0FFF0</dd> 
<dt><b>HotPink</b></dt> 
<dd>0xFF69B4</dd> 
<dt><b>IndianRed</b></dt> 
<dd>0xCD5C5C</dd> 
<dt><b>Indigo</b></dt> 
<dd>0x4B0082</dd> 
<dt><b>Ivory</b></dt> 
<dd>0xFFFFF0</dd> 
<dt><b>Khaki</b></dt> 
<dd>0xF0E68C</dd> 
<dt><b>Lavender</b></dt> 
<dd>0xE6E6FA</dd> 
<dt><b>LavenderBlush</b></dt> 
<dd>0xFFF0F5</dd> 
<dt><b>LawnGreen</b></dt> 
<dd>0x7CFC00</dd> 
<dt><b>LemonChiffon</b></dt> 
<dd>0xFFFACD</dd> 
<dt><b>LightBlue</b></dt> 
<dd>0xADD8E6</dd> 
<dt><b>LightCoral</b></dt> 
<dd>0xF08080</dd> 
<dt><b>LightCyan</b></dt> 
<dd>0xE0FFFF</dd> 
<dt><b>LightGoldenRodYellow</b></dt> 
<dd>0xFAFAD2</dd> 
<dt><b>LightGreen</b></dt> 
<dd>0x90EE90</dd> 
<dt><b>LightGrey</b></dt> 
<dd>0xD3D3D3</dd> 
<dt><b>LightPink</b></dt> 
<dd>0xFFB6C1</dd> 
<dt><b>LightSalmon</b></dt> 
<dd>0xFFA07A</dd> 
<dt><b>LightSeaGreen</b></dt> 
<dd>0x20B2AA</dd> 
<dt><b>LightSkyBlue</b></dt> 
<dd>0x87CEFA</dd> 
<dt><b>LightSlateGray</b></dt> 
<dd>0x778899</dd> 
<dt><b>LightSteelBlue</b></dt> 
<dd>0xB0C4DE</dd> 
<dt><b>LightYellow</b></dt> 
<dd>0xFFFFE0</dd> 
<dt><b>Lime</b></dt> 
<dd>0x00FF00</dd> 
<dt><b>LimeGreen</b></dt> 
<dd>0x32CD32</dd> 
<dt><b>Linen</b></dt> 
<dd>0xFAF0E6</dd> 
<dt><b>Magenta</b></dt> 
<dd>0xFF00FF</dd> 
<dt><b>Maroon</b></dt> 
<dd>0x800000</dd> 
<dt><b>MediumAquaMarine</b></dt> 
<dd>0x66CDAA</dd> 
<dt><b>MediumBlue</b></dt> 
<dd>0x0000CD</dd> 
<dt><b>MediumOrchid</b></dt> 
<dd>0xBA55D3</dd> 
<dt><b>MediumPurple</b></dt> 
<dd>0x9370D8</dd> 
<dt><b>MediumSeaGreen</b></dt> 
<dd>0x3CB371</dd> 
<dt><b>MediumSlateBlue</b></dt> 
<dd>0x7B68EE</dd> 
<dt><b>MediumSpringGreen</b></dt> 
<dd>0x00FA9A</dd> 
<dt><b>MediumTurquoise</b></dt> 
<dd>0x48D1CC</dd> 
<dt><b>MediumVioletRed</b></dt> 
<dd>0xC71585</dd> 
<dt><b>MidnightBlue</b></dt> 
<dd>0x191970</dd> 
<dt><b>MintCream</b></dt> 
<dd>0xF5FFFA</dd> 
<dt><b>MistyRose</b></dt> 
<dd>0xFFE4E1</dd> 
<dt><b>Moccasin</b></dt> 
<dd>0xFFE4B5</dd> 
<dt><b>NavajoWhite</b></dt> 
<dd>0xFFDEAD</dd> 
<dt><b>Navy</b></dt> 
<dd>0x000080</dd> 
<dt><b>OldLace</b></dt> 
<dd>0xFDF5E6</dd> 
<dt><b>Olive</b></dt> 
<dd>0x808000</dd> 
<dt><b>OliveDrab</b></dt> 
<dd>0x6B8E23</dd> 
<dt><b>Orange</b></dt> 
<dd>0xFFA500</dd> 
<dt><b>OrangeRed</b></dt> 
<dd>0xFF4500</dd> 
<dt><b>Orchid</b></dt> 
<dd>0xDA70D6</dd> 
<dt><b>PaleGoldenRod</b></dt> 
<dd>0xEEE8AA</dd> 
<dt><b>PaleGreen</b></dt> 
<dd>0x98FB98</dd> 
<dt><b>PaleTurquoise</b></dt> 
<dd>0xAFEEEE</dd> 
<dt><b>PaleVioletRed</b></dt> 
<dd>0xD87093</dd> 
<dt><b>PapayaWhip</b></dt> 
<dd>0xFFEFD5</dd> 
<dt><b>PeachPuff</b></dt> 
<dd>0xFFDAB9</dd> 
<dt><b>Peru</b></dt> 
<dd>0xCD853F</dd> 
<dt><b>Pink</b></dt> 
<dd>0xFFC0CB</dd> 
<dt><b>Plum</b></dt> 
<dd>0xDDA0DD</dd> 
<dt><b>PowderBlue</b></dt> 
<dd>0xB0E0E6</dd> 
<dt><b>Purple</b></dt> 
<dd>0x800080</dd> 
<dt><b>Red</b></dt> 
<dd>0xFF0000</dd> 
<dt><b>RosyBrown</b></dt> 
<dd>0xBC8F8F</dd> 
<dt><b>RoyalBlue</b></dt> 
<dd>0x4169E1</dd> 
<dt><b>SaddleBrown</b></dt> 
<dd>0x8B4513</dd> 
<dt><b>Salmon</b></dt> 
<dd>0xFA8072</dd> 
<dt><b>SandyBrown</b></dt> 
<dd>0xF4A460</dd> 
<dt><b>SeaGreen</b></dt> 
<dd>0x2E8B57</dd> 
<dt><b>SeaShell</b></dt> 
<dd>0xFFF5EE</dd> 
<dt><b>Sienna</b></dt> 
<dd>0xA0522D</dd> 
<dt><b>Silver</b></dt> 
<dd>0xC0C0C0</dd> 
<dt><b>SkyBlue</b></dt> 
<dd>0x87CEEB</dd> 
<dt><b>SlateBlue</b></dt> 
<dd>0x6A5ACD</dd> 
<dt><b>SlateGray</b></dt> 
<dd>0x708090</dd> 
<dt><b>Snow</b></dt> 
<dd>0xFFFAFA</dd> 
<dt><b>SpringGreen</b></dt> 
<dd>0x00FF7F</dd> 
<dt><b>SteelBlue</b></dt> 
<dd>0x4682B4</dd> 
<dt><b>Tan</b></dt> 
<dd>0xD2B48C</dd> 
<dt><b>Teal</b></dt> 
<dd>0x008080</dd> 
<dt><b>Thistle</b></dt> 
<dd>0xD8BFD8</dd> 
<dt><b>Tomato</b></dt> 
<dd>0xFF6347</dd> 
<dt><b>Turquoise</b></dt> 
<dd>0x40E0D0</dd> 
<dt><b>Violet</b></dt> 
<dd>0xEE82EE</dd> 
<dt><b>Wheat</b></dt> 
<dd>0xF5DEB3</dd> 
<dt><b>White</b></dt> 
<dd>0xFFFFFF</dd> 
<dt><b>WhiteSmoke</b></dt> 
<dd>0xF5F5F5</dd> 
<dt><b>Yellow</b></dt> 
<dd>0xFFFF00</dd> 
<dt><b>YellowGreen</b></dt> 
<dd>0x9ACD32</dd>
</dl> <h3>Channel Layout</h3>
<p>A channel layout specifies the spatial disposition of the channels in a multi-channel audio stream. To specify a channel layout, FFmpeg makes use of a special syntax.</p>
<p>Individual channels are identified by an id, as given by the table below:</p>
<dl> 
<dt><b>FL</b></dt> 
<dd>front left</dd> 
<dt><b>FR</b></dt> 
<dd>front right</dd> 
<dt><b>FC</b></dt> 
<dd>front center</dd> 
<dt><b>LFE</b></dt> 
<dd>low frequency</dd> 
<dt><b>BL</b></dt> 
<dd>back left</dd> 
<dt><b>BR</b></dt> 
<dd>back right</dd> 
<dt><b>FLC</b></dt> 
<dd>front left-of-center</dd> 
<dt><b>FRC</b></dt> 
<dd>front right-of-center</dd> 
<dt><b>BC</b></dt> 
<dd>back center</dd> 
<dt><b>SL</b></dt> 
<dd>side left</dd> 
<dt><b>SR</b></dt> 
<dd>side right</dd> 
<dt><b>TC</b></dt> 
<dd>top center</dd> 
<dt><b>TFL</b></dt> 
<dd>top front left</dd> 
<dt><b>TFC</b></dt> 
<dd>top front center</dd> 
<dt><b>TFR</b></dt> 
<dd>top front right</dd> 
<dt><b>TBL</b></dt> 
<dd>top back left</dd> 
<dt><b>TBC</b></dt> 
<dd>top back center</dd> 
<dt><b>TBR</b></dt> 
<dd>top back right</dd> 
<dt><b>DL</b></dt> 
<dd>downmix left</dd> 
<dt><b>DR</b></dt> 
<dd>downmix right</dd> 
<dt><b>WL</b></dt> 
<dd>wide left</dd> 
<dt><b>WR</b></dt> 
<dd>wide right</dd> 
<dt><b>SDL</b></dt> 
<dd>surround direct left</dd> 
<dt><b>SDR</b></dt> 
<dd>surround direct right</dd> 
<dt><b>LFE2</b></dt> 
<dd>low frequency 2</dd>
</dl>
<p>Standard channel layout compositions can be specified by using the following identifiers:</p>
<dl> 
<dt><b>mono</b></dt> 
<dd>FC</dd> 
<dt><b>stereo</b></dt> 
<dd>FL+FR</dd> 
<dt><b>2.1</b></dt> 
<dd>FL+FR+LFE</dd> 
<dt><b>3.0</b></dt> 
<dd>FL+FR+FC</dd> 
<dt><b>3.0(back)</b></dt> 
<dd>FL+FR+BC</dd> 
<dt><b>4.0</b></dt> 
<dd>FL+FR+FC+BC</dd> 
<dt><b>quad</b></dt> 
<dd>FL+FR+BL+BR</dd> 
<dt><b>quad(side)</b></dt> 
<dd>FL+FR+SL+SR</dd> 
<dt><b>3.1</b></dt> 
<dd>FL+FR+FC+LFE</dd> 
<dt><b>5.0</b></dt> 
<dd>FL+FR+FC+BL+BR</dd> 
<dt><b>5.0(side)</b></dt> 
<dd>FL+FR+FC+SL+SR</dd> 
<dt><b>4.1</b></dt> 
<dd>FL+FR+FC+LFE+BC</dd> 
<dt><b>5.1</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR</dd> 
<dt><b>5.1(side)</b></dt> 
<dd>FL+FR+FC+LFE+SL+SR</dd> 
<dt><b>6.0</b></dt> 
<dd>FL+FR+FC+BC+SL+SR</dd> 
<dt><b>6.0(front)</b></dt> 
<dd>FL+FR+FLC+FRC+SL+SR</dd> 
<dt><b>3.1.2</b></dt> 
<dd>FL+FR+FC+LFE+TFL+TFR</dd> 
<dt><b>hexagonal</b></dt> 
<dd>FL+FR+FC+BL+BR+BC</dd> 
<dt><b>6.1</b></dt> 
<dd>FL+FR+FC+LFE+BC+SL+SR</dd> 
<dt><b>6.1</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+BC</dd> 
<dt><b>6.1(front)</b></dt> 
<dd>FL+FR+LFE+FLC+FRC+SL+SR</dd> 
<dt><b>7.0</b></dt> 
<dd>FL+FR+FC+BL+BR+SL+SR</dd> 
<dt><b>7.0(front)</b></dt> 
<dd>FL+FR+FC+FLC+FRC+SL+SR</dd> 
<dt><b>7.1</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+SL+SR</dd> 
<dt><b>7.1(wide)</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+FLC+FRC</dd> 
<dt><b>7.1(wide-side)</b></dt> 
<dd>FL+FR+FC+LFE+FLC+FRC+SL+SR</dd> 
<dt><b>5.1.2</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+TFL+TFR</dd> 
<dt><b>octagonal</b></dt> 
<dd>FL+FR+FC+BL+BR+BC+SL+SR</dd> 
<dt><b>cube</b></dt> 
<dd>FL+FR+BL+BR+TFL+TFR+TBL+TBR</dd> 
<dt><b>5.1.4</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+TFL+TFR+TBL+TBR</dd> 
<dt><b>7.1.2</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+SL+SR+TFL+TFR</dd> 
<dt><b>7.1.4</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+SL+SR+TFL+TFR+TBL+TBR</dd> 
<dt><b>7.2.3</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+SL+SR+TFL+TFR+TBC+LFE2</dd> 
<dt><b>9.1.4</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+FLC+FRC+SL+SR+TFL+TFR+TBL+TBR</dd> 
<dt><b>9.1.6</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+FLC+FRC+SL+SR+TFL+TFR+TBL+TBR+TSL+TSR</dd> 
<dt><b>hexadecagonal</b></dt> 
<dd>FL+FR+FC+BL+BR+BC+SL+SR+WL+WR+TBL+TBR+TBC+TFC+TFL+TFR</dd> 
<dt><b>binaural</b></dt> 
<dd>BIL+BIR</dd> 
<dt><b>downmix</b></dt> 
<dd>DL+DR</dd> 
<dt><b>22.2</b></dt> 
<dd>FL+FR+FC+LFE+BL+BR+FLC+FRC+BC+SL+SR+TC+TFL+TFC+TFR+TBL+TBC+TBR+LFE2+TSL+TSR+BFC+BFL+BFR</dd>
</dl>
<p>A custom channel layout can be specified as a sequence of terms, separated by '+'. Each term can be:</p>
<dl> 
<dt>•</dt> 
<dd>the name of a single channel (e.g. <b>FL</b>, <b>FR</b>, <b>FC</b>, <b>LFE</b>, etc.), each optionally containing a custom name after a '@', (e.g. <b>FL@Left</b>, <b>FR@Right</b>, <b>FC@Center</b>, <b>LFE@Low_Frequency</b>, etc.)</dd>
</dl>
<p>A standard channel layout can be specified by the following:</p>
<ul> <li>the name of a single channel (e.g. <b>FL</b>, <b>FR</b>, <b>FC</b>, <b>LFE</b>, etc.)</li> <li>the name of a standard channel layout (e.g. <b>mono</b>, <b>stereo</b>, <b>4.0</b>, <b>quad</b>, <b>5.0</b>, etc.)</li> <li>a number of channels, in decimal, followed by 'c', yielding the default channel layout for that number of channels (see the function &quot;av_channel_layout_default&quot;). Note that not all channel counts have a default layout.</li> <li>a number of channels, in decimal, followed by 'C', yielding an unknown channel layout with the specified number of channels. Note that not all channel layout specification strings support unknown channel layouts.</li> <li>a channel layout mask, in hexadecimal starting with &quot;0x&quot; (see the &quot;AV_CH_*&quot; macros in <i>libavutil/channel_layout.h</i>.</li>
</ul>
<p>Before libavutil version 53 the trailing character &quot;c&quot; to specify a number of channels was optional, but now it is required, while a channel layout mask can also be specified as a decimal number (if and only if not followed by &quot;c&quot; or &quot;C&quot;).</p>
<p>See also the function &quot;av_channel_layout_from_string&quot; defined in <i>libavutil/channel_layout.h</i>.</p> <h2>EXPRESSION EVALUATION</h2>
<p>When evaluating an arithmetic expression, FFmpeg uses an internal formula evaluator, implemented through the <i>libavutil/eval.h</i> interface.</p>
<p>An expression may contain unary, binary operators, constants, and functions.</p>
<p>Two expressions <i>expr1</i> and <i>expr2</i> can be combined to form another expression &quot;<i>expr1</i>;<i>expr2</i>&quot;. <i>expr1</i> and <i>expr2</i> are evaluated in turn, and the new expression evaluates to the value of <i>expr2</i>.</p>
<p>The following binary operators are available: &quot;+&quot;, &quot;-&quot;, &quot;*&quot;, &quot;/&quot;, &quot;^&quot;.</p>
<p>The following unary operators are available: &quot;+&quot;, &quot;-&quot;.</p>
<p>Some internal variables can be used to store and load intermediary results. They can be accessed using the &quot;ld&quot; and &quot;st&quot; functions with an index argument varying from 0 to 9 to specify which internal variable to access.</p>
<p>The following functions are available:</p>
<dl> 
<dt><b>abs(x)</b></dt> 
<dd>Compute absolute value of <i>x</i>.</dd> 
<dt><b>acos(x)</b></dt> 
<dd>Compute arccosine of <i>x</i>.</dd> 
<dt><b>asin(x)</b></dt> 
<dd>Compute arcsine of <i>x</i>.</dd> 
<dt><b>atan(x)</b></dt> 
<dd>Compute arctangent of <i>x</i>.</dd> 
<dt><b>atan2(y, x)</b></dt> 
<dd>Compute principal value of the arc tangent of <i>y</i>/<i>x</i>.</dd> 
<dt><b>between(x, min, max)</b></dt> 
<dd>Return 1 if <i>x</i> is greater than or equal to <i>min</i> and lesser than or equal to <i>max</i>, 0 otherwise.</dd> 
<dt><b>bitand(x, y)</b></dt> 
 
<dt><b>bitor(x, y)</b></dt> 
<dd>Compute bitwise and/or operation on <i>x</i> and <i>y</i>. <p>The results of the evaluation of <i>x</i> and <i>y</i> are converted to integers before executing the bitwise operation.</p> <p>Note that both the conversion to integer and the conversion back to floating point can lose precision. Beware of unexpected results for large numbers (usually 2^53 and larger).</p> </dd> 
<dt><b>ceil(expr)</b></dt> 
<dd>Round the value of expression <i>expr</i> upwards to the nearest integer. For example, &quot;ceil(1.5)&quot; is &quot;2.0&quot;.</dd> 
<dt><b>clip(x, min, max)</b></dt> 
<dd>Return the value of <i>x</i> clipped between <i>min</i> and <i>max</i>.</dd> 
<dt><b>cos(x)</b></dt> 
<dd>Compute cosine of <i>x</i>.</dd> 
<dt><b>cosh(x)</b></dt> 
<dd>Compute hyperbolic cosine of <i>x</i>.</dd> 
<dt><b>eq(x, y)</b></dt> 
<dd>Return 1 if <i>x</i> and <i>y</i> are equivalent, 0 otherwise.</dd> 
<dt><b>exp(x)</b></dt> 
<dd>Compute exponential of <i>x</i> (with base &quot;e&quot;, the Euler's number).</dd> 
<dt><b>floor(expr)</b></dt> 
<dd>Round the value of expression <i>expr</i> downwards to the nearest integer. For example, &quot;floor(-1.5)&quot; is &quot;-2.0&quot;.</dd> 
<dt><b>gauss(x)</b></dt> 
<dd>Compute Gauss function of <i>x</i>, corresponding to &quot;exp(-x*x/2) / sqrt(2*PI)&quot;.</dd> 
<dt><b>gcd(x, y)</b></dt> 
<dd>Return the greatest common divisor of <i>x</i> and <i>y</i>. If both <i>x</i> and <i>y</i> are 0 or either or both are less than zero then behavior is undefined.</dd> 
<dt><b>gt(x, y)</b></dt> 
<dd>Return 1 if <i>x</i> is greater than <i>y</i>, 0 otherwise.</dd> 
<dt><b>gte(x, y)</b></dt> 
<dd>Return 1 if <i>x</i> is greater than or equal to <i>y</i>, 0 otherwise.</dd> 
<dt><b>hypot(x, y)</b></dt> 
<dd>This function is similar to the C function with the same name; it returns &quot;sqrt(<i>x</i>*<i>x</i> + <i>y</i>*<i>y</i>)&quot;, the length of the hypotenuse of a right triangle with sides of length <i>x</i> and <i>y</i>, or the distance of the point (<i>x</i>, <i>y</i>) from the origin.</dd> 
<dt><b>if(x, y)</b></dt> 
<dd>Evaluate <i>x</i>, and if the result is non-zero return the result of the evaluation of <i>y</i>, return 0 otherwise.</dd> 
<dt><b>if(x, y, z)</b></dt> 
<dd>Evaluate <i>x</i>, and if the result is non-zero return the evaluation result of <i>y</i>, otherwise the evaluation result of <i>z</i>.</dd> 
<dt><b>ifnot(x, y)</b></dt> 
<dd>Evaluate <i>x</i>, and if the result is zero return the result of the evaluation of <i>y</i>, return 0 otherwise.</dd> 
<dt><b>ifnot(x, y, z)</b></dt> 
<dd>Evaluate <i>x</i>, and if the result is zero return the evaluation result of <i>y</i>, otherwise the evaluation result of <i>z</i>.</dd> 
<dt><b>isinf(x)</b></dt> 
<dd>Return 1.0 if <i>x</i> is +/-INFINITY, 0.0 otherwise.</dd> 
<dt><b>isnan(x)</b></dt> 
<dd>Return 1.0 if <i>x</i> is NAN, 0.0 otherwise.</dd> 
<dt><b>ld(idx)</b></dt> 
<dd>Load the value of the internal variable with index <i>idx</i>, which was previously stored with st(<i>idx</i>, <i>expr</i>). The function returns the loaded value.</dd> 
<dt><b>lerp(x, y, z)</b></dt> 
<dd>Return linear interpolation between <i>x</i> and <i>y</i> by amount of <i>z</i>.</dd> 
<dt><b>log(x)</b></dt> 
<dd>Compute natural logarithm of <i>x</i>.</dd> 
<dt><b>lt(x, y)</b></dt> 
<dd>Return 1 if <i>x</i> is lesser than <i>y</i>, 0 otherwise.</dd> 
<dt><b>lte(x, y)</b></dt> 
<dd>Return 1 if <i>x</i> is lesser than or equal to <i>y</i>, 0 otherwise.</dd> 
<dt><b>max(x, y)</b></dt> 
<dd>Return the maximum between <i>x</i> and <i>y</i>.</dd> 
<dt><b>min(x, y)</b></dt> 
<dd>Return the minimum between <i>x</i> and <i>y</i>.</dd> 
<dt><b>mod(x, y)</b></dt> 
<dd>Compute the remainder of division of <i>x</i> by <i>y</i>.</dd> 
<dt><b>not(expr)</b></dt> 
<dd>Return 1.0 if <i>expr</i> is zero, 0.0 otherwise.</dd> 
<dt><b>pow(x, y)</b></dt> 
<dd>Compute the power of <i>x</i> elevated <i>y</i>, it is equivalent to &quot;(<i>x</i>)^(<i>y</i>)&quot;.</dd> 
<dt><b>print(t)</b></dt> 
 
<dt><b>print(t, l)</b></dt> 
<dd>Print the value of expression <i>t</i> with loglevel <i>l</i>. If <i>l</i> is not specified then a default log level is used. Return the value of the expression printed.</dd> 
<dt><b>random(idx)</b></dt> 
<dd>Return a pseudo random value between 0.0 and 1.0. <i>idx</i> is the index of the internal variable used to save the seed/state, which can be previously stored with st(idx). <p>To initialize the seed, you need to store the seed value as a 64-bit unsigned integer in the internal variable with index <i>idx</i>.</p> <p>For example, to store the seed with value 42 in the internal variable with index 0 and print a few random values:</p>  <pre>        st(0,42); print(random(0)); print(random(0)); print(random(0))
    </pre> </dd> 
<dt><b>randomi(idx, min, max)</b></dt> 
<dd>Return a pseudo random value in the interval between <i>min</i> and <i>max</i>. <i>idx</i> is the index of the internal variable which will be used to save the seed/state, which can be previously stored with st(idx). <p>To initialize the seed, you need to store the seed value as a 64-bit unsigned integer in the internal variable with index <i>idx</i>.</p> </dd> 
<dt><b>root(expr, max)</b></dt> 
<dd>Find an input value for which the function represented by <i>expr</i> with argument <b><i>ld</i></b><i>(0)</i> is 0 in the interval 0..<i>max</i>. <p>The expression in <i>expr</i> must denote a continuous function or the result is undefined.</p> <p><b><i>ld</i></b><i>(0)</i> is used to represent the function input value, which means that the given expression will be evaluated multiple times with various input values that the expression can access through ld(0). When the expression evaluates to 0 then the corresponding input value will be returned.</p> </dd> 
<dt><b>round(expr)</b></dt> 
<dd>Round the value of expression <i>expr</i> to the nearest integer. For example, &quot;round(1.5)&quot; is &quot;2.0&quot;.</dd> 
<dt><b>sgn(x)</b></dt> 
<dd>Compute sign of <i>x</i>.</dd> 
<dt><b>sin(x)</b></dt> 
<dd>Compute sine of <i>x</i>.</dd> 
<dt><b>sinh(x)</b></dt> 
<dd>Compute hyperbolic sine of <i>x</i>.</dd> 
<dt><b>sqrt(expr)</b></dt> 
<dd>Compute the square root of <i>expr</i>. This is equivalent to &quot;(<i>expr</i>)^.5&quot;.</dd> 
<dt><b>squish(x)</b></dt> 
<dd>Compute expression &quot;1/(1 + exp(4*x))&quot;.</dd> 
<dt><b>st(idx, expr)</b></dt> 
<dd>Store the value of the expression <i>expr</i> in an internal variable. <i>idx</i> specifies the index of the variable where to store the value, and it is a value ranging from 0 to 9. The function returns the value stored in the internal variable. <p>The stored value can be retrieved with ld(var).</p> <p>Note: variables are currently not shared between expressions.</p> </dd> 
<dt><b>tan(x)</b></dt> 
<dd>Compute tangent of <i>x</i>.</dd> 
<dt><b>tanh(x)</b></dt> 
<dd>Compute hyperbolic tangent of <i>x</i>.</dd> 
<dt><b>taylor(expr, x)</b></dt> 
 
<dt><b>taylor(expr, x, idx)</b></dt> 
<dd>Evaluate a Taylor series at <i>x</i>, given an expression representing the ld(idx)-th derivative of a function at 0. <p>When the series does not converge the result is undefined.</p> <p><i>ld(idx)</i> is used to represent the derivative order in <i>expr</i>, which means that the given expression will be evaluated multiple times with various input values that the expression can access through ld(idx). If <i>idx</i> is not specified then 0 is assumed.</p> <p>Note, when you have the derivatives at y instead of 0, &quot;taylor(expr, x-y)&quot; can be used.</p> </dd> 
<dt><b>time(0)</b></dt> 
<dd>Return the current (wallclock) time in seconds.</dd> 
<dt><b>trunc(expr)</b></dt> 
<dd>Round the value of expression <i>expr</i> towards zero to the nearest integer. For example, &quot;trunc(-1.5)&quot; is &quot;-1.0&quot;.</dd> 
<dt><b>while(cond, expr)</b></dt> 
<dd>Evaluate expression <i>expr</i> while the expression <i>cond</i> is non-zero, and returns the value of the last <i>expr</i> evaluation, or NAN if <i>cond</i> was always false.</dd>
</dl>
<p>The following constants are available:</p>
<dl> 
<dt><b>PI</b></dt> 
<dd>area of the unit disc, approximately 3.14</dd> 
<dt><b>E</b></dt> 
<dd><b>exp</b>(1) (Euler's number), approximately 2.718</dd> 
<dt><b>PHI</b></dt> 
<dd>golden ratio (1+<b>sqrt</b>(5))/2, approximately 1.618</dd>
</dl>
<p>Assuming that an expression is considered &quot;true&quot; if it has a non-zero value, note that:</p>
<p>&quot;*&quot; works like AND</p>
<p>&quot;+&quot; works like OR</p>
<p>For example the construct:</p>

<pre>        if (A AND B) then C
</pre>
<p>is equivalent to:</p>

<pre>        if(A*B, C)
</pre>
<p>In your C code, you can extend the list of unary and binary functions, and define recognized constants, so that they are available for your expressions.</p>
<p>The evaluator also recognizes the International System unit prefixes. If 'i' is appended after the prefix, binary prefixes are used, which are based on powers of 1024 instead of powers of 1000. The 'B' postfix multiplies the value by 8, and can be appended after a unit prefix or used alone. This allows using for example 'KB', 'MiB', 'G' and 'B' as number postfix.</p>
<p>The list of available International System prefixes follows, with indication of the corresponding powers of 10 and of 2.</p>
<dl> 
<dt><b>y</b></dt> 
<dd>10^-24 / 2^-80</dd> 
<dt><b>z</b></dt> 
<dd>10^-21 / 2^-70</dd> 
<dt><b>a</b></dt> 
<dd>10^-18 / 2^-60</dd> 
<dt><b>f</b></dt> 
<dd>10^-15 / 2^-50</dd> 
<dt><b>p</b></dt> 
<dd>10^-12 / 2^-40</dd> 
<dt><b>n</b></dt> 
<dd>10^-9 / 2^-30</dd> 
<dt><b>u</b></dt> 
<dd>10^-6 / 2^-20</dd> 
<dt><b>m</b></dt> 
<dd>10^-3 / 2^-10</dd> 
<dt><b>c</b></dt> 
<dd>10^-2</dd> 
<dt><b>d</b></dt> 
<dd>10^-1</dd> 
<dt><b>h</b></dt> 
<dd>10^2</dd> 
<dt><b>k</b></dt> 
<dd>10^3 / 2^10</dd> 
<dt><b>K</b></dt> 
<dd>10^3 / 2^10</dd> 
<dt><b>M</b></dt> 
<dd>10^6 / 2^20</dd> 
<dt><b>G</b></dt> 
<dd>10^9 / 2^30</dd> 
<dt><b>T</b></dt> 
<dd>10^12 / 2^40</dd> 
<dt><b>P</b></dt> 
<dd>10^15 / 2^50</dd> 
<dt><b>E</b></dt> 
<dd>10^18 / 2^60</dd> 
<dt><b>Z</b></dt> 
<dd>10^21 / 2^70</dd> 
<dt><b>Y</b></dt> 
<dd>10^24 / 2^80</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/3-libavutil/">libavutil</a></b>(3)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>

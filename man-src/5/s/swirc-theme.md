---
title: "swirc.theme(5)"
name: "swirc-theme"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swirc-theme/"
description: "swirc.theme – how to write themes for swirc"
---

<p><code>swirc.theme</code> – how to write themes for swirc</p> <h2>DESCRIPTION</h2>
<p>This manual page is the ultimate reference to consult when writing themes to swirc(1).</p> <h2>TEXT DECORATION</h2>
<table> <tr> <td><b>What</b></td> <td><b>Hex</b></td> <td><b>Octal</b></td> <td><b>Appearance</b></td> </tr> <tr> <td>Blink</td> <td>1d</td> <td>035</td> <td>^]</td> </tr> <tr> <td>Bold</td> <td>02</td> <td>002</td> <td>^B</td> </tr> <tr> <td>Color</td> <td>03</td> <td>003</td> <td>^C</td> </tr> <tr> <td>Normal</td> <td>0f</td> <td>017</td> <td>^O</td> </tr> <tr> <td>Reverse</td> <td>16</td> <td>026</td> <td>^V</td> </tr> <tr> <td>Underline</td> <td>1f</td> <td>037</td> <td>^_</td> </tr>
</table>
<p>Example usage:</p> <pre>blabla ^Bbold text^B blabla
blabla ^Vreversed text^V blabla
blabla ^_underlined text^_ blabla</pre> <p>Always use the <i>literal</i> control characters because else it won't work!</p>
<p>Blink is a no operation because it's annoying.</p> <h2>COLORS</h2>
<table> <tr> <td><b>Number</b></td> <td><b>Name</b></td> <td><b></b></td> </tr> <tr> <td>00</td> <td>white</td> <td></td> </tr> <tr> <td>01</td> <td>black</td> <td></td> </tr> <tr> <td>02</td> <td>blue</td> <td>(navy)</td> </tr> <tr> <td>03</td> <td>green</td> <td></td> </tr> <tr> <td>04</td> <td>red</td> <td></td> </tr> <tr> <td>05</td> <td>brown</td> <td>(maroon)</td> </tr> <tr> <td>06</td> <td>purple</td> <td></td> </tr> <tr> <td>07</td> <td>orange</td> <td>(olive)</td> </tr> <tr> <td>08</td> <td>yellow</td> <td></td> </tr> <tr> <td>09</td> <td>lt.green</td> <td>(lime)</td> </tr> <tr> <td>10</td> <td>teal</td> <td>(a kinda green/blue cyan)</td> </tr> <tr> <td>11</td> <td>lt.cyan</td> <td>(cyan ?) (aqua)</td> </tr> <tr> <td>12</td> <td>lt.blue</td> <td>(royal)</td> </tr> <tr> <td>13</td> <td>pink</td> <td>(light purple) (fuchsia)</td> </tr> <tr> <td>14</td> <td>grey</td> <td></td> </tr> <tr> <td>15</td> <td>lt.grey</td> <td>(silver)</td> </tr>
</table>
<p>For the colors 16-99 see the output of the command <b>/colormap</b>. Enough color pairs must've been initialized. (193 color pairs are too few for the colors 16-99 to be used as backgrounds.)</p>
<p>The syntax of the color attribute in text has the format ^CN[,M]. N will be the text (foreground) color and M the background color. A background color (M) is optional and is not always included.</p>
<p>N and M can maximally be two digits long. Although the colors {0,1,2,...,9} are supported you are highly encouraged to use {00,01,02,...,09}.</p>
<p>A plain ^C can be used to turn the color effect off. While typing ^O will make sure ALL the text effects gets reset. For example:</p> <pre>blabla ^C05,02red text on blue background^C blabla
blabla ^C09green text^O blabla</pre> <p>Of course settings can start with colored text and a closing ^C is not essential.</p> <h2>SETTING TYPES</h2>
<p>See swirc.conf(5).</p> <h2>SETTINGS</h2>
<dl> 
<dt><b>term_background</b> (<i>int</i>)</dt> 
<dd>Which background color (0-15) is this theme written for? <pre>0 = white
1 = black</pre> </dd> 
<dt><b>term_enable_colors</b> (<i>bool</i>)</dt> 
<dd>Enable colors (yes/no)?</dd> 
<dt><b>term_use_default_colors</b> (<i>bool</i>)</dt> 
<dd>Use terminal's default colors? I.e. call <a href="/docs/linux/man/3-use_default_colors/">use_default_colors</a>(3).</dd> 
<dt><b>color3</b>, <b>color4</b> (<i>string</i>)</dt> 
<dd>Colors used in uncategorized contexts. Must begin with ^C.</dd> 
<dt><b>gfx_failure</b>, <b>gfx_success</b>, <b>gfx_warning</b> (<i>string</i>)</dt> 
<dd>Used in contexts where to flag failures, successes and warnings respectively.</dd> 
<dt><b>left_bracket</b>, <b>right_bracket</b> (<i>string</i>)</dt> 
<dd>Left and right bracket. Frequently used.</dd> 
<dt><b>logo_color</b> (<i>string</i>)</dt> 
<dd>Swirc ASCII logo color displayed at startup. (Must begin with ^C.)</dd> 
<dt><b>nick_s1</b>, <b>nick_s2</b> (<i>string</i>)</dt> 
<dd>When you or another user types something the nickname will be enclosed by s1 and s2.</dd> 
<dt><b>nicklist_my_nick_color</b>, <b>nicklist_nick_color</b>, <b>nicklist_privilege_color</b>, <b>nicklist_vline_color</b> (<i>int</i>)</dt> 
<dd>Nicklist decoration. All of these settings are of type <i>int</i> (0-99) thus ^C is not needed and should not be used.</dd> 
<dt><b>notice_color1</b>, <b>notice_color2</b> (<i>string</i>)</dt> 
<dd>Notice colors. ^C should be used.</dd> 
<dt><b>notice_lb</b>, <b>notice_rb</b>, <b>notice_sep</b> (<i>string</i>)</dt> 
<dd>Notice left/right bracket and separator</dd> 
<dt><b>notice_inner_b1</b>, <b>notice_inner_b2</b> (<i>string</i>)</dt> 
<dd>Notice inner bracket 1 and 2. (I.e. left and right.)</dd> 
<dt><b>primary_color</b>, <b>secondary_color</b> (<i>string</i>)</dt> 
<dd>Primary and secondary color for the theme. Frequently used. (Begin with ^C.)</dd> 
<dt><b>slogan</b> (<i>string</i>)</dt> 
<dd>Swirc slogan displayed in the statusbar.</dd> 
<dt><b>specifier1</b>, <b>specifier2</b>, <b>specifier3</b> (<i>string</i>)</dt> 
<dd>Specifiers used in various contexts. Number 1 is frequently used.</dd> 
<dt><b>statusbar_bg</b>, <b>statusbar_fg</b> (<i>string</i>)</dt> 
<dd>Statusbar background and foreground. Valid values are <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>.</dd> 
<dt><b>statusbar_leftBracket</b>, <b>statusbar_rightBracket</b>, <b>statusbar_spec</b> (<i>string</i>)</dt> 
<dd>Statusbar left/right bracket and specifier.</dd> 
<dt><b>time_format</b> (<i>string</i>)</dt> 
<dd>Time format passed to <a href="/docs/linux/man/3-strftime/">strftime</a>(3).</dd> 
<dt><b>titlebar_bg</b>, <b>titlebar_fg</b> (<i>string</i>)</dt> 
<dd>Titlebar background and foreground. Valid values are <b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b>.</dd> 
<dt><b>whois_acc</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_away</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_bot</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_cert</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_channels</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_conn</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_host</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_idle</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_ircName</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_ircOp</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_modes</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_server</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_service</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd> 
<dt><b>whois_ssl</b> (<i>string</i>)</dt> <dd style="width: auto;"> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.swirc/default.thm</dt> 
<dd>default theme</dd>
</dl> <h2>SEE ALSO</h2>
<p>swirc(1), swirc.conf(5)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Markus Uhlin &lt;<a href="mailto:markus@nifty-networks.net">markus@nifty-networks.net</a>&gt;</p> <h2>CAVEATS</h2>
<p>If you want to give color to <i>numbers</i> be sure to use <i>two</i> digits for N nor M!</p>

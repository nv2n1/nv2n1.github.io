---
title: "yapet_colors(5)"
name: "yapet_colors"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yapet_colors/"
description: "yapet_colors – format of YAPET color configuration"
---

<p>yapet_colors – format of YAPET color configuration</p> <h2>DESCRIPTION</h2>
<p>The color scheme of YAPET can be customized by setting the <i>colors</i> option in <i>$HOME/.yapet</i>. It has the following syntax:</p>
 <pre>colors=OBJ1:&lt;fg1&gt;&lt;bg1&gt;&lt;attr1&gt;;...;OBJN:&lt;fgN&gt;&lt;bgN&gt;&lt;attrN&gt;</pre> <p><i>OBJN</i></p>
<p>The UI object for which the color is set. See UI Objects for possible values.</p>
<p><i>&lt;fgN&gt;</i></p>
<p>The foreground color of the UI object. See Colors for possible values.</p>
<p><i>&lt;bgN&gt;</i></p>
<p>The background color of the UI object. See Colors for possible values.</p>
<p><i>&lt;attrN&gt;</i></p>
<p>The attribute of the UI object. Attributes are used if the terminal does not support colors. See Attributes for possible values.</p>
<p><b>Table 1. UI Objects</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">UI Object</td> <td style="vertical-align: top;">Abbreviation</td> </tr> <tr> <td style="vertical-align: top;">Default Color</td> <td style="vertical-align: top;">DEF</td> </tr> <tr> <td style="vertical-align: top;">Dialog</td> <td style="vertical-align: top;">DIA</td> </tr> <tr> <td style="vertical-align: top;">Dialog Title</td> <td style="vertical-align: top;">DIT</td> </tr> <tr> <td style="vertical-align: top;">Input Widget w/o focus</td> <td style="vertical-align: top;">IWN</td> </tr> <tr> <td style="vertical-align: top;">Input Widget w/ focus</td> <td style="vertical-align: top;">IWF</td> </tr> <tr> <td style="vertical-align: top;">Hidden text in Input Widget</td> <td style="vertical-align: top;">IWH</td> </tr> <tr> <td style="vertical-align: top;">Button w/o focus</td> <td style="vertical-align: top;">BTN</td> </tr> <tr> <td style="vertical-align: top;">Button w/ focus</td> <td style="vertical-align: top;">BTF</td> </tr> <tr> <td style="vertical-align: top;">List Box</td> <td style="vertical-align: top;">LBX</td> </tr> <tr> <td style="vertical-align: top;">Highlighted line in List Box</td> <td style="vertical-align: top;">LBH</td> </tr> <tr> <td style="vertical-align: top;">Check box group</td> <td style="vertical-align: top;">CBG</td> </tr> <tr> <td style="vertical-align: top;">Title Bar</td> <td style="vertical-align: top;">TLB</td> </tr> <tr> <td style="vertical-align: top;">Status Bar</td> <td style="vertical-align: top;">STB</td> </tr>
</table>

<p><b>Table 2. Colors</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Color</td> <td style="vertical-align: top;">Abbreviation</td> </tr> <tr> <td style="vertical-align: top;">Black</td> <td style="vertical-align: top;">k</td> </tr> <tr> <td style="vertical-align: top;">Red</td> <td style="vertical-align: top;">r</td> </tr> <tr> <td style="vertical-align: top;">Green</td> <td style="vertical-align: top;">g</td> </tr> <tr> <td style="vertical-align: top;">Yellow</td> <td style="vertical-align: top;">y</td> </tr> <tr> <td style="vertical-align: top;">Blue</td> <td style="vertical-align: top;">b</td> </tr> <tr> <td style="vertical-align: top;">Magenta</td> <td style="vertical-align: top;">m</td> </tr> <tr> <td style="vertical-align: top;">Cyan</td> <td style="vertical-align: top;">c</td> </tr> <tr> <td style="vertical-align: top;">White</td> <td style="vertical-align: top;">w</td> </tr>
</table>

<p><b>Table 3. Attributes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Attribute</td> <td style="vertical-align: top;">Abbreviation</td> </tr> <tr> <td style="vertical-align: top;">Normal</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Standout</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Underline</td> <td style="vertical-align: top;">2</td> </tr> <tr> <td style="vertical-align: top;">Reverse</td> <td style="vertical-align: top;">3</td> </tr> <tr> <td style="vertical-align: top;">Blink</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">Dim</td> <td style="vertical-align: top;">5</td> </tr> <tr> <td style="vertical-align: top;">Protected</td> <td style="vertical-align: top;">6</td> </tr> <tr> <td style="vertical-align: top;">Invisible</td> <td style="vertical-align: top;">7</td> </tr>
</table>
 <h2>EXAMPLES</h2> <h3>Default YAPET Colors</h3>
<p>Please note, the line has been wrapped for better readability. Line <br/> breaks are not allowed in <i>colors</i>.</p>
 <pre>colors=DEF:wk0;DIA:wb0;DIT:bw3;IWN:kw3;IWF:kg3;IWH:yy7;
       BTN:wk0;BTF:kg3;LBX:wk0;LBH:kg3;CBG:yc0;TLB:bw0;STB:bw0</pre> <h2>FILES</h2>
<p><i>$HOME/.yapet</i></p>
<p>The per-user configuration file. If existing, options are read from this file but can be overridden by the command line options. Processing of this file can be disabled by invoking <b>yapet</b> with the <b>-i</b> option. Refer to the <b><a href="/docs/linux/man/5-yapet_config/">yapet_config</a></b>(5) for an explanation of the per-user configuration file.</p> <h2>AUTHORS</h2>
<p>Rafael Ostertag <i></i> &lt;rafi@guengel.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yapet/">yapet</a></b>(1), <b><a href="/docs/linux/man/5-yapet_config/">yapet_config</a></b>(5)</p>

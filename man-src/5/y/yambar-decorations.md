---
title: "yambar-decorations(5)"
name: "yambar-decorations"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-decorations/"
description: "yambar-decorations – configuration file"
---

<p>yambar-decorations – configuration file</p> <h2>DESCRIPTION</h2>
<p>Decorations are optional additions to particles, enabling you to e.g. change the background color of the entire particle, draw an underline and so on.</p>
<p>Decorations are applied to the particle's margins as well.</p>
<p>All decorations define their own configuration attributes, and there are no common attributes.</p> <h2>BACKGROUND</h2>
<p>This decoration sets the particles background color.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>color</td> <td>color</td> <td>yes</td> <td>The background color. See <b>yambar</b>(5) for format.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  string:
    deco:
      background:
        color: 00ff00ff</pre> <h2>UNDERLINE</h2>
<p>This decoration renders a line of configurable size and color at the bottom of the particle.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>size</td> <td>int</td> <td>yes</td> <td>The size (height/thickness) of the line, in pixels</td> </tr> <tr> <td>color</td> <td>color</td> <td>yes</td> <td>The color of the line. See <b>yambar</b>(5) for format.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  string:
    deco:
      underline:
        size: 2
        color: ff0000ff</pre> <h2>OVERLINE</h2>
<p>Similar to <i>underline</i>, this decoration renders a line of configurable size and color at the top of the particle.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>size</td> <td>int</td> <td>yes</td> <td>The size (height/thickness) of the line, in pixels</td> </tr> <tr> <td>color</td> <td>color</td> <td>yes</td> <td>The color of the line. See <b>yambar</b>(5) for format.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  string:
    deco:
      overline:
        size: 2
        color: ff0000ff</pre> <h2>BORDER</h2>
<p>This decoration renders a border of configurable size (i.e border width) around the particle.</p> <h3>CONFIGURATION</h3>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>color</td> <td>color</td> <td>yes</td> <td>The color of the line. See <b>yambar</b>(5) for format.</td> </tr> <tr> <td>size</td> <td>int</td> <td>no</td> <td>Border width, in pixels. Defaults to 1px.</td> </tr>
</table>
 <h3>EXAMPLES</h3> <pre>content:
  string:
    deco:
      border:
        size: 2
        color: ff0000ff</pre> <h2>STACK</h2>
<p>This particles combines multiple decorations.</p> <h3>CONFIGURATION</h3>
<p>No configuration attributes available. The <i>stack</i> is just a <b>list</b> of the decorations that should be combined.</p> <h3>EXAMPLES</h3> <pre>content:
  string:
    deco:
      stack:
        - background: ...
        - underline: ...</pre> <h2>SEE ALSO</h2>
<p><b>yambar-particles</b>(5)</p>

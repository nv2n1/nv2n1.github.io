---
title: "smoothstep(3)"
name: "smoothstep"
section: "3"
letter: "s"
url: "/docs/linux/man/3-smoothstep/"
description: "smoothstep – perform Hermite interpolation between two values"
---

<p>smoothstep – perform Hermite interpolation between two values</p> <h2>DECLARATION</h2>
<p><b>genType smoothstep(genType </b><i>edge0</i><b>, genType </b><i>edge1</i><b>, genType </b><i>x</i><b>);</b></p>
<p><b>genType smoothstep(float </b><i>edge0</i><b>, float </b><i>edge1</i><b>, genType </b><i>x</i><b>);</b></p>
<p><b>genDType smoothstep(genDType </b><i>edge0</i><b>, genDType </b><i>edge1</i><b>, genDType </b><i>x</i><b>);</b></p>
<p><b>genDType smoothstep(double </b><i>edge0</i><b>, double </b><i>edge1</i><b>, genDType </b><i>x</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>edge0</i></p>
<p>Specifies the value of the lower edge of the Hermite function.</p>
<p><i>edge1</i></p>
<p>Specifies the value of the upper edge of the Hermite function.</p>
<p><i>x</i></p>
<p>Specifies the source value for interpolation.</p> <h2>DESCRIPTION</h2>
<p><b>smoothstep</b> performs smooth Hermite interpolation between 0 and 1 when <i>edge0</i> &lt; <i>x</i> &lt; <i>edge1</i>. This is useful in cases where a threshold function with a smooth transition is desired. <b>smoothstep</b> is equivalent to:</p>
 <pre>    genType t;  /* Or genDType t; */
    t = clamp((x - edge0) / (edge1 - edge0), 0.0, 1.0);
    return t * t * (3.0 - 2.0 * t);</pre> <p>Results are undefined if <i>edge0</i> ≥ <i>edge1</i>.</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>smoothstep (genType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>smoothstep (genDType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>mix</b>(), <b>step</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

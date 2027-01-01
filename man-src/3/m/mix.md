---
title: "mix(3)"
name: "mix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix/"
description: "mix – linearly interpolate between two values"
---

<p>mix – linearly interpolate between two values</p> <h2>DECLARATION</h2>
<p><b>genType mix(genType </b><i>x</i><b>, genType </b><i>y</i><b>, genType </b><i>a</i><b>);</b></p>
<p><b>genType mix(genType </b><i>x</i><b>, genType </b><i>y</i><b>, float </b><i>a</i><b>);</b></p>
<p><b>genDType mix(genDType </b><i>x</i><b>, genDType </b><i>y</i><b>, genDType </b><i>a</i><b>);</b></p>
<p><b>genDType mix(genDType </b><i>x</i><b>, genDType </b><i>y</i><b>, double </b><i>a</i><b>);</b></p>
<p><b>genType mix(genType </b><i>x</i><b>, genType </b><i>y</i><b>, genBType </b><i>a</i><b>);</b></p>
<p><b>genDType mix(genDType </b><i>x</i><b>, genDType </b><i>y</i><b>, genBType </b><i>a</i><b>);</b></p>
<p><b>genIType mix(genIType </b><i>x</i><b>, genIType </b><i>y</i><b>, genBType </b><i>a</i><b>);</b></p>
<p><b>genUType mix(genUType </b><i>x</i><b>, genUType </b><i>y</i><b>, genBType </b><i>a</i><b>);</b></p>
<p><b>genBType mix(genBType </b><i>x</i><b>, genBType </b><i>y</i><b>, genBType </b><i>a</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>x</i></p>
<p>Specify the start of the range in which to interpolate.</p>
<p><i>y</i></p>
<p>Specify the end of the range in which to interpolate.</p>
<p><i>a</i></p>
<p>Specify the value to use to interpolate between <i>x</i> and <i>y</i>.</p> <h2>DESCRIPTION</h2>
<p><b>mix</b> performs a linear interpolation between <i>x</i> and <i>y</i> using <i>a</i> to weight between them. The return value is computed as $x \times (1 - a) + y \times a$.</p>
<p>The variants of <b>mix</b> where <i>a</i> is <b>genBType</b> select which vector each returned component comes from. For a component of <i>a</i> that is false, the corresponding component of <i>x</i> is returned. For a component of <i>a</i> that is true, the corresponding component of <i>y</i> is returned. Components of <i>x</i> and <i>y</i> that are not selected are allowed to be invalid floating-point values and will have no effect on the results.</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>mix(genType)</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>mix(genDType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>mix(genIType), mix(genUType), mix(genBType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>min</b>(), <b>max</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

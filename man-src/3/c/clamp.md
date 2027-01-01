---
title: "clamp(3)"
name: "clamp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clamp/"
description: "clamp – constrain a value to lie between two further values"
---

<p>clamp – constrain a value to lie between two further values</p> <h2>DECLARATION</h2>
<p><b>genType clamp(genType </b><i>x</i><b>, genType </b><i>minVal</i><b>, genType </b><i>maxVal</i><b>);</b></p>
<p><b>genType clamp(genType </b><i>x</i><b>, float </b><i>minVal</i><b>, float </b><i>maxVal</i><b>);</b></p>
<p><b>genDType clamp(genDType </b><i>x</i><b>, genDType </b><i>minVal</i><b>, genDType </b><i>maxVal</i><b>);</b></p>
<p><b>genDType clamp(genDType </b><i>x</i><b>, double </b><i>minVal</i><b>, double </b><i>maxVal</i><b>);</b></p>
<p><b>genIType clamp(genIType </b><i>x</i><b>, genIType </b><i>minVal</i><b>, genIType </b><i>maxVal</i><b>);</b></p>
<p><b>genIType clamp(genIType </b><i>x</i><b>, int </b><i>minVal</i><b>, int </b><i>maxVal</i><b>);</b></p>
<p><b>genUType clamp(genUType </b><i>x</i><b>, genUType </b><i>minVal</i><b>, genUType </b><i>maxVal</i><b>);</b></p>
<p><b>genUType clamp(genUType </b><i>x</i><b>, uint </b><i>minVal</i><b>, uint </b><i>maxVal</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>x</i></p>
<p>Specify the value to constrain.</p>
<p><i>minVal</i></p>
<p>Specify the lower end of the range into which to constrain <i>x</i>.</p>
<p><i>maxVal</i></p>
<p>Specify the upper end of the range into which to constrain <i>x</i>.</p> <h2>DESCRIPTION</h2>
<p><b>clamp</b> returns the value of <i>x</i> constrained to the range <i>minVal</i> to <i>maxVal</i>. The returned value is computed as <b>min</b>()(<b>max</b>()(<i>x</i>, <i>minVal</i>), <i>maxVal</i>).</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>clamp (genType)</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>clamp (genIType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>clamp (genUType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>clamp (genDType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>min</b>(), <b>max</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

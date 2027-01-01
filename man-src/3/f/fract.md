---
title: "fract(3)"
name: "fract"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fract/"
description: "fract – compute the fractional part of the argument"
---

<p>fract – compute the fractional part of the argument</p> <h2>DECLARATION</h2>
<p><b>genType fract(genType </b><i>x</i><b>);</b></p>
<p><b>genDType fract(genDType </b><i>x</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>x</i></p>
<p>Specify the value to evaluate.</p> <h2>DESCRIPTION</h2>
<p><b>fract</b> returns the fractional part of <i>x</i>. This is calculated as <i>x</i> - <b>floor</b>()(<i>x</i>).</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>fract (genType)</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>fract (genDType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>floor</b>(), <b>round</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

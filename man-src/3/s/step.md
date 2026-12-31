---
title: "step(3)"
name: "step"
section: "3"
letter: "s"
url: "/docs/linux/man/3-step/"
description: "step – generate a step function by comparing two values"
---

<p>step – generate a step function by comparing two values</p> <h2>DECLARATION</h2>
<p><b>genType step(genType </b><i>edge</i><b>, genType </b><i>x</i><b>);</b></p>
<p><b>genType step(float </b><i>edge</i><b>, genType </b><i>x</i><b>);</b></p>
<p><b>genDType step(genDType </b><i>edge</i><b>, genDType </b><i>x</i><b>);</b></p>
<p><b>genDType step(double </b><i>edge</i><b>, genDType </b><i>x</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>edge</i></p>
<p>Specifies the location of the edge of the step function.</p>
<p><i>x</i></p>
<p>Specify the value to be used to generate the step function.</p> <h2>DESCRIPTION</h2>
<p><b>step</b> generates a step function by comparing <i>x</i> to <i>edge</i>.</p>
<p>For element <i>i</i> of the return value, 0.0 is returned if <i>x</i>[<i>i</i>] &lt; <i>edge</i>[<i>i</i>], and 1.0 is returned otherwise.</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>step (genType)</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>step (genDType)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>mix</b>(), <b>smoothstep</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

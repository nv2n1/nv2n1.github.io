---
title: "transpose(3)"
name: "transpose"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transpose/"
description: "transpose – calculate the transpose of a matrix"
---

<p>transpose – calculate the transpose of a matrix</p> <h2>DECLARATION</h2>
<p><b>mat2 transpose(mat2 </b><i>m</i><b>);</b></p>
<p><b>mat3 transpose(mat3 </b><i>m</i><b>);</b></p>
<p><b>mat4 transpose(mat4 </b><i>m</i><b>);</b></p>
<p><b>mat2x3 transpose(mat3x2 </b><i>m</i><b>);</b></p>
<p><b>mat2x4 transpose(mat4x2 </b><i>m</i><b>);</b></p>
<p><b>mat3x2 transpose(mat2x3 </b><i>m</i><b>);</b></p>
<p><b>mat3x4 transpose(mat4x3 </b><i>m</i><b>);</b></p>
<p><b>mat4x2 transpose(mat2x4 </b><i>m</i><b>);</b></p>
<p><b>mat4x3 transpose(mat3x4 </b><i>m</i><b>);</b></p>
<p><b>dmat2 transpose(dmat2 </b><i>m</i><b>);</b></p>
<p><b>dmat3 transpose(dmat3 </b><i>m</i><b>);</b></p>
<p><b>dmat4 transpose(dmat4 </b><i>m</i><b>);</b></p>
<p><b>dmat2x3 transpose(dmat3x2 </b><i>m</i><b>);</b></p>
<p><b>dmat2x4 transpose(dmat4x2 </b><i>m</i><b>);</b></p>
<p><b>dmat3x2 transpose(dmat2x3 </b><i>m</i><b>);</b></p>
<p><b>dmat3x4 transpose(dmat4x3 </b><i>m</i><b>);</b></p>
<p><b>dmat4x2 transpose(dmat2x4 </b><i>m</i><b>);</b></p>
<p><b>dmat4x3 transpose(dmat3x4 </b><i>m</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>m</i></p>
<p>Specifies the matrix of which to take the transpose.</p> <h2>DESCRIPTION</h2>
<p><b>transpose</b> returns the transpose of the matrix <i>m</i>.</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>transpose (float)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr> <tr> <td>transpose (double)</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>determinant</b>(), <b>inverse</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

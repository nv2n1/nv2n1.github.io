---

title: "barrier(3)"
name: "barrier"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barrier/"
description: "barrier – synchronize execution of multiple shader invocations"
---

<p>barrier – synchronize execution of multiple shader invocations</p> <h2>DECLARATION</h2>
<p><b>void barrier(void);</b></p> <h2>DESCRIPTION</h2>
<p><i>Available only in the Tessellation Control and Compute Shaders</i>, <b>barrier</b> provides a partially defined order of execution between shader invocations. For any given static instance of <b>barrier</b>, in a tessellation control shader, all invocations for a single input patch must enter it before any will be allowed to continue beyond it. For any given static instance of <b>barrier</b> in a compute shader, all invocations within a single work group must enter it before any are allowed to continue beyond it. This ensures that values written by one invocation prior to a given static instance of <b>barrier</b> can be safely read by other invocations after their call to the same static instance of <b>barrier</b>. Because invocations may execute in undefined order between these <b>barrier</b> calls, the values of a per-vertex or per-patch output variable, or any shared variable will be undefined in a number of cases.</p>
<p><b>barrier</b> may only be placed inside the function main() of the tessellation control shader, but may be placed anywhere in a compute shader. Calls to <b>barrier</b> may not be placed within any control flow. Barriers are also disallowed after a return statement in the function main().</p> <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>barrier</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">-</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

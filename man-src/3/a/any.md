---
title: "any(3)"
name: "any"
section: "3"
letter: "a"
url: "/docs/linux/man/3-any/"
description: "any – check whether any element of a boolean vector is true"
---

<p>any – check whether any element of a boolean vector is true</p> <h2>DECLARATION</h2>
<p><b>bool any(bvec </b><i>x</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>x</i></p>
<p>Specifies the vector to be tested for truth.</p> <h2>DESCRIPTION</h2>
<p><b>any</b> returns true if any element of <i>x</i> is true and false otherwise. It is functionally equivalent to:</p>
 <pre>    bool any(bvec x) {     // bvec can be bvec2, bvec3 or bvec4
        bool result = false;
        int i;
        for (i = 0; i &lt; x.length(); ++i) {
            result |= x[i];
        }
        return result;
    }</pre>  <h2>VERSION SUPPORT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b></b></td> <td colspan="12" style="text-align: center;"><b></b><b>OpenGL Shading Language Version</b></td> </tr> <tr> <td><b></b><b>Function Name</b></td> <td style="text-align: center;"><b></b><b>1.10</b></td> <td style="text-align: center;"><b></b><b>1.20</b></td> <td style="text-align: center;"><b></b><b>1.30</b></td> <td style="text-align: center;"><b></b><b>1.40</b></td> <td style="text-align: center;"><b></b><b>1.50</b></td> <td style="text-align: center;"><b></b><b>3.30</b></td> <td style="text-align: center;"><b></b><b>4.00</b></td> <td style="text-align: center;"><b></b><b>4.10</b></td> <td style="text-align: center;"><b></b><b>4.20</b></td> <td style="text-align: center;"><b></b><b>4.30</b></td> <td style="text-align: center;"><b></b><b>4.40</b></td> <td style="text-align: center;"><b></b><b>4.50</b></td> </tr> <tr> <td>any</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> <td style="text-align: center;">✔</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>all</b>(), <b>not</b>()</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. <b>http://opencontent.org/openpub/</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2014 Khronos Group</p>

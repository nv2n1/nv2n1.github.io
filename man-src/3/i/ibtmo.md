---
title: "ibtmo(3)"
name: "ibtmo"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibtmo/"
description: "ibtmo – adjust io timeout (board or device)"
---

<p>ibtmo – adjust io timeout (board or device)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibtmo(int ud, int timeout);</code></pre><h2>DESCRIPTION</h2>
<p>ibtmo() sets the timeout for IO operations and ibwait calls performed using the board or device descriptor <i>ud</i>. The actual amount of time before a timeout occurs may be greater than the period specified, but never less. <i>timeout</i> is specified by using one of the following constants:</p>
<p><b>Table 11. Timeout constants</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>timeout</b></td> </tr> <tr> <td>TNONE</td> <td>0</td> <td>Never timeout.</td> </tr> <tr> <td>T10us</td> <td>1</td> <td>10 microseconds</td> </tr> <tr> <td>T30us</td> <td>2</td> <td>30 microseconds</td> </tr> <tr> <td>T100us</td> <td>3</td> <td>100 microseconds</td> </tr> <tr> <td>T300us</td> <td>4</td> <td>300 microseconds</td> </tr> <tr> <td>T1ms</td> <td>5</td> <td>1 millisecond</td> </tr> <tr> <td>T3ms</td> <td>6</td> <td>3 milliseconds</td> </tr> <tr> <td>T10ms</td> <td>7</td> <td>10 milliseconds</td> </tr> <tr> <td>T30ms</td> <td>8</td> <td>30 milliseconds</td> </tr> <tr> <td>T100ms</td> <td>9</td> <td>100 milliseconds</td> </tr> <tr> <td>T300ms</td> <td>10</td> <td>300 milliseconds</td> </tr> <tr> <td>T1s</td> <td>11</td> <td>1 second</td> </tr> <tr> <td>T3s</td> <td>12</td> <td>3 seconds</td> </tr> <tr> <td>T10s</td> <td>13</td> <td>10 seconds</td> </tr> <tr> <td>T30s</td> <td>14</td> <td>30 seconds</td> </tr> <tr> <td>T100s</td> <td>15</td> <td>100 seconds</td> </tr> <tr> <td>T300s</td> <td>16</td> <td>300 seconds</td> </tr> <tr> <td>T1000s</td> <td>17</td> <td>1000 seconds</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The value of <br/> ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>

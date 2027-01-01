---
title: "iblines(3)"
name: "iblines"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iblines/"
description: "iblines – monitor bus lines (board)"
---

<p>iblines – monitor bus lines (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int iblines(int ud, short *line_status);</code></pre><h2>DESCRIPTION</h2>
<p>iblines() is used to obtain the status of the control and handshaking bus lines of the bus. The board used to monitor the bus is specified by the <i>ud</i> argument, and the status of the various bus lines are written to the location specified by <i>line_status</i>.</p>
<p>Some older chips are not capable of reporting the status of the bus lines, so each line has two corresponding bits in <i>line_status</i>. One bit indicates if the board can monitor the line, and the other bit indicates the line's state. The meaning of the <i>line_status</i> bits are as follows:</p>
<p><b>Table 9. line status bits</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>description</b></td> </tr> <tr> <td>ValidDAV</td> <td>0x1</td> <td>The BusDAV bit is valid.</td> </tr> <tr> <td>ValidNDAC</td> <td>0x2</td> <td>The BusNDAC bit is valid.</td> </tr> <tr> <td>ValidNRFD</td> <td>0x4</td> <td>The BusNRFD bit is valid.</td> </tr> <tr> <td>ValidIFC</td> <td>0x8</td> <td>The BusIFC bit is valid.</td> </tr> <tr> <td>ValidREN</td> <td>0x10</td> <td>The BusREN bit is valid.</td> </tr> <tr> <td>ValidSRQ</td> <td>0x20</td> <td>The BusSRQ bit is valid.</td> </tr> <tr> <td>ValidATN</td> <td>0x40</td> <td>The BusATN bit is valid.</td> </tr> <tr> <td>ValidEOI</td> <td>0x80</td> <td>The BusEOI bit is valid.</td> </tr> <tr> <td>BusDAV</td> <td>0x100</td> <td>Set/cleared if the DAV line is asserted/unasserted.</td> </tr> <tr> <td>BusNDAC</td> <td>0x200</td> <td>Set/cleared if the NDAC line is asserted/unasserted.</td> </tr> <tr> <td>BusNRFD</td> <td>0x400</td> <td>Set/cleared if the NRFD line is asserted/unasserted.</td> </tr> <tr> <td>BusIFC</td> <td>0x800</td> <td>Set/cleared if the IFC line is asserted/unasserted.</td> </tr> <tr> <td>BusREN</td> <td>0x1000</td> <td>Set/cleared if the REN line is asserted/unasserted.</td> </tr> <tr> <td>BusSRQ</td> <td>0x2000</td> <td>Set/cleared if the SRQ line is asserted/unasserted.</td> </tr> <tr> <td>BusATN</td> <td>0x4000</td> <td>Set/cleared if the ATN line is asserted/unasserted.</td> </tr> <tr> <td>BusEOI</td> <td>0x8000</td> <td>Set/cleared if the EOI line is asserted/unasserted.</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The value of <br/> ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>

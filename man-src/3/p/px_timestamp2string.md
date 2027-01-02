---
title: "PX_timestamp2string(3)"
name: "px_timestamp2string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_timestamp2string/"
description: "PX_timestamp2string – Convert paradox timestamp into formatted string"
---

<p>PX_timestamp2string – Convert paradox timestamp into formatted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
char * PX_timestamp2string(pxdoc_t *pxdoc, double timestamp, const char *format)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a string representation of a paradox timestamp as specified in the parameter <b>format</b>. The timestamp must be either retrieved with <b>PX_get_data_double(3)</b> after calling <b>PX_get_record(3)</b> or by simply using the double value in the pxval_t struct as returned by <b>PX_retrieve_record(3)</b>. A timestamp contains both time and date information. The format string contains chars which stand for certain values of the date/time. The following table lists all available characters with a meaning. All other characters are being copied unmodified to the output string. If a special character shall not be interpreted it must be preceded with a backslash.</p>
<p><b>Characters and their meaning in date/time format string</b></p>
<table> <tr> <td>Character</td> <td>Meaning </td> </tr> <tr> <td>Y</td> <td>year, numeric, 4 digits </td> </tr> <tr> <td>y</td> <td>year, numeric, 2 digits </td> </tr> <tr> <td>m</td> <td>month, numeric </td> </tr> <tr> <td>n</td> <td>month, numeric, no leading zeroes </td> </tr> <tr> <td>d</td> <td>day of the month, numeric </td> </tr> <tr> <td>j</td> <td>T{ </td> </tr> <tr> <td>day of the month, numeric, no leading zeros </td> </tr> <tr> <td>T} </td> </tr> <tr> <td>H</td> <td>hour, numeric, 24 hour format </td> </tr> <tr> <td>h</td> <td>hour, numeric, 12 hour format </td> </tr> <tr> <td>G</td> <td>T{ </td> </tr> <tr> <td>hour, numeric, 24 hour format, no leading zeroes </td> </tr> <tr> <td>T} </td> </tr> <tr> <td>g</td> <td>T{ </td> </tr> <tr> <td>hour, numeric, 12 hour format, no leading zeroes </td> </tr> <tr> <td>T} </td> </tr> <tr> <td>i</td> <td>minutes, numeric </td> </tr> <tr> <td>s</td> <td>seconds, numeric </td> </tr> <tr> <td>A</td> <td>AM/PM </td> </tr> <tr> <td>a</td> <td>am/pm </td> </tr> <tr> <td>L</td> <td>boolean for leap year </td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>Returns pointer to string on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_time2string(3), PX_date2string(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>

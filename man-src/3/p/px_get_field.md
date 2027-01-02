---
title: "PX_get_field(3)"
name: "px_get_field"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_get_field/"
description: "PX_get_field – Returns single field definition in Paradox file"
---

<p>PX_get_field – Returns single field definition in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxfield_t *PX_get_field(pxdoc_t *pxdoc, int fieldno)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the meta data of the field with the given number in a Paradox file. The first field has number 0, the last one has number_of_fields-1. pxfield_t is defined as</p>

<pre>typedef struct px_field pxfield_t; 
struct px_field { 
char *px_fname; 
char px_ftype; 
int px_flen; 
int px_fdc; 
}; 
 </pre>
<p>The meaning of px_ftype is as following:</p>
<p><b>Values and meaning of px_ftype</b></p>
<table> <tr> <td>Value</td> <td>Meaning </td> </tr> <tr> <td>pxfAlpha</td> <td>T{ </td> </tr> <tr> <td>Character string with a maximum of px_flen charackters. </td> </tr> <tr> <td>T} </td> </tr> <tr> <td>pxfDate</td> <td> </td> </tr> <tr> <td>pxfShort</td> <td>Short integer (16 Bit) </td> </tr> <tr> <td>pxfLong</td> <td>Long integer (32 Bit) </td> </tr> <tr> <td>pxfCurrency</td> <td> </td> </tr> <tr> <td>pxfNumber</td> <td> </td> </tr> <tr> <td>pxfLogical</td> <td> </td> </tr> <tr> <td>pxfMemoBLOb</td> <td> </td> </tr> <tr> <td>pxfBLOb</td> <td> </td> </tr> <tr> <td>pxfFmtMemoBLOb</td> <td> </td> </tr> <tr> <td>pxfOLE</td> <td> </td> </tr> <tr> <td>pxfGraphic</td> <td> </td> </tr> <tr> <td>pxfTime</td> <td> </td> </tr> <tr> <td>pxfTimestamp</td> <td> </td> </tr> <tr> <td>pxfAutoInc</td> <td> </td> </tr> <tr> <td>pxfBCD</td> <td> </td> </tr> <tr> <td>pxfBytes</td> <td>Array of bytes. </td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>Returns pointer to field on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_get_record(3), PX_get_fields(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>

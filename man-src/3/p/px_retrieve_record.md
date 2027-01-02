---
title: "PX_retrieve_record(3)"
name: "px_retrieve_record"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_retrieve_record/"
description: "PX_retrieve_record – Returns record in Paradox file"
---

<p>PX_retrieve_record – Returns record in Paradox file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
pxval_t ** PX_retrieve_record(pxdoc_t *pxdoc, int recno)</code></pre><h2>DESCRIPTION</h2>
<p>Returns the record with the given number in a Paradox file. The first record has number 0, the last one has number_of_records-1.</p>
<p>If you are accessing several records, do it in ascending order, because this is the most efficient way.</p>
<p>The return value is an array of field values. Each value is stored in a structure like the following:</p>

<pre>typedef struct px_val pxval_t; 
struct px_val { 
char isnull; 
int type; 
union { 
long lval; 
double dval; 
struct { 
char *val; 
int len; 
} str; 
} value; 
}; 
 </pre>
<p>The element <b>isnull</b> is set to 1 if the value is NULL otherwise it is set to 0. <b>type</b> 			is the type of the paradox field as defined in <b>paradox.h</b>. A field value can be either a long int, a double or a string, depending on the paradox field type. The paradox field types pxfShort, pxfLong, pxfDate, pxfTime, pxfLogical, and pxfAutoInc are returned as long int values. pxfTimestamp, pxfNumber, and pxfCurrency are returned as double values and all remaining paradox field types are stored as strings with the length in <b>value.len</b>. You can rely on strings being Null terminated. Blobs are stored as string but are not guarented to be Null terminated.</p>
<p>The paradox field types pxfTimestamp, pxfTime, an pxfDate use an uncommon format which can be converted into a string with <b>PX_timestamp2string(3)</b>, <b>PX_time2string(3)</b>, and <b>PX_date2string(3)</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>PX_update_record(3)</b>, <b>PX_timestamp2string(3)</b>, <b>PX_time2string(3)</b>, <b>PX_date2string(3)</b> 		</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>

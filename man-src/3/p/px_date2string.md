---
title: "PX_date2string(3)"
name: "px_date2string"
section: "3"
letter: "p"
url: "/docs/linux/man/3-px_date2string/"
description: "PX_date2string – Convert paradox date into formatted string"
---

<p>PX_date2string – Convert paradox date into formatted string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;paradox.h&gt;
char * PX_date2string(pxdoc_t *pxdoc, long date, const char *format)</code></pre><h2>DESCRIPTION</h2>
<p>Creates a string representation of a paradox date as specified in the parameter <b>format</b>. The date must be either retrieved with <b>PX_get_data_long(3)</b> after calling <b>PX_get_record(3)</b> or by simply using the long value in the pxval_t struct as returned by <b>PX_retrieve_record(3)</b>. The function uses internally the <b>PX_timestamp2string(3)</b> function. The format string may contain all chars as documented with <b>PX_timestamp2string(3)</b>, though only those concerning the date will produce resonable results.</p> <h2>RETURN VALUE</h2>
<p>Returns pointer to string on success and NULL on failure.</p> <h2>SEE ALSO</h2>
<p>PX_timestamp2string(3), PX_time2string(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>

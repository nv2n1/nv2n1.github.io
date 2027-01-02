---
title: "ms_parse_raw(3)"
name: "ms_parse_raw"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_parse_raw/"
description: "msr_parse – Parse, validate and print details of a SEED data record"
---

<p>msr_parse – Parse, validate and print details of a SEED data record</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int  ms_parse_raw ( char *record, int maxreclen,
                    flag details, flag swapflag );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_parse_raw</b> is a simple validating SEED data record header parser. The data in <i>record</i> is assumed to contain a SEED data record with a maximum length of <i>maxreclen</i>. In addition to validating header fields where possible, raw header fields can be printed. This routine is primarily intended for identifying invalid data record headers and printing record header contents.</p>
<p>The <i>details</i> flag is interpreted as follows:</p>
<pre>  0 = only print error messages for invalid header fields
  1 = print basic fields in addition to invalid field errors
  2 = print all fields in addition to invalid field errors</pre>
<p>The <i>swapflag</i> flag is interpreted as follows:</p>
<pre>  1 = swap multibyte quantities
  0 = do no swapping
 -1 = autodetect byte order using year test, swap if needed</pre>
 <h2>RETURN VALUES</h2>
<p><b>ms_parse_raw</b> returns 0 when no errors were detected or a positive count of errors detected.</p>
 <h2>SEE ALSO</h2>
<p><b>msr_parse(3)</b> and <b>ms_detect(3)</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

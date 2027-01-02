---
title: "ms_encodingstr(3)"
name: "ms_encodingstr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_encodingstr/"
description: "ms_lookup – Look up libmseed and Mini-SEED related information"
---

<p>ms_lookup – Look up libmseed and Mini-SEED related information</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
char    *ms_errorstr ( int errorcode );
uint8_t  ms_samplesize ( const char sampletype );
char    *ms_encodingstr ( const char encoding );
char    *ms_blktdesc ( uint16_t blkttype );
uint16_t ms_blktlen ( uint16_t blkttype, const char *blktdata,
                      flag swapflag );</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_errorstr</b> returns a pointer to a string describing the specified libmseed error code. The error codes are defined in libmseed.h and returned by various functions.</p>
<p><b>ms_samplesize</b> returns the sample size based on the specified <i>sampletype</i>. In general libmseed uses the following character sample types:</p>

<pre>&quot;a&quot; = 1 byte (ASCII)
&quot;i&quot; = 4 bytes (integer)
&quot;f&quot; = 4 bytes (float)
&quot;d&quot; = 8 bytes (double)</pre>
<p><b>ms_encoding</b> returns a pointer to a string describing the specified data <i>encoding</i> format. If the encoding format is unknown an appropriate string is return stating just that.</p>
<p><b>ms_blktdesc</b> returns a pointer to a string describing the specified blockette type (<i>blkttype</i>). If the blockette type is unknown NULL is returned.</p>
<p><b>ms_blktlen</b> returns the total length of the specified blockette type (<i>blkttype</i>) in bytes. A pointer to the blockette itself (<i>blkt</i>) should also be provided along with a <i>swapflag</i> that should be set to 1 when the blockette is known to have a different byte order than the host computer. The length returned includes both the blockette &quot;header&quot; (type and next fields) and &quot;body&quot;.</p>
<p>Technically a pointer to blockette and the swapflag only need to be supplied when the blockette type is a variable length blockette and the length is contained within the blockette itself (e.g. blockette type 2000). For blockettes of known fixed length (most of them) the <i>blkt</i> pointer and <i>swapflag</i> are not used.</p>
<p>In the case of blockette type 405 that is variable length and not self describing 0 will be returned. In the case of blockette type 2000 that is variable length and self describing the length will be read from a known offset into the blockette data.</p>

 <h2>RETURN VALUES</h2>
<p><b>ms_errorstr</b> returns a pointer to a static string.</p>
<p><b>ms_samplesize</b> returns the sample size in bytes or 0 for unknown sample type.</p>
<p><b>ms_encoding</b> returns a pointer to a static string.</p>
<p><b>ms_blktdesc</b> returns a pointer to a static string or NULL if the blockette type is unknown.</p>
<p><b>ms_blktlen</b> returns the total length of the specified blockette type or 0 for unknown type.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

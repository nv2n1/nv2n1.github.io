---
title: "ms_splitsrcname(3)"
name: "ms_splitsrcname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_splitsrcname/"
description: "ms_splitsrcname – Split source names into the SEED naming nomenclature."
---

<p>ms_splitsrcname – Split source names into the SEED naming nomenclature.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
char  *ms_splitsrcname ( char *srcname, char *net, char * sta,
                         char * loc, char *chan, char *qual );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ms_splitsrcname</b> routine parses SEED channel naming components from a source name string in the following format:</p>

<pre>&quot;NET_STA_LOC_CHAN[_QUAL]&quot;</pre>
<p>The first four components are required to uniquely identify a SEED channel, generally these are always present in a <i>srcname</i>. The Quality code is normally optional in a source name.</p>
<p>The arguments for the first four components (net, sta, loc &amp; chan) are treated as strings but the quality code (qual) is treated as a pointer to a single character.</p>
<p>Memory for the requested component strings must already be allocated. If a component pointer is NULL it will not be parsed from the string.</p>
<p>Source names in the expected format are created, for example, by the <b>ms_recsrcname(3)</b>, <b>msr_srcname(3) and </b><b>mst_srcname(3)</b><b></b> <b>routines.</b></p>
 <h2>LOCATION IDS AND SPACES</h2>
<p>The source name should never include spaces. The fixed format nature of SEED data records leads to blank or unused location IDs represented by spaces, in a source name such blank location IDs should be collapsed to nothing in the resulting sources names. A blank location ID is parsed from a source name as an empty string (not two spaces).</p>
 <h2>EXAMPLES</h2>
<p>This usage will result in net=&quot;IU&quot;, sta=&quot;ANMO&quot;, loc=&quot;00&quot;, chan=&quot;BHZ&quot; and qual will remain unchanged (because it was not contained in the input srcname):</p>
<pre>ms_splitsrcname(&quot;IU_ANMO_00_BHZ&quot;, net, sta, loc, chan, qual);
</pre>
<p>This usage will limit the parsing to only the network and station components with net=&quot;IU&quot;, sta=&quot;ANMO&quot;:</p>
<pre>ms_splitsrcname(&quot;IU_ANMO_00_BHZ&quot;, net, sta, NULL, NULL, NULL);
</pre>
<p>The following usage illustrates a blank location ID and included quality code:</p>
<pre>ms_splitsrcname(&quot;IU_ANMO__BHZ_Q&quot;, net, sta, loc, chan, qual);
</pre>
<p>The result is:</p>
<pre>net = &quot;IU&quot;
sta = &quot;ANMO&quot;
loc = &quot;&quot;
chan = &quot;BHZ&quot;
qual = 'Q'</pre>
 <h2>RETURN VALUES</h2>
<p>Return 0 on success and -1 on error.</p>
 <h2>SEE ALSO</h2>
<p><b>ms_recsrcname(3)</b>, <b>msr_srcname(3) and </b><b>mst_srcname(3)</b><b>.</b></p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

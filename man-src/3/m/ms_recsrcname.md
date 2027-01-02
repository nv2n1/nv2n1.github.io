---
title: "ms_recsrcname(3)"
name: "ms_recsrcname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_recsrcname/"
description: "ms_srcname – Determine source names using the SEED naming nomenclature."
---

<p>ms_srcname – Determine source names using the SEED naming nomenclature.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
char  *ms_recsrcname ( char *record, char *srcname, flag quality );
char  *msr_srcname ( MSRecord *msr, char *srcname, flag quality );
char  *mst_srcname ( MSTrace *mst, char *srcname, flag quality );</code></pre><h2>DESCRIPTION</h2>
<p>These routines generate a source name using the SEED naming nomenclature in the format: 'NET_STA_LOC_CHAN' and stores it in the buffer provided at <i>srcname</i>. If the <i>quality</i> flag is true the data quality character will be appended to the source name resulting in a format of: 'NET_STA_LOC_CHAN_QUAL'.</p>
<p>The memory pointed to by <i>srcname</i> must have enough room for the resulting string. As of SEED 2.4 this is a maximum of 18 characters including the terminating NULL. The MSRecord and MSTrace structs are capable of producing a source name of 42 characters (including the terminating NULL) and libmseed commonly allocates 50 characters for the <i>srcname</i> buffer.</p>
<p><b>ms_recsrcname</b> generates a source name string for the SEED data record at <i>record</i>. If the <i>quality</i> flag is true the quality character will be appended.</p>
<p><b>msr_srcname</b> generates a source name string for the specified MSRecord struct. If the <i>quality</i> flag is true the quality character will be appended.</p>
<p><b>mst_srcname</b> generates a source name string in for the specified MSTrace struct. If the <i>quality</i> flag is true *and* mst-&gt;dataquality is not zero the quality character will be appended.</p>
 <h2>LOCATION IDS AND SPACES</h2>
<p>The source name produced by these routines never include spaces. The fixed format nature of SEED data records leads to blank or unused location IDs represented by spaces. Such blank location IDs will be collapsed to nothing in the resulting sources names.</p>
 <h2>RETURN VALUES</h2>
<p>The routines return a pointer to the resulting string or NULL on error.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

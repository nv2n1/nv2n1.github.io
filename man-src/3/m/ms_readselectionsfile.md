---
title: "ms_readselectionsfile(3)"
name: "ms_readselectionsfile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_readselectionsfile/"
description: "ms_selection – Routines to manage and use data selection lists."
---

<p>ms_selection – Routines to manage and use data selection lists.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
Selections *ms_matchselect ( Selections *selections, char *srcname,
                             hptime_t starttime, hptime_t endtime,
                             SelectTime **ppselecttime );
Selections *msr_matchselect ( Selections *selections, MSRecord *msr,
                              SelectTime **ppselecttime );
int  ms_addselect ( Selections **ppselections, char *srcname,
                   hptime_t starttime, hptime_t endtime );
int  ms_addselect_comp ( Selections **ppselections, char *net,
                         char *sta, char *loc, char *chan, char *qual,
                         hptime_t starttime, hptime_t endtime );
int  ms_readselectionsfile ( Selections **ppselections, char *filename );
void ms_freeselections ( Selections *selections );
void ms_printselections ( Selections *selections );</code></pre><h2>DESCRIPTION</h2>
<p>These routines serve as a convienence facility for creating a list of data selections and using it to match data. The selection criteria are the <i>srcname</i> and optional start and end times. The <i>srcname</i> components in a selection may contain globbing characters for matching (wildcards, character range, etc.). A <i>srcname</i> is generally composed of network, station, location, channel and optional quality components; normally these are created with <b>msr_srcname(3)</b> and <b>mst_srcname(3)</b>.</p>
<p><b>ms_matchselect</b> checks for an entry in the <b>selections</b> list that matches the supplied <i>srcname</i> and optionally <i>starttime</i> and <i>endtime</i>. The start and/or end times can be set to HTPERROR to mean &quot;any&quot; time. A selection will match the specified time range if there is any overlap in time coverage. If the <i>ppselecttime</i> pointer is not NULL it will be set to the matching SelectTime entry.</p>
<p><b>msr_matchselect</b> is a simple wrapper to call <b>ms_matchselect</b> using the details from a specified MSRecord.</p>
<p><b>ms_addselect</b> adds a selection entry to the <i>selections</i> list based on the rcname<i> and the </i><i>starttime</i><i> and </i><i>endtime</i><i></i> <i>boundaries. The source name components may contain globbing</i> <i>characters for matching including wildcards and character sets, see</i> <i></i><b>SRCNAME MATCHING</b><i> below. Note that the </i><i>ppselections</i><i> is a</i> <i>pointer to a pointer, if the secondary pointer has not been allocated</i> <i>(i.e. the list is empty) the first entry will be created and the</i> <i>primary pointer updated.</i></p>
<p><b>ms_addselect_comp</b> is a wrapper of <b>ms_addselect</b> used to add a selection entry to the <i>selections</i> list. The <i>net</i>, <i>sta</i>, <i>loc</i>, <i>chan</i> and <i>qual</i> source name components are used to create a <i>srcname</i>. The name components may contain globbing characters for matching including wildcards and character sets, see <b>SRCNAME MATCHING</b> below. If a name component is not specified a wildard matching all entries will be substituted, i.e. <i>net</i>==NULL will be interpreted to match all network codes. As a special case a <i>loc</i> value of &quot;--&quot; will be translated to and empty string to match the srcname representation of a blank (space-space) location ID.</p>
<p><b>ms_readselectionsfile</b> reads a file containing a list of selections and adds them to the specified <i>selections</i> list. As with <b>ms_addselect</b> if the selections list is empty it will be created. For more details see the <b>SELECTION FILE</b> section below.</p>
<p><b>ms_freeselections</b> frees all memory associated with <i>selections</i>.</p>
<p><b>ms_printselections</b> prints all of the entries in the <i>selections</i> list using the ms_log() facility.</p>
 <h2>RETURN VALUES</h2>
<p>The <b>ms_matchselect</b> and <b>msr_matchselect</b> routines return a pointer to the matching Selections entry on success and NULL when no match was found. These routines will also set the <i>ppselecttime</i> pointer to the matching SelectTime entry if supplied.</p>
<p><b>ms_addselect</b> and <b>ms_addselect_comp</b> return 0 on success and -1 on error.</p>
<p><b>ms_readselectionsfile</b> returns the number of selections added to the list or -1 on error.</p>
 <h2>SELECTION FILE</h2>
<p>A selection file is used to match input data records based on network, station, location and channel information. Optionally a quality and time range may also be specified for more refined selection. The non-time fields may use the '*' wildcard to match multiple characters and the '?' wildcard to match single characters. Character sets may also be used, for example '[ENZ]' will match either E, N or Z. The '#' character indicates the remaining portion of the line will be ignored.</p>
<p>Example selection file entries (the first four fields are required)</p>
<pre>#net sta  loc  chan  qual  start             end
IU   ANMO *    BH?
II   *    *    *     Q     
IU   COLA 00   LH[ENZ] R
IU   COLA 00   LHZ   *     2008,100,10,00,00 2008,100,10,30,00</pre>
 <h2>SRCNAME MATCHING</h2>
<p>Entries in a Selections list include a &quot;source name&quot; (srcname) string to represent matching parameters for network, station, location, channel and optionally the quality name components. Each name component may contain globbing characters to match more than one unique srcname.</p>

<pre>Valid glob patterns include:
   *       matches zero or more characters
   ?       matches any single character
   [set]   matches any character in the set
   [^set]  matches any character NOT in the set
           where a set is a group of characters or ranges. a range
           is written as two characters separated with a hyphen:
           a-z denotes all characters between a to z inclusive.
   [-set]  set matches a literal hyphen and any character in the set
   []set]  matches a literal close bracket and any character in the set
   char    matches itself except where char is '*' or '?' or '['
   har   matches char, including any pattern character
 examples:
   a*c             ac abc abbc ...
   a?c             acc abc aXc ...
   a[a-z]c         aac abc acc ...
   a[-a-z]c        a-c aac abc ...</pre>
 <h2>EXAMPLE USAGE</h2>
<p>The primary intention of the Selections list facility is to limit data to a specific selection as it's read into a program. This is illustrated below.</p>

<pre>main() {
  MSRecord *msr = NULL;
  Selections *selections = NULL;
  hptime_t starttime;
  hptime_t endtime;
  int retcode;
  ms_addselect (&amp;selections, &quot;IU_*_*_LH?_?&quot;, HPTERROR, HPTERROR);
  starttime = timestr2hptime (&quot;2009/1/15 00:00:00.00&quot;);
  endtime = timestr2hptime (&quot;2009/1/31 23:59:59.99&quot;);
  ms_addselect (&amp;selections, &quot;IU_ANMO_00_LH?_?&quot;, starttime, endtime);
  while ( (retcode = ms_readmsr (&amp;msr, filename, 0, NULL, NULL, 1, 0, verbose)) == MS_NOERROR )
    {
       /* Print details if data record matches selection criteria */
       if ( msr_matchselect (selections, msr, NULL) )
         {
           msr_print (msr, verbose);
         }
    }
  if ( retcode != MS_ENDOFFILE )
    ms_log (2, &quot;Error reading input file %s: %s\n&quot;,
            filename, ms_errorstr(retcode));
  /* Cleanup memory and close file */
  ms_readmsr (&amp;msr, NULL, 0, NULL, NULL, 0, 0, verbose);
} /* End of main() */</pre>
<p>The following two calls are equivalent:</p>
<pre>  ms_addselect (&amp;selections, &quot;IU_ANMO_00_LH?_?&quot;, starttime, endtime);
  ms_addselect_comp (&amp;selections, &quot;IU&quot;, &quot;ANMO&quot;, &quot;00&quot;, &quot;LH?&quot;, &quot;?&quot;, startime, endtime);</pre>
<p>As a further convienence usage of <b>ms_readselectionsfile()</b> would allow the selections to be specified in a simple ASCII file and avoid the need to directly call <b>ms_addselect()</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>msr_srcname(3)</b> and <b>mst_srcname(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

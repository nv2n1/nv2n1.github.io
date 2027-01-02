---
title: "ms_readtracelist_selection(3)"
name: "ms_readtracelist_selection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-ms_readtracelist_selection/"
description: "ms_readmsr – Read Mini-SEED data from files"
---

<p>ms_readmsr – Read Mini-SEED data from files</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmseed.h&gt;
int ms_readmsr ( MSRecord **ppmsr, char *msfile, int reclen,
                 off_t *fpos, int *last, flag skipnotdata,
                 flag dataflag,flag verbose );
int ms_readmsr_r ( MSFileParam **ppmsfp, MSRecord **ppmsr, char *msfile,
                    int reclen, off_t *fpos, int *last,
                    flag skipnotdata, flag dataflag,flag verbose );
int ms_readtraces ( MSTraceGroup **ppmstg, char *msfile, int reclen, 
                    double timetol, double sampratetol,
                    flag dataquality, flag skipnotdata,
                    flag dataflag, flag verbose );
int ms_readtraces_timewin ( MSTraceGroup **ppmstg, char *msfile,
                    int reclen,  double timetol, double sampratetol,
                    hptime_t starttime, hptime_t endtime,
                    flag dataquality, flag skipnotdata,
                    flag dataflag, flag verbose );
int ms_readtraces_selection ( MSTraceGroup **ppmstg, char *msfile,
                    int reclen,  double timetol, double sampratetol,
                    Selections *selections, flag dataquality,
                    flag skipnotdata, flag dataflag, flag verbose );
int ms_readtracelist ( MSTraceList **ppmstl, char *msfile, int reclen,
                       double timetol, double sampratetol,
                       flag dataquality, flag skipnotdata,
                       flag dataflag, flag verbose );
int ms_readtracelist_timewin ( MSTraceList **ppmstl, char *msfile,
                       int reclen, double timetol, double sampratetol,
                       hptime_t starttime, hptime_t endtime,
                       flag dataquality, flag skipnotdata,
                       flag dataflag, flag verbose );
int ms_readtracelist_selection ( MSTraceList **ppmstl, char *msfile,
                       int reclen, double timetol, double sampratetol,
                       Selections *selections, flag dataquality,
                       flag skipnotdata, flag dataflag, flag verbose );</code></pre><h2>DESCRIPTION</h2>
<p>Both <b>ms_readmsr</b> and <b>ms_readmsr_r</b> will open and read, with subsequent calls, all Mini-SEED records from a specified file. Standard input will be opened if <i>msfile</i> is &quot;-&quot; (dash). As each record is read it is unpacked using <b>msr_unpack(3)</b>. If the MSRecord struct at <i>*ppmsr</i> has not been initialized it must be set to NULL and it will be initialize it automatically.</p>
<p>The <b>ms_readmsr</b> version is not thread safe. The reentrant <b>ms_readmsr_r</b> version is thread safe and can be used to read more than one file in parallel. <b>ms_readmsr_r</b> stores all static file reading parameters in a MSFileParam struct. A pointer to this struct must be supplied by the caller (<i>ppmsfp</i>), memory will be allocated on the initial call if the pointer is NULL.</p>
<p>If <i>reclen</i> is 0 or negative the length of every record is automatically detected. For auto length detection records are first searched for a Blockette 1000 and if none is found a search is conducted for the next valid record header (the existence of the next record or end-of-file implying the length of the current record).</p>
<p>If the <i>fpos</i> pointer is not NULL the value will be set to the file position (offset from the beginning in bytes) from where the returned record was read. As a special case, if <i>fpos</i> is not NULL and the value it points to is less than zero it will be interpreted as the (positive) offset in the file at which to begin reading data; this feature does not work with packed files.</p>
<p>If the <i>last</i> pointer is not NULL the value will be set to 1 when the record at the end of the file is being returned, otherwise it will be 0. This indicator will not be set when the last valid record in the file is followed by padding.</p>
<p>If the <i>skipnotdata</i> flag is true (not 0) any data chunks read that do not have valid data record indicators (i.e. D, R, or Q) will be skipped.</p>
<p>The <i>dataflag</i> argument is passed directly to <b>msr_unpack(3)</b> and controls whether data samples are unpacked.</p>
<p>After reading all the input records the controlling program should call it one last time with <i>msfile</i> set to NULL. This will close the file and cleanup allocated memory.</p>
<p>If <b>ms_readmsr</b> or <b>ms_readmsr_r</b> are called with a different file than the one they currently have open they will close the currently open file, open the new file and print an error message. Properly coded applications should reset the function when the end of file has been reached as described above and not rely on this behavior.</p>
<p>The <b>ms_readtraces</b> and <b>ms_readtracelist</b> routines read all Mini-SEED records from a file using <b>ms_readmsr_r</b> and adds each one to either a MSTraceGroup or MSTraceList using <b>mst_addmsrtogroup(3)</b> and <b>mstl_addmsr(3)</b> respectively. The <i>msfile</i>, <i>reclen</i>, <i>skipnotdata</i> and <i>dataflag</i> arguments are passed directly to <b>ms_readmsr_r</b>. The <i>timetol</i>, <i>sampratetol</i> and <i>dataquality</i> arguments are passed directly to <b>mst_addmsrtogroup(3)</b> or <b>mstl_addmsr(3)</b>. If the pointer to the MSTraceGroup or MSTraceList struct has not been initialized it must be set to NULL and it will be initialize automatically. The MSTraceGroup or MSTraceList structures may already contain entries and will be added to by these routines. These routines are thread safe.</p>
<p>The <b>ms_readtraces_timewin</b> and <b>ms_readtracelist_timewin</b> routines perform the same function as <b>ms_readtraces</b> and <b>ms_readtracelist</b> but will limit the data to records containing samples between the specified <i>starttime</i> and <i>endtime</i>.</p>
<p>The <b>ms_readtraces_selection</b> and <b>ms_readtracelist_selection</b> routines perform the same function as <b>ms_readtraces</b> and <b>ms_readtracelist</b> but will limit the data to records that match the specified <i>selections</i>. Selections include criteria for source name and time window parameters, see <b>ms_selection(3)</b> for more information.</p>
 <h2>RETURN VALUES</h2>
<p>On the successful read and parsing of a record <b>ms_readmsr</b> and <b>ms_readmsr_r</b> return MS_NOERROR and populate the MSRecord struct at <i>*ppmsr</i>. Upon reaching the end of the input file these routines return MS_ENDOFFILE. On error these routines return a libmseed error code (defined in libmseed.h)</p>
<p>On the successful read and parsing of a file <b>ms_readtraces</b> and <b>ms_readtracelist</b> return MS_NOERROR and populate the MSTraceGroup or MSTraceList struct. On error these routines return a libmseed error code (defined in libmseed.h)</p>
 <h2>PACKED FILES</h2>
<p><b>ms_readmsr</b>, <b>ms_readtraces</b> and <b>ms_readtracelist</b> will read packed Mini-SEED files. Packed Mini-SEED is the indexed archive format used internally at the IRIS Data Management Center and probably not used anywhere else.</p>
 <h2>EXAMPLE</h2>
<p>Skeleton code for reading a file with <b>ms_readmsr(3)</b>:</p>

<pre>main() {
  MSRecord *msr = NULL;
  int retcode;
  while ( (retcode = ms_readmsr (&amp;msr, filename, 0, NULL, NULL, 1, 0, verbose)) == MS_NOERROR )
    {
       /* Do something with the record here, e.g. print */
       msr_print (msr, verbose);
    }
  if ( retcode != MS_ENDOFFILE )
    ms_log (2, &quot;Error reading input file %s: %s\n&quot;, filename, ms_errorstr(retcode));
  /* Cleanup memory and close file */
  ms_readmsr (&amp;msr, NULL, 0, NULL, NULL, 0, 0, verbose);
}
For reading a file with the thread safe <b>ms_readmsr_r(3)</b>:
main() {
  MSRecord *msr = NULL;
  MSFileParam *msfp = NULL;
  int retcode;
  while ( (retcode = ms_readmsr_r (&amp;msfp, &amp;msr, filename, 0, NULL, NULL, 1, 0, verbose)) == MS_NOERROR )
    {
       /* Do something with the record here, e.g. print */
       msr_print (msr, verbose);
    }
  if ( retcode != MS_ENDOFFILE )
    ms_log (2, &quot;Error reading input file %s: %s\n&quot;, filename, ms_errorstr(retcode));
  /* Cleanup memory and close file */
  ms_readmsr_r (&amp;msfp, &amp;msr, NULL, 0, NULL, NULL, 0, 0, verbose);
}
</pre><p>For reading a file with <b>ms_readtraces(3)</b>:</p><pre>main() {
  MSTraceList *mstl = NULL;
  int retcode;
  retcode = ms_readtracelist (&amp;mstl, filename, 0, -1.0, -1.0, 0, 1, 0, verbose);
  if ( retcode != MS_NOERROR )
    ms_log (2, &quot;Error reading input file %s: %s\n&quot;, filename, ms_errorstr(retcode));
  retcode = ms_readtracelist (&amp;mstl, filename2, 0, -1.0, -1.0, 0, 1, 0, verbose);
  if ( retcode != MS_NOERROR )
    ms_log (2, &quot;Error reading input file %s: %s\n&quot;, filename2, ms_errorstr(retcode));
  if ( ! mstl )
    {
      ms_log (2, &quot;Error reading file\n&quot;);
      return -1;
    }
  /* Do something with the traces here, e.g. print */
  mstl_printtracelist (mstl, 0, verbose, 0);
  mstl_free (&amp;mstl);
}</pre>
 <h2>SEE ALSO</h2>
<p><b>ms_intro(3)</b>, <b>msr_unpack(3)</b>, <b>mst_addmsrtogroup(3)</b>, <b>mstl_addmsr(3)</b>, <b>ms_log(3)</b> and <b>ms_errorstr(3)</b>.</p>
 <h2>AUTHOR</h2>
<pre>Chad Trabant
IRIS Data Management Center</pre>

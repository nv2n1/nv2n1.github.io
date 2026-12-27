---
title: "PAPI_hl_region_end(3)"
name: "papi_hl_region_end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_hl_region_end/"
description: "PAPI_hl_region_end – Read performance events at the end of a region and store the difference to the corresponding beginning of the region."
---

<p>PAPI_hl_region_end – Read performance events at the end of a region and store the difference to the corresponding beginning of the region.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_hl_region_end( const char* region );</p>
<p><b>Parameters</b></p>
<p><i>region</i> -- a unique region name corresponding to <b>PAPI_hl_region_begin</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_ENOTRUN</i> -- EventSet is currently not running or could not determined.
<br/>
<i>PAPI_ESYS</i> -- A system or C library call failed inside PAPI, see the errno variable.
<br/>
<i>PAPI_EMISC</i> -- PAPI has been deactivated due to previous errors.
<br/>
<i>PAPI_ENOMEM</i> -- Insufficient memory.</p>
<p><b>PAPI_hl_region_end</b> reads performance events at the end of a region and stores the difference to the corresponding beginning of the region.</p>
<p>Assumes that <b>PAPI_hl_region_begin</b> was called before.</p>
<p>Note that <b>PAPI_hl_region_end</b> does not stop counting the performance events. Counting continues until the application terminates. Therefore, the programmer can also create nested regions if required. To stop a running high-level event set, the programmer must call PAPI_hl_stop(). It should also be noted, that a marked region is thread-local and therefore has to be in the same thread.</p>
<p>An output of the measured events is created automatically after the application exits. In the case of a serial, or a thread-parallel application there is only one output file. MPI applications would be saved in multiple files, one per MPI rank. The output is generated in the current directory by default. However, it is recommended to specify an output directory for larger measurements, especially for MPI applications via the environment variable PAPI_OUTPUT_DIRECTORY. In the case where measurements are performed, while there are old measurements in the same directory, PAPI will not overwrite or delete the old measurement directories. Instead, timestamps are added to the old directories.</p>
<p>For more convenience, the output can also be printed to stdout by setting PAPI_REPORT=1. This is not recommended for MPI applications as each MPI rank tries to print the output concurrently.</p>
<p>The generated measurement output can also be converted in a better readable output. The python script papi_hl_output_writer.py enhances the output by creating some derived metrics, like IPC, MFlops/s, and MFlips/s as well as real and processor time in case the corresponding PAPI events have been recorded. The python script can also summarize performance events over all threads and MPI ranks when using the option 'accumulate' as seen below.</p>
<p><b>Example:</b></p>  
<pre>int retval;
retval = PAPI_hl_region_begin(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);
 //Do some computation here
retval = PAPI_hl_region_end(&quot;computation&quot;);
if ( retval != PAPI_OK )
    handle_error(1);</pre>

<pre>python papi_hl_output_writer.py --type=accumulate
{
   &quot;computation&quot;: {
      &quot;Region count&quot;: 1,
      &quot;Real time in s&quot;: 0.97 ,
      &quot;CPU time in s&quot;: 0.98 ,
      &quot;IPC&quot;: 1.41 ,
      &quot;MFLIPS /s&quot;: 386.28 ,
      &quot;MFLOPS /s&quot;: 386.28 ,
      &quot;Number of ranks &quot;: 1,
      &quot;Number of threads &quot;: 1,
      &quot;Number of processes &quot;: 1
   }
}</pre>
<p><b>See also</b></p>
<p><b>PAPI_hl_region_begin</b></p><p><b>PAPI_hl_read</b></p>
<p><b>PAPI_hl_stop</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

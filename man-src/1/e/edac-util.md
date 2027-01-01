---

title: "edac-util(1)"
name: "edac-util"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edac-util/"
description: "edac-util – EDAC error reporting utility."
---

<p>edac-util – EDAC error reporting utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>edac-util [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>edac-util</b> program reads information from EDAC (Error Detection and Correction) drivers in the kernel, using files exported by these drivers in sysfs. With no options, <b>edac-util</b> will report any uncorrected error (UE) or corrected error (CE) information recorded by EDAC, along with any DIMM label information registered with EDAC.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a summary of the command-line options.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode. For some reports, <b>edac-util</b> will report corrected and uncorrected error counts for all MC, csrow, and channel combinations, even if the current count of errors is zero. The <i>--quiet</i> flag will suppress the display of any locations with zero errors, thus creating a more terse report. No output will be generated if there are zero total errors currently recorded by EDAC. Additionally, the use of <i>--quiet</i> will suppress all informational and debug messages, displaying only fatal errors.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase verbosity. Multiple <i>-v</i>´s may be used.</dd> 
<dt><b>-s, --status</b></dt> 
<dd>Displays the current status of EDAC drivers. <b>edac-util</b> will report whether it detects that EDAC drivers are loaded, and the number of memory controllers (MCs) found in sysfs. In verbose mode, the MC id and name of each controller will also be printed.</dd> 
<dt><b>-r, --report=</b><i>report,...</i></dt> 
<dd>Specify the report to generate. Currently, the available reports are <i>default</i>, <i>simple</i>, <i>full</i>, <i>ue</i>, and <i>ce</i>. These reports are detailed in the <b>EDAC REPORTS</b> section below. More than one report may be specified in a comma-separated list.  </dd>
</dl> <h2>EDAC REPORTS</h2>
<dl> 
<dt><b>default</b></dt> 
<dd>The <i>default</i> <b>edac-util</b> report is generated when the program is run without any options. If there are no errors logged by EDAC, this report will display &quot;No errors to report.&quot; to stdout. Otherwise, error counts for each MC, csrow, channel combination with attributed errors are displayed, along with corresponding DIMM labels, if these labels have been registered in sysfs. <p>The default report will also display any errors that do not have any DIMM information. These errors occur when errors are reported in the memory controller overflow register, indicating that more than one error occurred during a given EDAC poll cycle. It is usually obvious from which DIMM locations these errors were generated.</p> </dd> 
<dt><b>simple</b></dt> 
<dd>The <i>simple</i> report reports total corrected and uncorrected errors for each MC detected on the system. It also displays a tally of total errors. With the <i>--quiet</i> option, only non-zero error counts are displayed.</dd> 
<dt><b>full</b></dt> 
<dd>The <i>full</i> report generates a line of output for every MC, csrow, channel combination found in EDAC sysfs. This includes counts of errors with no information (&quot;noinfo&quot; errors). Output is of the form: <pre>MC:(csrow|noinfo):(label|all):(UE|CE):count 
    </pre> With the <i>--quiet</i> option, only non-zero error counts will be displayed.</dd> 
<dt><b>ue</b></dt> 
<dd>This report simply displays the total number of Uncorrected Errors (UEs) detected on the system. With the <i>--quiet</i> option, output will be suppressed unless there are 1 or more errors to report.</dd> 
<dt><b>ce</b></dt> 
<dd>This report simply displays the total number of Corrected Errors (CEs) detected on the system. With the <i>--quiet</i> option, output will be suppressed unless there are 1 or more errors to report.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-edac/">edac</a></b>(3), <b><a href="/docs/linux/man/8-edac-ctl/">edac-ctl</a></b>(8)</p>

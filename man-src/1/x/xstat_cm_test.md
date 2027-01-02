---
title: "xstat_cm_test(1)"
name: "xstat_cm_test"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xstat_cm_test/"
description: "xstat_cm_test – Displays data collections from the Cache Manager"
---

<p>xstat_cm_test – Displays data collections from the Cache Manager</p> <h2>SYNOPSIS</h2>
<p>xstat_cm_test [initcmd] -cmname &lt;cache manager name(s) to monitor&gt;+ -collID &lt;collection(s) to fetch&gt;+ [-onceonly] [-frequency &lt;poll frequency, in seconds&gt;] [-period &lt;data collection time, in minutes&gt;] [-debug] [-version] [-help]</p><p>xstat_cm_test [i] -cm &lt;cache manager name(s) to monitor&gt;+ -co &lt;collection(s) to fetch&gt;+ [-o] [-f &lt;poll frequency, in seconds&gt;] [-p &lt;data collection time, in minutes&gt;] [-d] [-version] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>xstat_cm_test</b> command tests the routines in the <i>libxstat_cm.a</i> library and displays the data collections associated with the Cache Manager. The command executes in the foreground.</p>
<p>The command produces a large volume of output; to save it for later analysis, direct it to a file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>initcmd</i></dt> 
<dd>Accommodates the command's use of the AFS command parser, and is optional.</dd> 
<dt><b>-cmname</b> &lt;<i>cache manager name to monitor</i>&gt;+</dt> 
<dd>Specifies the fully qualified hostname of each client machine for which to monitor the Cache Manager.</dd> 
<dt><b>-collID</b> &lt;<i>collection to fetch</i>&gt;+</dt> 
<dd>Specifies each data collection to return, which defines the type and amount of data the command interpreter gathers about the Cache Manager. Data is returned in a predefined data structure. <p>There are three acceptable values:</p> </dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Provides profiling information about the numbers of times different internal Cache Manager routines were called since the Cache Manager started.</dd> 
<dt>1</dt> 
<dd>Reports various internal performance statistics related to the Cache Manager (for example, statistics about how effectively the cache is being used and the quantity of intracell and intercell data access).</dd> 
<dt>2</dt> 
<dd>Reports all of the internal performance statistics provided by the 1 setting, plus some additional, detailed performance figures (for example, statistics about the number of RPCs sent by the Cache Manager and how long they take to complete, and statistics regarding authentication, access, and PAG information associated with data access).</dd>
</dl> 
<dl> 
<dt><b>-onceonly</b></dt> 
<dd>Gathers statistics just one time. Omit this flag to have the command continue to probe the Cache Manager for statistics at the frequency specified by the <b>-frequency</b> argument; in this case press Ctrl-C to stop the probes.</dd> 
<dt><b>-frequency</b> &lt;<i>poll frequency</i>&gt;</dt> 
<dd>Sets the frequency in seconds at which the program initiates probes to the Cache Manager. The default is 30 seconds.</dd> 
<dt><b>-period</b> &lt;<i>data collection time</i>&gt;</dt> 
<dd>Sets the number of minutes the program runs; at the end of this period of time, the program exits. The default is 10 minutes.</dd> 
<dt><b>-debug</b></dt> 
<dd>Displays a trace on the standard output stream as the command runs.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program version and then exits. All other valid options are ignored.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xstat_fs_test</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

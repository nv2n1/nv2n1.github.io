---
title: "tcl_querytimeproc(3)"
name: "tcl_querytimeproc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_querytimeproc/"
description: "Tcl_GetTime, Tcl_SetTimeProc, Tcl_QueryTimeProc – get date and time"
---

<p>Tcl_GetTime, Tcl_SetTimeProc, Tcl_QueryTimeProc – get date and time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_GetTime(timePtr)
Tcl_SetTimeProc(getProc, scaleProc, clientData)
Tcl_QueryTimeProc(getProcPtr, scaleProcPtr, clientDataPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Time <i>*timePtr</i> (out)</dt> 
<dd>Points to memory in which to store the date and time information.</dd> 
<dt>Tcl_GetTimeProc <i>getProc</i> (in)</dt> 
<dd>Pointer to handler function replacing <b>Tcl_GetTime</b>'s access to the OS.</dd> 
<dt>Tcl_ScaleTimeProc <i>scaleProc</i> (in)</dt> 
<dd>Pointer to handler function for the conversion of time delays in the virtual domain to real-time.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Value passed through to the two handler functions.</dd> 
<dt>Tcl_GetTimeProc <i>*getProcPtr</i> (out)</dt> 
<dd>Pointer to place the currently registered get handler function into.</dd> 
<dt>Tcl_ScaleTimeProc <i>*scaleProcPtr</i> (out)</dt> 
<dd>Pointer to place the currently registered scale handler function into.</dd> 
<dt>ClientData <i>*clientDataPtr</i> (out)</dt> 
<dd>Pointer to place the currently registered pass-through value into.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tcl_GetTime</b> function retrieves the current time as a <i>Tcl_Time</i> structure in memory the caller provides. This structure has the following definition:</p>
 <pre>typedef struct Tcl_Time {
    long <i>sec</i>;
    long <i>usec</i>;
} <b>Tcl_Time</b>;</pre> <p>On return, the <i>sec</i> member of the structure is filled in with the number of seconds that have elapsed since the <i>epoch:</i> the epoch is the point in time of 00:00 UTC, 1 January 1970. This number does <i>not</i> count leap seconds - an interval of one day advances it by 86400 seconds regardless of whether a leap second has been inserted.</p>
<p>The <i>usec</i> member of the structure is filled in with the number of microseconds that have elapsed since the start of the second designated by <i>sec</i>. The Tcl library makes every effort to keep this number as precise as possible, subject to the limitations of the computer system. On multiprocessor variants of Windows, this number may be limited to the 10- or 20-ms granularity of the system clock. (On single-processor Windows systems, the <i>usec</i> field is derived from a performance counter and is highly precise.)</p> <h3>VIRTUALIZED TIME</h3>
<p>The <b>Tcl_SetTimeProc</b> function registers two related handler functions with the core. The first handler function is a replacement for <b>Tcl_GetTime</b>, or rather the OS access made by <b>Tcl_GetTime</b>. The other handler function is used by the Tcl notifier to convert wait/block times from the virtual domain into real time.</p>
<p>The <b>Tcl_QueryTimeProc</b> function returns the currently registered handler functions. If no external handlers were set then this will return the standard handlers accessing and processing the native time of the OS. The arguments to the function are allowed to be NULL; and any argument which is NULL is ignored and not set.</p>
<p>The signatures of the handler functions are as follows:</p>
 <pre>typedef void <b>Tcl_GetTimeProc</b>(
        Tcl_Time *<i>timebuf</i>,
        ClientData <i>clientData</i>);
typedef void <b>Tcl_ScaleTimeProc</b>(
        Tcl_Time *<i>timebuf</i>,
        ClientData <i>clientData</i>);</pre> <p>The <i>timebuf</i> fields contain the time to manipulate, and the <i>clientData</i> fields contain a pointer supplied at the time the handler functions were registered.</p>
<p>Any handler pair specified has to return data which is consistent between them. In other words, setting one handler of the pair to something assuming a 10-times slowdown, and the other handler of the pair to something assuming a two-times slowdown is wrong and not allowed.</p>
<p>The set handler functions are allowed to run the delivered time backwards, however this should be avoided. We have to allow it as the native time can run backwards as the user can fiddle with the system time one way or other. Note that the insertion of the hooks will not change the behavior of the Tcl core with regard to this situation, i.e. the existing behavior is retained.</p> <h2>SEE ALSO</h2>
<p>clock(3tcl)</p> <h2>KEYWORDS</h2>
<p>date, time</p>

---

title: "renice(1)"
name: "renice"
section: "1"
letter: "r"
url: "/docs/linux/man/1-renice/"
description: "renice – set nice values of running processes"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>renice – set nice values of running processes</p> <h2>SYNOPSIS</h2>
<pre><code>renice [-g|-p|-u] -n increment ID...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>renice</i> utility shall request that the nice values (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.244</i>, <i>Nice Value</i>) of one or more running processes be changed. By default, the applicable processes are specified by their process IDs. When a process group is specified (see <b>-g</b>), the request shall apply to all processes in the process group.</p>
<p>The nice value shall be bounded in an implementation-defined manner. If the requested <i>increment</i> would raise or lower the nice value of the executed utility beyond implementation-defined limits, then the limit whose value was exceeded shall be used.</p>
<p>When a user is <i>renice</i>d, the request applies to all processes whose saved set-user-ID matches the user ID corresponding to the user.</p>
<p>Regardless of which options are supplied or any other factor, <i>renice</i> shall not alter the nice values of any process unless the user requesting such a change has appropriate privileges to do so for the specified process. If the user lacks appropriate privileges to perform the requested action, the utility shall return an error status.</p>
<p>The saved set-user-ID of the user's process shall be checked instead of its effective user ID when <i>renice</i> attempts to determine the user ID of the process in order to determine whether the user has appropriate privileges.</p> <h2>OPTIONS</h2>
<p>The <i>renice</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>, except for Guideline 9.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-g</b></dt> 
<dd>Interpret the following operands as unsigned decimal integer process group IDs.</dd> 
<dt><b>-n </b><i>increment</i></dt> 
<dd>Specify how the nice value of the specified process or processes is to be adjusted. The <i>increment</i> option-argument is a positive or negative decimal integer that shall be used to modify the nice value of the specified process or processes.</dd>
</dl> <p>Positive <i>increment</i> values shall cause a lower nice value. Negative <i>increment</i> values may require appropriate privileges and shall cause a higher nice value.</p> <dl> 
<dt><b>-p</b></dt> 
<dd>Interpret the following operands as unsigned decimal integer process IDs. The <b>-p</b> option is the default if no options are specified.</dd> 
<dt><b>-u</b></dt> 
<dd>Interpret the following operands as users. If a user exists with a user name equal to the operand, then the user ID of that user is used in further processing. Otherwise, if the operand represents an unsigned decimal integer, it shall be used as the numeric user ID of the user.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands shall be supported:</p>
<dl> 
<dt><i>ID</i></dt> 
<dd>A process ID, process group ID, or user name/user ID, depending on the option selected.</dd>
</dl> <h2>STDIN</h2>
<p>Not used.</p> <h2>INPUT FILES</h2>
<p>None.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>renice</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>Not used.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Adjust the nice value so that process IDs 987 and 32 would have a lower nice value:</dd>
</dl>  <pre>renice -n 5 -p 987 32</pre> <dl> 
<dt> 2.</dt> 
<dd>Adjust the nice value so that group IDs 324 and 76 would have a higher nice value, if the user has appropriate privileges to do so:</dd>
</dl>  <pre>renice -n -4 -g 324 76</pre> <dl> 
<dt> 3.</dt> 
<dd>Adjust the nice value so that numeric user ID 8 and user <b>sas</b> would have a lower nice value:</dd>
</dl>  <pre>renice -n 4 -u 8 sas</pre> <p>Useful nice value increments on historical systems include 19 or 20 (the affected processes run only when nothing else in the system attempts to run) and any negative number (to make processes run faster).</p> <h2>RATIONALE</h2>
<p>The <i>gid</i>, <i>pid</i>, and <i>user</i> specifications do not fit either the definition of operand or option-argument. However, for clarity, they have been included in the OPTIONS section, rather than the OPERANDS section.</p>
<p>The definition of nice value is not intended to suggest that all processes in a system have priorities that are comparable. Scheduling policy extensions such as the realtime priorities in the System Interfaces volume of POSIX.1‐2017 make the notion of a single underlying priority for all scheduling policies problematic. Some implementations may implement the <i>nice</i>-related features to affect all processes on the system, others to affect just the general time-sharing activities implied by this volume of POSIX.1‐2017, and others may have no effect at all. Because of the use of ``implementation-defined'' in <i>nice</i> and <i>renice</i>, a wide range of implementation strategies are possible.</p>
<p>Originally, this utility was written in the historical manner, using the term ``nice value''. This was always a point of concern with users because it was never intuitively obvious what this meant. With a newer version of <i>renice</i>, which used the term ``system scheduling priority'', it was hoped that novice users could better understand what this utility was meant to do. Also, it would be easier to document what the utility was meant to do. Unfortunately, the addition of the POSIX realtime scheduling capabilities introduced the concepts of process and thread scheduling priorities that were totally unaffected by the <i>nice</i>/<i>renice</i> utilities or the <i>nice</i>()/<i>setpriority</i>() functions. Continuing to use the term ``system scheduling priority'' would have incorrectly suggested that these utilities and functions were indeed affecting these realtime priorities. It was decided to revert to the historical term ``nice value'' to reference this unrelated process attribute.</p>
<p>Although this utility has use by system administrators (and in fact appears in the system administration portion of the BSD documentation), the standard developers considered that it was very useful for individual end users to control their own processes.</p>
<p>Earlier versions of this standard allowed the following forms in the SYNOPSIS:</p>
 <pre>renice <i>nice_value</i><b>[</b>-p<b>] </b><i>pid</i>...<b>[</b>-g <i>gid</i>...<b>][</b>-p <i>pid</i>...<b>][</b>-u <i>user</i>...<b>]</b>
renice <i>nice_value -g </i><i>gid</i>...<b>[</b>-g <i>gid</i>...<b>]</b>-p <i>pid</i>...<b>][</b>-u <i>user</i>...<b>]</b>
renice <i>nice_value -u </i><i>user</i>...<b>[</b>-g <i>gid</i>...<b>]</b>-p <i>pid</i>...<b>][</b>-u <i>user</i>...<b>]</b></pre> <p>These forms are no longer specified by POSIX.1‐2008 but may be present in some implementations.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>nice</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.244</i>, <i>Nice Value</i>, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

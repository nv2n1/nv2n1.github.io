---

title: "lp(1)"
name: "lp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp/"
description: "lp – send files to a printer"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>lp – send files to a printer</p> <h2>SYNOPSIS</h2>
<pre><code>lp [-c] [-d dest] [-n copies] [-msw] [-o option]... [-t title] [file...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>lp</i> utility shall copy the input files to an output destination in an unspecified manner. The default output destination should be to a hardcopy device, such as a printer or microfilm recorder, that produces non-volatile, human-readable documents. If such a device is not available to the application, or if the system provides no such device, the <i>lp</i> utility shall exit with a non-zero exit status.</p>
<p>The actual writing to the output device may occur some time after the <i>lp</i> utility successfully exits. During the portion of the writing that corresponds to each input file, the implementation shall guarantee exclusive access to the device.</p>
<p>The <i>lp</i> utility shall associate a unique <i>request ID</i> with each request.</p>
<p>Normally, a banner page is produced to separate and identify each print job. This page may be suppressed by implementation-defined conditions, such as an operator command or one of the <b>-o</b> <i>option</i> values.</p> <h2>OPTIONS</h2>
<p>The <i>lp</i> utility shall conform to the Base Definitions volume of POSIX.1‐2017, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i>.</p>
<p>The following options shall be supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Exit only after further access to any of the input files is no longer required. The application can then safely delete or modify the files without affecting the output operation. Normally, files are not copied, but are linked whenever possible. If the <b>-c</b> option is not given, then the user should be careful not to remove any of the files before the request has been printed in its entirety. It should also be noted that in the absence of the <b>-c</b> option, any changes made to the named files after the request is made but before it is printed may be reflected in the printed output. On some implementations, <b>-c</b> may be on by default.</dd> 
<dt><b>-d </b><i>dest</i></dt> 
<dd>Specify a string that names the destination (<i>dest</i>). If <i>dest</i> is a printer, the request shall be printed only on that specific printer. If <i>dest</i> is a class of printers, the request shall be printed on the first available printer that is a member of the class. Under certain conditions (printer unavailability, file space limitation, and so on), requests for specific destinations need not be accepted. Destination names vary between systems.</dd>
</dl> <p>If <b>-d</b> is not specified, and neither the <i>LPDEST</i> nor <i>PRINTER</i> environment variable is set, an unspecified destination is used. The <b>-d</b> <i>dest</i> option shall take precedence over <i>LPDEST</i>, which in turn shall take precedence over <i>PRINTER</i>. Results are undefined when <i>dest</i> contains a value that is not a valid destination name.</p> <dl> 
<dt><b>-m</b></dt> 
<dd>Send mail (see <i><i>mailx</i></i>) after the files have been printed. By default, no mail is sent upon normal completion of the print request.</dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Write <i>copies</i> number of copies of the files, where <i>copies</i> is a positive decimal integer. The methods for producing multiple copies and for arranging the multiple copies when multiple <i>file</i> operands are used are unspecified, except that each file shall be output as an integral whole, not interleaved with portions of other files.</dd> 
<dt><b>-o </b><i>option</i></dt> 
<dd>Specify printer-dependent or class-dependent <i>option</i>s. Several such <i>option</i>s may be collected by specifying the <b>-o</b> option more than once.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress messages from <i>lp</i>.</dd> 
<dt><b>-t </b><i>title</i></dt> 
<dd>Write <i>title</i> on the banner page of the output.</dd> 
<dt><b>-w</b></dt> 
<dd>Write a message on the user's terminal after the files have been printed. If the user is not logged in, then mail shall be sent instead.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand shall be supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>A pathname of a file to be output. If no <i>file</i> operands are specified, or if a <i>file</i> operand is <b>'-'</b>, the standard input shall be used. If a <i>file</i> operand is used, but the <b>-c</b> option is not specified, the process performing the writing to the output device may have user and group permissions that differ from that of the process invoking <i>lp</i>.</dd>
</dl> <h2>STDIN</h2>
<p>The standard input shall be used only if no <i>file</i> operands are specified, or if a <i>file</i> operand is <b>'-'</b>. See the INPUT FILES section.</p> <h2>INPUT FILES</h2>
<p>The input files shall be text files.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables shall affect the execution of <i>lp</i>:</p>
<dl> 
<dt><i>LANG</i></dt> 
<dd>Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of POSIX.1‐2017, <i>Section 8.2</i>, <i>Internationalization Variables</i> for the precedence of internationalization variables used to determine the values of locale categories.)</dd> 
<dt><i>LC_ALL</i></dt> 
<dd>If set to a non-empty string value, override the values of all the other internationalization variables.</dd> 
<dt><i>LC_CTYPE</i></dt> 
<dd>Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).</dd> 
<dt><i>LC_MESSAGES</i></dt> 
<dd>Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error and informative messages written to standard output.</dd> 
<dt><i>LC_TIME</i></dt> 
<dd>Determine the format and contents of date and time strings displayed in the <i>lp</i> banner page, if any.</dd> 
<dt><i>LPDEST</i></dt> 
<dd>Determine the destination. If the <i>LPDEST</i> environment variable is not set, the <i>PRINTER</i> environment variable shall be used. The <b>-d</b> <i>dest</i> option takes precedence over <i>LPDEST</i>. Results are undefined when <b>-d</b> is not specified and <i>LPDEST</i> contains a value that is not a valid destination name.</dd> 
<dt><i>NLSPATH</i></dt> 
<dd>Determine the location of message catalogs for the processing of <i>LC_MESSAGES</i>.</dd> 
<dt><i>PRINTER</i></dt> 
<dd>Determine the output device or destination. If the <i>LPDEST</i> and <i>PRINTER</i> environment variables are not set, an unspecified output device is used. The <b>-d</b> <i>dest</i> option and the <i>LPDEST</i> environment variable shall take precedence over <i>PRINTER</i>. Results are undefined when <b>-d</b> is not specified, <i>LPDEST</i> is unset, and <i>PRINTER</i> contains a value that is not a valid device or destination name.</dd> 
<dt><i>TZ</i></dt> 
<dd>Determine the timezone used to calculate date and time strings displayed in the <i>lp</i> banner page, if any. If <i>TZ</i> is unset or null, an unspecified default timezone shall be used.</dd>
</dl> <h2>ASYNCHRONOUS EVENTS</h2>
<p>Default.</p> <h2>STDOUT</h2>
<p>The <i>lp</i> utility shall write a <i>request ID</i> to the standard output, unless <b>-s</b> is specified. The format of the message is unspecified. The request ID can be used on systems supporting the historical <i>cancel</i> and <i>lpstat</i> utilities.</p> <h2>STDERR</h2>
<p>The standard error shall be used only for diagnostic messages.</p> <h2>OUTPUT FILES</h2>
<p>None.</p> <h2>EXTENDED DESCRIPTION</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<p>The following exit values shall be returned:</p>
<dl> 
<dt> 0</dt> 
<dd>All input files were processed successfully.</dd> 
<dt>&gt;0</dt> 
<dd>No output device was available, or an error occurred.</dd>
</dl> <h2>CONSEQUENCES OF ERRORS</h2>
<p>Default.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>The <i>pr</i> and <i>fold</i> utilities can be used to achieve reasonable formatting for the implementation's default page size.</p>
<p>A conforming application can use one of the <i>file</i> operands only with the <b>-c</b> option or if the file is publicly readable and guaranteed to be available at the time of printing. This is because POSIX.1‐2008 gives the implementation the freedom to queue up the request for printing at some later time by a different process that might not be able to access the file.</p> <h2>EXAMPLES</h2>
<dl> 
<dt> 1.</dt> 
<dd>To print file <i>file</i>:</dd>
</dl>  <pre>lp -c <i>file</i></pre> <dl> 
<dt> 2.</dt> 
<dd>To print multiple files with headers:</dd>
</dl>  <pre>pr <i>file1 file2</i> | lp</pre> <h2>RATIONALE</h2>
<p>The <i>lp</i> utility was designed to be a basic version of a utility that is already available in many historical implementations. The standard developers considered that it should be implementable simply as:</p>
 <pre>cat &quot;$@&quot; &gt; /dev/lp</pre> <p>after appropriate processing of options, if that is how the implementation chose to do it and if exclusive access could be granted (so that two users did not write to the device simultaneously). Although in the future the standard developers may add other options to this utility, it should always be able to execute with no options or operands and send the standard input to an unspecified output device.</p>
<p>This volume of POSIX.1‐2017 makes no representations concerning the format of the printed output, except that it must be ``human-readable'' and ``non-volatile''. Thus, writing by default to a disk or tape drive or a display terminal would not qualify. (Such destinations are not prohibited when <b>-d</b> <i>dest</i>, <i>LPDEST</i>, or <i>PRINTER</i> are used, however.)</p>
<p>This volume of POSIX.1‐2017 is worded such that a ``print job'' consisting of multiple input files, possibly in multiple copies, is guaranteed to print so that any one file is not intermixed with another, but there is no statement that all the files or copies have to print out together.</p>
<p>The <b>-c</b> option may imply a spooling operation, but this is not required. The utility can be implemented to wait until the printer is ready and then wait until it is finished. Because of that, there is no attempt to define a queuing mechanism (priorities, classes of output, and so on).</p>
<p>On some historical systems, the request ID reported on the STDOUT can be used to later cancel or find the status of a request using utilities not defined in this volume of POSIX.1‐2017.</p>
<p>Although the historical System V <i>lp</i> and BSD <i>lpr</i> utilities have provided similar functionality, they used different names for the environment variable specifying the destination printer. Since the name of the utility here is <i>lp</i>, <i>LPDEST</i> (used by the System V <i>lp</i> utility) was given precedence over <i>PRINTER</i> (used by the BSD <i>lpr</i> utility). Since environments of users frequently contain one or the other environment variable, the <i>lp</i> utility is required to recognize both. If this was not done, many applications would send output to unexpected output devices when users moved from system to system.</p>
<p>Some have commented that <i>lp</i> has far too little functionality to make it worthwhile. Requests have proposed additional options or operands or both that added functionality. The requests included:</p>
<dl> 
<dt> *</dt> 
<dd>Wording <i>requiring</i> the output to be ``hardcopy''</dd> 
<dt> *</dt> 
<dd>A requirement for multiple printers</dd> 
<dt> *</dt> 
<dd>Options for supporting various page-description languages</dd>
</dl>
<p>Given that a compliant system is not required to even have a printer, placing further restrictions upon the behavior of the printer is not useful. Since hardcopy format is so application-dependent, it is difficult, if not impossible, to select a reasonable subset of functionality that should be required on all compliant systems.</p>
<p>The term <i>unspecified</i> is used in this section in lieu of <i>implementation-defined</i> as most known implementations would not be able to make definitive statements in their conformance documents; the existence and usage of printers is very dependent on how the system administrator configures each individual system.</p>
<p>Since the default destination, device type, queuing mechanisms, and acceptable forms of input are all unspecified, usage guidelines for what a conforming application can do are as follows:</p>
<dl> 
<dt> *</dt> 
<dd>Use the command in a pipeline, or with <b>-c</b>, so that there are no permission problems and the files can be safely deleted or modified.</dd> 
<dt> *</dt> 
<dd>Limit output to text files of reasonable line lengths and printable characters and include no device-specific formatting information, such as a page description language. The meaning of ``reasonable'' in this context can only be answered as a quality-of-implementation issue, but it should be apparent from historical usage patterns in the industry and the locale. The <i>pr</i> and <i>fold</i> utilities can be used to achieve reasonable formatting for the default page size of the implementation.</dd>
</dl>
<p>Alternatively, the application can arrange its installation in such a way that it requires the system administrator or operator to provide the appropriate information on <i>lp</i> options and environment variable values.</p>
<p>At a minimum, having this utility in this volume of POSIX.1‐2017 tells the industry that conforming applications require a means to print output and provides at least a command name and <i>LPDEST</i> routing mechanism that can be used for discussions between vendors, application developers, and users. The use of ``should'' in the DESCRIPTION of <i>lp</i> clearly shows the intent of the standard developers, even if they cannot mandate that all systems (such as laptops) have printers.</p>
<p>This volume of POSIX.1‐2017 does not specify what the ownership of the process performing the writing to the output device may be. If <b>-c</b> is not used, it is unspecified whether the process performing the writing to the output device has permission to read <i>file</i> if there are any restrictions in place on who may read <i>file</i> until after it is printed. Also, if <b>-c</b> is not used, the results of deleting <i>file</i> before it is printed are unspecified.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mailx</i></i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Chapter 8</i>, <i>Environment Variables</i>, <i>Section 12.2</i>, <i>Utility Syntax Guidelines</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>

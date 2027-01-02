---
title: "fstrace(8)"
name: "fstrace"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fstrace/"
description: "fstrace – Introduction to the fstrace command suite"
---

<p>fstrace – Introduction to the fstrace command suite</p> <h2>DESCRIPTION</h2>
<p>The commands in the <b>fstrace</b> command suite are the interface that system administrators employ to trace Cache Manager operations for debugging purposes. Examples of Cache Manager operations are fetching file data or the status information used to produce output for the UNIX <b>ls</b> command.</p>
<p>The <b>fstrace</b> command interpreter defines an extensive set of Cache Manager operations as the &quot;cm&quot; <i>event set</i>. When the event set is activated, the Cache Manager writes a message to the &quot;cmfx&quot; <i>trace log</i> in kernel memory each time it performs one of the defined operations. The log expands only to a defined size (by default, 60 KB), after which it is overwritten in a circular fashion (new trace messages overwrite the oldest ones). If an operation of particular interest occurs, the administrator can afterward display the log on the standard output stream or write it to a file for later study. For more specific procedural instructions, see the <i>OpenAFS Administration Guide</i>.</p>
<p>There are several categories of commands in the <b>fstrace</b> command suite:</p>
<ul> <li>Commands to administer or display information about the trace log: <b>fstrace clear</b>, <b>fstrace lslog</b>, and <b>fstrace setlog</b>.</li> <li>Commands to set or display the status of the event set: <b>fstrace lsset</b> and <b>fstrace setset</b>.</li> <li>A command to display the contents of the trace log: <b>fstrace dump</b>.</li> <li>Commands to obtain help: <b>fstrace apropos</b> and <b>fstrace help</b>.</li>
</ul> <h2>OPTIONS</h2>
<p>All <b>fstrace</b> commands accept the following optional flag. It is listed in the command descriptions and described in detail here:</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a command's online help message on the standard output stream. Do not combine this flag with any of the command's other options; when it is provided, the command interpreter ignores all other options, and only prints the help message.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>To issue most <b>fstrace</b> commands, the issuer must be logged on as the local superuser &quot;root&quot; on the machine that is generating the trace log.</p> <h2>SEE ALSO</h2>
<p><b>fstrace_apropos</b>(8), <b>fstrace_clear</b>(8), <b>fstrace_dump</b>(8), <b>fstrace_help</b>(8), <b>fstrace_lslog</b>(8), <b>fstrace_lsset</b>(8), <b>fstrace_setlog</b>(8), <b>fstrace_setset</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

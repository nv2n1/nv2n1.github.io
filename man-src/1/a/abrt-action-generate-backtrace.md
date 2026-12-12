---

title: "abrt-action-generate-backtrace(1)"
name: "abrt-action-generate-backtrace"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-generate-backtrace/"
description: "abrt-action-generate-backtrace - Analyzes coredump, generates and saves backtrace."
---

abrt-action-generate-backtrace - Analyzes coredump, generates and saves backtrace. 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-generate-backtrace</i> [-v] [-d DIR] [-i DIR1[:DIR2]...] [-t NUM]

<h2>DESCRIPTION</h2>

 

 This tool runs <a HREF="/docs/linux/man/1-gdb/">gdb</a>(1) on a file named <i>coredump</i> in problem directory DIR. <a HREF="/docs/linux/man/1-gdb/">gdb</a>(1) generates backtrace and other diagnostic information about the state of the application at the moment when coredump was generated. Then the tool saves it as new element <i>backtrace</i> in this problem directory.

<h3>Integration with libreport events</h3>

 

 <i>abrt-action-generate-backtrace</i> can be used as an analyzer for application crashes which dump core. 

 Example usage in report_event.conf: 

<dl>
<dd> <pre>
EVENT=analyze analyzer=CCpp
        abrt-action-generate-backtrace
</pre></dd></dl>

<h2>OPTIONS</h2>

 

 -d DIR
<dl>
<dd> Path to problem directory.</dd></dl>
 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -i DIR1[:DIR2]
<dl>
<dd> Additional debuginfo directories</dd></dl>
 

 -t NUM
<dl>
<dd> Kill gdb if it runs for more than NUM seconds</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

---

title: "abrt-action-analyze-java(1)"
name: "abrt-action-analyze-java"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-analyze-java/"
description: "abrt-action-analyze-java - Calculate and save UUID & DUPHASH and determine the level of usability for reporting of a Java stack trace."
---

abrt-action-analyze-java - Calculate and save UUID &amp; DUPHASH and determine the level of usability for reporting of a Java stack trace. 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-analyze-java</i> [-v] [-d DIR] [-o] [-f FILE]

<h2>DESCRIPTION</h2>

 

 The tool reads the file named <i>backtrace</i> from a problem data directory, processes it and generates a universally unique identifier (UUID). Then it saves this data as new element <i>uuid</i>. It also checks whether the stack trace contains a remote address in any of its frames and if so it creates <i>not-reportable</i> element whose contents explains why the stack trace should not be reported into a bug tracking system.

<h3>Integration with ABRT events</h3>

 

 <i>abrt-action-analyze-java</i> can be used to generate the UUID &amp; DUPHAS of a newly saved Java stack trace. 

<dl>
<dd> <pre>
EVENT=post-create analyzer=Java   abrt-action-analyze-java
</pre></dd></dl>

<h2>OPTIONS</h2>

 

 -d DIR
<dl>
<dd> Path to a problem directory. The tool reads the backtrace from stdin when neither this option nor -f is provided.</dd></dl>
 

 -f FILE
<dl>
<dd> Path to a stack trace. The tool reads the backtrace from stdin when neither this option nor -d is provided.</dd></dl>
 

 -o
<dl>
<dd> Print the result to stdout.</dd></dl>
 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

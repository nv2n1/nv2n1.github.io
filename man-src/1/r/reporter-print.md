---

title: "reporter-print(1)"
name: "reporter-print"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reporter-print/"
description: "reporter-print - Prints problem information to standard output or FILE."
---

reporter-print - Prints problem information to standard output or FILE. 

<h2>SYNOPSIS</h2>

 

 <i>reporter-print</i> [-v] [-d DIR] [-o FILE] [-a yes/no] [-r]

<h2>DESCRIPTION</h2>

 

 The tool reads problem directory DIR and prints its text representation to stdout or to a specified FILE.

<h3>Integration with ABRT events</h3>

 

 <i>reporter-print</i> can be used as a reporter, to allow users to report problems by writing them to a file. Example: 

<dl>
<dd> <pre>
EVENT=report  reporter-print -o &quot;${Log_File:-/tmp/abrt.log}&quot;
</pre></dd></dl>

<h2>OPTIONS</h2>

 

 -d DIR
<dl>
<dd> Path to problem directory.</dd></dl>
 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -o FILE
<dl>
<dd> Output file</dd></dl>
 

 -a yes/no
<dl>
<dd> If -o FILE is specified, controls whether FILE is appended to, or overwritten. (default: no)</dd></dl>
 

 -r
<dl>
<dd> Add a record to <i>reported_to</i> in DIR which specifies that this problem was reported. Some tools use this to differentiate between problems which were and weren't yet reported.</dd></dl>

<h3>Output format</h3>

 

 The output is designed to be machine-parsable. The elements which have only one line are printed in the form 

<dl>
<dd> <pre>
NAME:&lt;whitespace&gt;VALUE
</pre></dd></dl>
 

 Elements which have more than one line are printed in the form 

<dl>
<dd> <pre>
NAME:
:LINE1
:LINE2
:LINE3
</pre></dd></dl>
 

 Output may contain empty lines for better readability.

<h2>SEE ALSO</h2>

 

 <a HREF="/docs/linux/man/5-print_event-conf/">print_event.conf</a>(5)

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

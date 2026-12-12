---

title: "abrt-action-analyze-vmcore(1)"
name: "abrt-action-analyze-vmcore"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-analyze-vmcore/"
description: "abrt-action-analyze-vmcore - Extracts the oops message from the kernel core and install the kernel debuginfo if needed"
---

abrt-action-analyze-vmcore - Extracts the oops message from the kernel core and install the kernel debuginfo if needed 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-analyze-vmcore</i> [-v] [-d PROBLEM_DIR] [--tmpdir=TMPDIR] [--cache=DIR1[:DIR2]]

<h2>DESCRIPTION</h2>

 

 The tool reads the file named <i>vmcore</i> from a problem data directory, processes it and the oops message from it. Then it saves this data as new element <i>backtrace</i>.

<h3>Integration with ABRT events</h3>

 

 <i>abrt-action-analyze-vmcore</i> can be used as an analyzer for critical kernel crashes which dump core. 

 Example usage in report_event.conf: 

<dl>
<dd> <pre>
EVENT=analyze_VMcore analyzer=vmcore
        abrt-action-analyze-vmcore
</pre></dd></dl>

<h2>OPTIONS</h2>

 

 -d DIR
<dl>
<dd> Path to a problem directory. Current working directory is used when this option is not provided.</dd></dl>
 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 --core=VMCORE
<dl>
<dd> Path to vmcore to analyze (Default: ./vmcore)</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

---

title: "abrt-action-perform-ccpp-analysis(1)"
name: "abrt-action-perform-ccpp-analysis"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-perform-ccpp-analysis/"
description: "abrt-action-perform-ccpp-analysis - Allows users to select acceptable way of core dump analysis"
---

abrt-action-perform-ccpp-analysis - Allows users to select acceptable way of core dump analysis 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-perform-ccpp-analysis</i> [-h] [-d PROBLEM_DIR]

<h2>DESCRIPTION</h2>

 

 This tool allows user to select between local and remote core dump analysis. The local analysis may require to download huge amount of data but is completely safe. On the contrary the remote analysis only needs to upload the core dump to retrace server but the core dump may contain security sensitive data.

<h3>Integration with ABRT events</h3>

 

 <i>abrt-action-perform-ccpp-analysis</i> is used in the analyze step when processing C/C++ crashes 

<dl>
<dd> <pre>
EVENT=analyze_CCpp analyzer=CCpp
    abrt-action-perform-ccpp-analysis
</pre></dd></dl>

<h2>OPTIONS</h2>

 

 -d, --problem-dir PROBLEM_DIR
<dl>
<dd> Problem directory [Default: current directory]</dd></dl>
 

 -h, --help
<dl>
<dd> Show help message</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

---

title: "report-cli(1)"
name: "report-cli"
section: "1"
letter: "r"
url: "/docs/linux/man/1-report-cli/"
description: "report-cli - Work with ABRT problem directories from command line."
---

report-cli - Work with ABRT problem directories from command line. 

<h2>SYNOPSIS</h2>

 

 <i>report-cli</i> [-vsp] -L[PREFIX] [PROBLEM_DIR] 

 <i>report-cli</i> [-vsp] -e EVENT PROBLEM_DIR 

 <i>report-cli</i> [-vsp] -a[y] PROBLEM_DIR 

 <i>report-cli</i> [-vsp] -c[y] PROBLEM_DIR 

 <i>report-cli</i> [-vsp] -r[y|o|d] PROBLEM_DIR

<h2>DESCRIPTION</h2>

 

 <i>report-cli</i> is a command line tool that manages application crashes and other problems caught by abrtd daemon, or created by other programs using libreport. It enables access to, manipulation of problem data, and reporting.

<h2>OPTIONS</h2>

 

 -L[PREFIX]
<dl>
<dd> List possible events [which start with PREFIX]</dd></dl>
 

 -e EVENT
<dl>
<dd> Run EVENT on PROBLEM_DIR</dd></dl>
 

 -a, --analyze
<dl>
<dd> Run analyze event(s) on PROBLEM_DIR</dd></dl>
 

 -c, --collect
<dl>
<dd> Run collect event(s) on PROBLEM_DIR</dd></dl>
 

 -r, --report
<dl>
<dd> Analyze, collect and report problem data in PROBLEM_DIR</dd></dl>
 

 -d, --delete
<dl>
<dd> Remove PROBLEM_DIR after reporting</dd></dl>
 

 -y, --always
<dl>
<dd> Noninteractive: don't ask questions, assume positive answer to all of them</dd></dl>
 

 -o, --report-only
<dl>
<dd> With -r: do not run analyzers, run only reporters</dd></dl>
 

 -v, --verbose
<dl>
<dd> Be verbose</dd></dl>
 

 -s
<dl>
<dd> Log to syslog</dd></dl>
 

 -p
<dl>
<dd> Add program names to log</dd></dl>
 

 -V, --version
<dl>
<dd> Display version and exit</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

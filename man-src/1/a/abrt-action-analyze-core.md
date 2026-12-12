---

title: "abrt-action-analyze-core(1)"
name: "abrt-action-analyze-core"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-analyze-core/"
description: "abrt-action-analyze-core - Extracts builds from a core dump"
---

abrt-action-analyze-core - Extracts builds from a core dump 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-analyze-core</i> [-v] [-o OUTFILE] -c COREFILE

<h2>DESCRIPTION</h2>

 

 The tool reads a core dump and extracts build ids of loaded modules and prints the list to the standard output if the OUTFILE file is not configured.

<h2>OPTIONS</h2>

 

 -c COREFILE
<dl>
<dd> Path to a core dump.</dd></dl>
 

 -v
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -o OUTFILE
<dl>
<dd> Output file</dd></dl>
 

 -h, --help
<dl>
<dd> Prints help text</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

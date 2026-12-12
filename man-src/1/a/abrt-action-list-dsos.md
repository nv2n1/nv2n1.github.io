---

title: "abrt-action-list-dsos(1)"
name: "abrt-action-list-dsos"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-action-list-dsos/"
description: "abrt-action-list-dsos - Prints out DSO from mapped memory regions."
---

abrt-action-list-dsos - Prints out DSO from mapped memory regions. 

<h2>SYNOPSIS</h2>

 

 <i>abrt-action-list-dsos</i> [-o OUTFILE] -m PROC_PID_MAP_FILE

<h2>DESCRIPTION</h2>

 

 The tool reads a file containing the mapped memory regions. Output is printed to <i>stdout</i> or <i>file</i>. 

 Output format: 

<dl>
<dd> <pre>
%p %n %v %i
</pre></dd></dl>
 

 where 

 <i>%p</i>
<dl>
<dd> path to library or binary file, which is mapped in memory region</dd></dl>
 

 <i>%n</i>
<dl>
<dd> name, version, release, architecture of package, where <i>%p</i> belongs</dd></dl>
 

 <i>%v</i>
<dl>
<dd> vendor of package</dd></dl>
 

 <i>%i</i>
<dl>
<dd> installation time</dd></dl>

<h2>OPTIONS</h2>

 

 -o OUTFILE
<dl>
<dd> Output file, if not specified, it is printed to <i>stdout</i></dd></dl>
 

 -m PROC_PID_MAP_FILE
<dl>
<dd> File containing the mapped memory regions</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

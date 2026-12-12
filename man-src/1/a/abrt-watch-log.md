---

title: "abrt-watch-log(1)"
name: "abrt-watch-log"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-watch-log/"
description: "abrt-watch-log - Watch log file and run command when it grows or is replaced"
---

abrt-watch-log - Watch log file and run command when it grows or is replaced 

<h2>SYNOPSIS</h2>

 

 <i>abrt-watch-log</i> [-vs] [-F STR] ... FILE PROG [ARGS]

<h2>OPTIONS</h2>

 

 -F STR
<dl>
<dd> Don't run PROG if STRs aren't found</dd></dl>
 

 -v, --verbose
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -s
<dl>
<dd> Log to syslog</dd></dl>
 

 FILE
<dl>
<dd> Watched file</dd></dl>
 

 PROG
<dl>
<dd> Path to an executable</dd></dl>
 

 ARGS
<dl>
<dd> Arguments for PROG</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

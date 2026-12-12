---

title: "abrt-cli(1)"
name: "abrt-cli"
section: "1"
letter: "a"
url: "/docs/linux/man/1-abrt-cli/"
description: "abrt-cli - List, remove, print, analyze, report problems"
---

abrt-cli - List, remove, print, analyze, report problems 

<h2>SYNOPSIS</h2>

 

 <i>abrt-cli</i> [--authenticate] COMMAND [COMMAND OPTIONS] 

 <i>abrt-cli</i> list [-vn] [--detailed] [--since NUM] [--until NUM] [DIR]... 

 <i>abrt-cli</i> remove [-v] DIR... 

 <i>abrt-cli</i> report [-v] [--delete] DIR... 

 <i>abrt-cli</i> info [-v] [--detailed] [-s SIZE] DIR... 

 <i>abrt-cli</i> status [-vb] [--since NUM] 

 <i>abrt-cli</i> process [-v] [--since NUM] DIR...

<h2>GLOBAL OPTIONS</h2>

 

 -a,--authenticate
<dl>
<dd> Enable PolicyKit authentication to be able to work with the system problems</dd></dl>

<h2>COMMAND OPTIONS</h2>

 

 -v,--verbose
<dl>
<dd> Be more verbose. Can be given multiple times.</dd></dl>
 

 -b, --bare
<dl>
<dd> Print only the problem count without any message</dd></dl>
 

 --detailed
<dl>
<dd> Show detailed report</dd></dl>
 

 --delete
<dl>
<dd> Remove PROBLEM_DIR after reporting</dd></dl>
 

 -n,--not-reported
<dl>
<dd> List only not-reported problems</dd></dl>
 

 --size SIZE
<dl>
<dd> Text larger than SIZE bytes will be shown abridged</dd></dl>
 

 --since NUM
<dl>
<dd> Selects only problems detected after timestamp</dd></dl>
 

 --until NUM
<dl>
<dd> Selects only the problems older than specified timestamp</dd></dl>

<h2>AUTHORS</h2>

 

<dl>
<dd> &bull; ABRT team</dd></dl>

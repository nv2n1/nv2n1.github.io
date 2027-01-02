---
title: "csb-hhsearch(1)"
name: "csb-hhsearch"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-hhsearch/"
description: "csb-hhsearch – Python bindings for the HHsearch program"
---

<p>csb-hhsearch – Python bindings for the HHsearch program</p> <h2>DESCRIPTION</h2>
<p>usage: csb-hhsearch [-h] [-b BINARY] [-c CPU] <b>-d</b> DATABASE query [query ...]</p>
<p>Python bindings for the HHsearch program. Capable of executing multiple HHsearch jobs in parallel.</p> <h3>positional arguments:</h3>
<dl> 
<dt>query</dt> 
<dd>query HMM file(s)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b> BINARY, <b>--binary</b> BINARY</dt> 
<dd>full path to the HHsearch binary (default=hhsearch)</dd> 
<dt><b>-c</b> CPU, <b>--cpu</b> CPU</dt> 
<dd>maximum degree of parallelism (default=4)</dd> 
<dt><b>-d</b> DATABASE, <b>--database</b> DATABASE</dt> 
<dd>the subject (database) HMM file</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

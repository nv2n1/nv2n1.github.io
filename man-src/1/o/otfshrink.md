---
title: "otfshrink(1)"
name: "otfshrink"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfshrink/"
description: "otfshrink – Create a new OTF trace that only includes specified processes"
---

<p>otfshrink – Create a new OTF trace that only includes specified processes</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>otfshrink - Create a new OTF trace that only includes</dd> 
 
<dd>specified processes.</dd> 
 
<dd>Syntax: otfshrink [options] <b>-i</b> &lt;file&gt;</dd> 
 
<dd>options:</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message</dd> 
<dt><b>-V</b></dt> 
<dd>show OTF version</dd> 
<dt><b>-i</b> &lt;file&gt;</dt> 
<dd>input file name</dd> 
<dt><b>-o</b> &lt;name&gt;</dt> 
<dd>namestub of the output file (default: out)</dd> 
<dt><b>-l</b> &quot;&lt;list&gt;&quot;</dt> 
<dd>a list of processes in quotes to enable, i.e. keep in the copy, e.g. '-l &quot;1,2 4-8 3&quot;,10 12-20'</dd> 
<dt><b>-v</b></dt> 
<dd>invert setting from '-l', i.e. deactivate/exclude listed processes</dd> 
<dt><b>-m</b> &quot;&lt;list&gt;&quot;</dt> 
<dd>map all listed processes to one representative and remove all remaining ones first process in list is the representative, must not be mixed with '-l' and '-v'</dd> 
<dt><b>-f</b> &lt;file&gt;</dt> 
<dd>read multiple '-m' lists from the given file one list/group per line, empty lines allowed</dd> 
<dt><b>-s</b> &lt;mode&gt;</dt> 
<dd>simulation mode: display all selected processes, no files are created, (display modes: (l)ist, (r)ange, or (t)able,</dd>
<dd>defaut: range)</dd></dl>
<dl> 
<dt><b>-p</b> &lt;file&gt;</dt> 
<dd>displays all processes with name and id input file without &quot;.otf&quot;</dd>
<dd>Multiple instances of '-l', '-m', and '-f' may be used.</dd></dl>

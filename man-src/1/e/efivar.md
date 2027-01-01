---

title: "efivar(1)"
name: "efivar"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efivar/"
description: "efivar – Tool to manipulate UEFI variables"
---

<p>efivar – Tool to manipulate UEFI variables</p> <h2>SYNOPSIS</h2>
<pre><code>efivar [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-A</b>, <b>--attributes=</b>&lt;attributes&gt;</dt> 
<dd>attributes to use on append</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>list current variables</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>print variable specified by <b>--name</b></dd> 
<dt><b>-D</b>, <b>--dmpstore</b></dt> 
<dd>use DMPSTORE format when exporting</dd> 
<dt><b>-d</b>, <b>--print-decimal</b></dt> 
<dd>print variable in decimal format values specified by <b>--name</b></dd> 
<dt><b>-n</b>, <b>--name=</b>&lt;guid-name&gt;</dt> 
<dd>variable to manipulate, in the form 8be4df61-93ca-11d2-aa0d-00e098032b8c-Boot0000</dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>append to variable specified by <b>--name</b></dd> 
<dt><b>-f</b>, <b>--datafile=</b>&lt;file&gt;</dt> 
<dd>load or save variable contents from &lt;file&gt;</dd> 
<dt><b>-e</b>, <b>--export=</b>&lt;file&gt;</dt> 
<dd>export variable to &lt;file&gt;</dd> 
<dt><b>-i</b>, <b>--import=</b>&lt;file&gt;</dt> 
<dd>import variable from &lt;file&gt;</dd> 
<dt><b>-L</b>, <b>--list-guids</b></dt> 
<dd>show internal guid list</dd> 
<dt><b>-w</b>, <b>--write</b></dt> 
<dd>write to variable specified by <b>--name</b></dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl>

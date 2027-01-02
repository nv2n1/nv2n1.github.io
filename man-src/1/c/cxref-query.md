---
title: "cxref-query(1)"
name: "cxref-query"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxref-query/"
description: "cxref-query – A program to query the cross reference database from cxref."
---

<p>cxref-query – A program to query the cross reference database from cxref.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cxref-query [name [ ... name]] [-Odirname] [-Nbasename] [-xref[-all][-file][-func][-var][-type]]</code></pre><h2>DESCRIPTION</h2>
<p>A very simple program to query the cross-reference database that is created by the cxref program. This is intended to be an example of the information that is in the database and how to use it rather than a fully featured tool.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>name</b></dt> 
<dd>Names of objects to query. The names that it looks up are the names of: Files, Variables, Functions, Typedefs <p>If there are no names on the command line then the program enters interactive mode and prompts for names until an end of file (^D) is seen.</p> </dd> 
<dt><b>-Odirname</b></dt> 
<dd>Use dirname as the input directory</dd> 
<dt><b>-Nbasename</b></dt> 
<dd>Use basename.* as the input filenames</dd> 
<dt><b>-xref</b></dt> 
<dd>Produce cross referencing information (see below). <br/> -all All cross references. <br/> -file Cross references for files. <br/> -func Cross references for functions. <br/> -var Cross references for variables. <br/> -type Cross references for types.  </dd>
</dl>
<p>The output depends on the -xref options but basically gives what is seen in the section of the document for the named object.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cxref/">cxref</a>(1)</p>
 <h2>AUTHOR</h2>
<p>The cxref-query program is copyright Andrew M. Bishop 1995,96,97.</p>

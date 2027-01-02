---
title: "Devel::MAT::Tool::Find(3)"
name: "devel-mat-tool-find"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-find/"
description: "\"Devel::MAT::Tool::Find\" – list SVs matching given criteria"
---

<p>&quot;Devel::MAT::Tool::Find&quot; – list SVs matching given criteria</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool provides a command to search for SVs matching given criteria.</p> <h2>COMMANDS</h2> <h3>find</h3>
<pre>   pmat&gt; find io
   IO()=IO::File at 0x55a7e4d88760: ifileno=1 ofileno=1
   ...
</pre>
<p>Prints a list of all the SVs that match the given filter criteria.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--count, -C</dt> 
<dd>Just count the matching SVs and print the total</dd>
</dl> <h2>FILTERS</h2> <h3>num</h3>
<pre>   pmat&gt; find num
   SCALAR(UV) at 0x555555a1e9c0: 5
   SCALAR(UV) at 0x555555c4f1b0: 2
   SCALAR(UV) at 0x555555aa0dc0: 18446744073709551615
</pre>
<p>Prints a list of all the scalar SVs that have a numerical value, optionally filtering for only an exact value.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--nv, --iv, --uv</dt> 
<dd>Find only numerical SVs of the given types. If no options present, any numerical SV will be found.</dd>
</dl> <h3>pv</h3>
<pre>   pmat&gt; find pv &quot;boot&quot;
   SCALAR(PV) at 0x556e4737d968: &quot;boot_Devel::MAT::Dumper&quot;
   SCALAR(PV) at 0x556e4733a160: &quot;boot_Cwd&quot;
   ...
</pre>
<p>Prints a list of all the scalar SVs that have a PV (string value) matching the supplied pattern. Normally, the pattern is interpreted as a substring match, but the &quot;--eq&quot; and &quot;--regexp&quot; options can alter this.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--eq</dt> 
<dd>Interpret the pattern as a full string equality match, instead of substring.</dd> 
<dt>--regexp, -r</dt> 
<dd>Interpret the pattern as a regular expression, instead of a literal substring.</dd> 
<dt>--ignorecase, -i</dt> 
<dd>Match case-insensitively, for any of substring, equality or regexp match.</dd>
</dl> <h3>io</h3>
<pre>   pmat&gt; find io
   IO()=IO::File at 0x55a7e4d88760: ifileno=1 ofileno=1
   ...
   pmat&gt; find io -f 2
   IO()=IO::File at 0x55582b87f430: ifileno=2 ofileno=2
</pre>
<p>Searches for IO handles</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--fileno, -f INT</dt> 
<dd>Match only IO handles associated with the given filenumber.</dd>
</dl> <h3>blessed</h3>
<pre>   pmat&gt; find blessed Config
   HASH(26)=Config at 0x55bd56c28930
</pre>
<p>Searches for SVs blessed into the given package name.</p> <h3>lexical</h3>
<pre>   pmat&gt; find lexical $x
   UNDEF() at 0x56426e97c8b0: $x at depth 1 of CODE(PP) at 0x56426e97c5e0
   ...
</pre>
<p>Searches for SVs that are lexical variables of the given name.</p> <h3>struct</h3>
<pre>   pmat&gt; find struct Module::Name/Type
   C_STRUCT(Module::Name/Type) at 0x55e0c3017bf0: Module::Name/Type
   ...
</pre>
<p>Searches for SVs that are C structures of the given type name.</p> <h3>magic</h3> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

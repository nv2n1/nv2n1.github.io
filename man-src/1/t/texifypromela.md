---
title: "texifypromela(1)"
name: "texifypromela"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texifypromela/"
description: "texify – format code for use with LaTeX"
---

<p>texify – format code for use with LaTeX</p> <h2>SYNOPSIS</h2>
<pre><code>texify&lt;input-type&gt; [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>texify</b> translates source code written in any of several different languages to <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1) source files. The purpose is to make source code embedded in documents more readable, by providing syntax highliting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> <i>FILE</i></dt> 
<dd>Read from <i>FILE</i> instead of standard input.</dd> 
<dt><b>-o</b> <i>FILE</i></dt> 
<dd>Write to <i>FILE</i> instead of standard output.</dd> 
<dt><b>-l</b> <i>LENGTH</i></dt> 
<dd>Limit line length to <i>LENGTH</i>.</dd> 
<dt><b>-t</b> <i>LENGTH</i></dt> 
<dd>Make a tab correspond to <i>LENGTH</i> spaces. Default is 6.</dd> 
<dt><b>-num INTERVAL</b></dt> 
<dd>Prefix output lines with the corresponding line number from the input, skipping INTERVAL lines between each time a prefix is added. An interval of 1 will ensure that every line is prefixed.</dd> 
<dt><b>-numsize \texsize</b></dt> 
<dd>Replace the TeX code used to set the size of the line numbers. The default is \footnotesize.</dd>
</dl> <h2>INPUT TYPES</h2>
<dl> 
<dt><b>abel</b></dt> 
<dd>ABEL source code</dd> 
<dt><b>ada</b></dt> 
<dd>Ada source code</dd> 
<dt><b>asm</b></dt> 
<dd>Assembly code</dd> 
<dt><b>axiom</b></dt> 
<dd>AXIOM code</dd> 
<dt><b>B</b></dt> 
<dd>B source code</dd> 
<dt><b>beta</b></dt> 
<dd>BETA source code</dd> 
<dt><b>bison</b></dt> 
<dd>Bison source code</dd> 
<dt><b>c</b></dt> 
<dd>C source code</dd> 
<dt><b>c++</b></dt> 
<dd>C++ source code</dd> 
<dt><b>idl</b></dt> 
<dd>OMG/CORBA IDL source code</dd> 
<dt><b>java</b></dt> 
<dd>Java source code</dd> 
<dt><b>lex</b></dt> 
<dd>Lex source code</dd> 
<dt><b>lisp</b></dt> 
<dd>LISP source code</dd> 
<dt><b>logla</b></dt> 
<dd>LOGLA source code</dd> 
<dt><b>matlab</b></dt> 
<dd>MATLAB script</dd> 
<dt><b>ml</b></dt> 
<dd>ML source code</dd> 
<dt><b>perl</b></dt> 
<dd>Perl source code</dd> 
<dt><b>promela</b></dt> 
<dd>Promela source code</dd> 
<dt><b>python</b></dt> 
<dd>Python source code</dd> 
<dt><b>scheme</b></dt> 
<dd>Scheme soruce code</dd> 
<dt><b>sim</b></dt> 
<dd>SIMULA source code</dd> 
<dt><b>sql</b></dt> 
<dd>SQL queries</dd> 
<dt><b>ruby</b></dt> 
<dd>Ruby source code</dd> 
<dt><b>vhdl</b></dt> 
<dd>VHDL description</dd>
</dl>
<p>This manual page was written for the Debian operating system because the original program does not have a manual page.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Say you want to format a Java source file. Just type:</dt> 
<dd><b>texifyjava &lt; input.java &gt; output.tex</b></dd> 
<dt>You can also format the output of some program without storing its output in a temporary file. If you want to format the output of a PostgreSQL database dump, just type:</dt> 
<dd><b>pg_dump foobar | texifysql &gt; output.tex</b></dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Morten Hustveit &lt;morten@debian.org&gt;.</p>

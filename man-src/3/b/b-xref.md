---
title: "B::Xref(3)"
name: "b-xref"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-xref/"
description: "B::Xref – Generates cross reference reports for Perl programs"
---

<p>B::Xref – Generates cross reference reports for Perl programs</p> <h2>SYNOPSIS</h2>
<pre><code>perl -MO=Xref[,OPTIONS] foo.pl</code></pre><h2>DESCRIPTION</h2>
<p>The B::Xref module is used to generate a cross reference listing of all definitions and uses of variables, subroutines and formats in a Perl program. It is implemented as a backend for the Perl compiler.</p>
<p>The report generated is in the following format:</p>

<pre>    File filename1
      Subroutine subname1
        Package package1
          object1        line numbers
          object2        line numbers
          ...
        Package package2
        ...
</pre>
<p>Each <b>File</b> section reports on a single file. Each <b>Subroutine</b> section reports on a single subroutine apart from the special cases &quot;(definitions)&quot; and &quot;(main)&quot;. These report, respectively, on subroutine definitions found by the initial symbol table walk and on the main part of the program or module external to all subroutines.</p>
<p>The report is then grouped by the <b>Package</b> of each variable, subroutine or format with the special case &quot;(lexicals)&quot; meaning lexical variables. Each <b>object</b> name (implicitly qualified by its containing <b>Package</b>) includes its type character(s) at the beginning where possible. Lexical variables are easier to track and even included dereferencing information where possible.</p>
<p>The &quot;line numbers&quot; are a comma separated list of line numbers (some preceded by code letters) where that object is used in some way. Simple uses aren't preceded by a code letter. Introductions (such as where a lexical is first defined with &quot;my&quot;) are indicated with the letter &quot;i&quot;. Subroutine and method calls are indicated by the character &quot;&amp;&quot;. Subroutine definitions are indicated by &quot;s&quot; and format definitions by &quot;f&quot;.</p>
<p>For instance, here's part of the report from the <i>pod2man</i> program that comes with Perl:</p>

<pre>  Subroutine clear_noremap
    Package (lexical)
      $ready_to_print   i1069, 1079
    Package main
      $&amp;                1086
      $.                1086
      $0                1086
      $1                1087
      $2                1085, 1085
      $3                1085, 1085
      $ARGV             1086
      %HTML_Escapes     1085, 1085
</pre>
<p>This shows the variables used in the subroutine &quot;clear_noremap&quot;. The variable $ready_to_print is a <b>my()</b> (lexical) variable, <b>i</b>ntroduced (first declared with <b>my()</b>) on line 1069, and used on line 1079. The variable $&amp; from the main package is used on 1086, and so on.</p>
<p>A line number may be prefixed by a single letter:</p>
<dl> 
<dt>i</dt> 
<dd>Lexical variable introduced (declared with <b>my()</b>) for the first time.</dd> 
<dt>&amp;</dt> 
<dd>Subroutine or method call.</dd> 
<dt>s</dt> 
<dd>Subroutine defined.</dd> 
<dt>r</dt> 
<dd>Format defined.</dd>
</dl>
<p>The most useful option the cross referencer has is to save the report to a separate file. For instance, to save the report on <i>myperlprogram</i> to the file <i>report</i>:</p>

<pre>  $ perl -MO=Xref,-oreport myperlprogram
</pre> <h2>OPTIONS</h2>
<p>Option words are separated by commas (not whitespace) and follow the usual conventions of compiler backend options.</p>
<dl> 
<dt>&quot;-oFILENAME&quot;</dt> 
<dd>Directs output to &quot;FILENAME&quot; instead of standard output.</dd> 
<dt>&quot;-r&quot;</dt> 
<dd>Raw output. Instead of producing a human-readable report, outputs a line in machine-readable form for each definition/use of a variable/sub/format.</dd> 
<dt>&quot;-d&quot;</dt> 
<dd>Don't output the &quot;(definitions)&quot; sections.</dd> 
<dt>&quot;-D[tO]&quot;</dt> 
<dd>(Internal) debug options, probably only useful if &quot;-r&quot; included. The &quot;t&quot; option prints the object on the top of the stack as it's being tracked. The &quot;O&quot; option prints each operator as it's being processed in the execution order of the program.</dd>
</dl> <h2>BUGS</h2>
<p>Non-lexical variables are quite difficult to track through a program. Sometimes the type of a non-lexical variable's use is impossible to determine. Introductions of non-lexical non-scalars don't seem to be reported properly.</p> <h2>AUTHOR</h2>
<p>Malcolm Beattie, mbeattie@sable.ox.ac.uk.</p>

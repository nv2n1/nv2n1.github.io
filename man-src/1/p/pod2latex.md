---

title: "pod2latex(1)"
name: "pod2latex"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2latex/"
description: "pod2latex – convert pod documentation to latex format"
---

<p>pod2latex – convert pod documentation to latex format</p> <h2>SYNOPSIS</h2>
<pre><code>  pod2latex *.pm
  pod2latex -out mytex.tex *.pod
  pod2latex -full -sections 'DESCRIPTION|NAME' SomeDir
  pod2latex -prefile h.tex -postfile t.tex my.pod</code></pre><h2>DESCRIPTION</h2>
<p>&quot;pod2latex&quot; is a program to convert POD format documentation (perlpod) into latex. It can process multiple input documents at a time and either generate a latex file per input document or a single combined output file.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<p>This section describes the supported command line options. Minimum matching is supported.</p>
<dl> 
<dt><b>-out</b></dt> 
<dd>Name of the output file to be used. If there are multiple input pods it is assumed that the intention is to write all translated output into a single file. &quot;.tex&quot; is appended if not present. If the argument is not supplied, a single document will be created for each input file.</dd> 
<dt><b>-full</b></dt> 
<dd>Creates a complete &quot;latex&quot; file that can be processed immediately (unless &quot;=for/=begin&quot; directives are used that rely on extra packages). Table of contents and index generation commands are included in the wrapper &quot;latex&quot; code.</dd> 
<dt><b>-sections</b></dt> 
<dd>Specify pod sections to include (or remove if negated) in the translation. See &quot;SECTION SPECIFICATIONS&quot; in Pod::Select for the format to use for <i>section-spec</i>. This option may be given multiple times on the command line.This is identical to the similar option in the &quot;podselect()&quot; command.</dd> 
<dt><b>-modify</b></dt> 
<dd>This option causes the output &quot;latex&quot; to be slightly modified from the input pod such that when a &quot;=head1 NAME&quot; is encountered a section is created containing the actual pod name (rather than <b>NAME</b>) and all subsequent &quot;=head1&quot; directives are treated as subsections. This has the advantage that the description of a module will be in its own section which is helpful for including module descriptions in documentation. Also forces &quot;latex&quot; label and index entries to be prefixed by the name of the module.</dd> 
<dt><b>-h1level</b></dt> 
<dd>Specifies the &quot;latex&quot; section that is equivalent to a &quot;H1&quot; pod directive. This is an integer between 0 and 5 with 0 equivalent to a &quot;latex&quot; chapter, 1 equivalent to a &quot;latex&quot; section etc. The default is 1 (&quot;H1&quot; equivalent to a latex section).</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exit.</dd> 
<dt><b>-man</b></dt> 
<dd>Print the manual page and exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print information messages as each document is processed.</dd> 
<dt><b>-preamble</b></dt> 
<dd>A user-supplied preamble for the LaTeX code. Multiple values are supported and appended in order separated by &quot;\n&quot;. See <b>-prefile</b> for reading the preamble from a file.</dd> 
<dt><b>-postamble</b></dt> 
<dd>A user supplied postamble for the LaTeX code. Multiple values are supported and appended in order separated by &quot;\n&quot;. See <b>-postfile</b> for reading the postamble from a file.</dd> 
<dt><b>-prefile</b></dt> 
<dd>A user-supplied preamble for the LaTeX code to be read from the named file. Multiple values are supported and appended in order. See <b>-preamble</b>.</dd> 
<dt><b>-postfile</b></dt> 
<dd>A user-supplied postamble for the LaTeX code to be read from the named file. Multiple values are supported and appended in order. See <b>-postamble</b>.</dd>
</dl> <h2>BUGS</h2>
<p>Known bugs are:</p>
<ul> <li>Cross references between documents are not resolved when multiple pod documents are converted into a single output &quot;latex&quot; file.</li> <li>Functions and variables are not automatically recognized and they will therefore not be marked up in any special way unless instructed by an explicit pod command.</li>
</ul> <h2>SEE ALSO</h2>
<p>Pod::LaTeX</p> <h2>AUTHOR</h2>
<p>Tim Jenness &lt;tjenness@cpan.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2000, 2003, 2004 Tim Jenness. All Rights Reserved.</p>

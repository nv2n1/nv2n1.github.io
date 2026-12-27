---
title: "regexp-assemble(1)"
name: "regexp-assemble"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regexp-assemble/"
description: "regexp-assemble – Assemble a list of regular expressions from a file"
---

<p>regexp-assemble – Assemble a list of regular expressions from a file</p> <h2>SYNOPSIS</h2>
<pre><code>  regexp-assemble -abcdfinprsStTuUvw file [...]</code></pre><h2>DESCRIPTION</h2>
<p>Assemble a list of regular expression either from standard input or a file, using the Regexp::Assemble module.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>look Ahead. Insert &quot;(?=...)&quot; zero-width lookahead assertions in the pattern, where necessary.</dd> 
<dt><b>-b</b></dt> 
<dd>Blank. Ignore blank lines.</dd> 
<dt><b>-c</b></dt> 
<dd>Comment. Basic comment filtering. Strip off perl/shell comments (&quot;\s*#.*$/&quot;).</dd> 
<dt><b>-d</b></dt> 
<dd>Debug. Turns on debugging output. See Regexp::Assemble for suitable values.</dd> 
<dt><b>-i</b></dt> 
<dd>Indent. Print the regular expression using and indent of n to display nesting. A.k.a pretty-printing. Implies -p.</dd> 
<dt><b>-n</b></dt> 
<dd>No newline. Do not print a newline after the pattern. Useful when interpolating the output into a templating system or similar.</dd> 
<dt><b>-p</b></dt> 
<dd>Print. Print the pattern. This is the default, however, it is required when the -t switch is enabled (because if you want to test patterns ordinarily you don't care what the the assembled pattern looks like).</dd> 
<dt><b>-r</b></dt> 
<dd>Reduce. The default behaviour is to reduce the assembled pattern. Enabling this switch causes the reduction algorithm to be switched off. This can help you determine how much reduction is performed.  <pre>  regexp-assemble pattern.file | wc
  # versus
  regexp-assemble -r pattern.file | wc
    </pre> </dd> 
<dt><b>-s</b></dt> 
<dd>Statistics. Print some statistics about the assembled pattern. The output is sent to STDERR (in order to allow the generated pattern to be redirected elsewhere).</dd> 
<dt><b>-S</b></dt> 
<dd>Statistics only. Like <b>-s</b>, except that the pattern itself is not output. Useful with <b>-d 8</b> to see the time taken.</dd> 
<dt><b>-t</b></dt> 
<dd>Test. Test the assembled expression against the contents of a file. Each line is read from the file and is matched against the pattern. Lines that fail to match are printed. In other words, no output is good output. In this mode of operation, error status is 1 in the case of a failure, 0 if all lines matched.</dd> 
<dt><b>-T</b></dt> 
<dd>Time. Print statistics on the time taken to reduce and assemble the pattern. (This is merely a lazy person's synonym for &quot;-d 8&quot;).</dd> 
<dt><b>-u</b></dt> 
<dd>Unique. Carp if duplicate patterns are found.</dd> 
<dt><b>-U</b></dt> 
<dd>Unroll. Transform &quot;a+&quot; <i>et al</i> into &quot;aa*&quot; (which may allow additional reductions).</dd> 
<dt><b>-v</b></dt> 
<dd>Version. Print the version of the regexp-assemble script.</dd> 
<dt><b>-w</b></dt> 
<dd>Word/Whole. When testing the contents of a file with &quot;-t&quot;, bracket the expression with &quot;^&quot; and &quot;$&quot; in order to match the whole word or line from the file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Will print out a summary of the problem if an added pattern causes the assembly to fail.</p> <h2>SEE ALSO</h2>
<p>Regexp::Assemble</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004-2008 David Landgren. All rights reserved.</p> <h2>LICENSE</h2>
<p>This script is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

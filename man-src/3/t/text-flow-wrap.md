---
title: "Text::Flow::Wrap(3)"
name: "text-flow-wrap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-flow-wrap/"
description: "Text::Flow::Wrap – Flexible word wrapping for not just ASCII output."
---

<p>Text::Flow::Wrap – Flexible word wrapping for not just ASCII output.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Flow::Wrap;
  
  # for regular ASCII usage ...
  my $wrapper = Text::Flow::Wrap-&gt;new(
      check_width =&gt; sub { length($_[0]) &lt; 70 },
  );
  
  # for non-ASCII usage ...
  my $wrapper = Text::Flow::Wrap-&gt;new(
      check_width =&gt; sub { $pdf-&gt;get_text_width($_[0]) &lt; 500 },
  );
  
  my $text = $wrapper-&gt;wrap($text);</code></pre><h2>DESCRIPTION</h2>
<p>The main purpose of this module is to provide text wrapping features without being tied down to ASCII based output and fixed-width fonts.</p>
<p>My needs were for sophisticated test control in PDF and GIF output formats in particular.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%params)</b></dt> 
<dd>This constructs a new Text::Flow::Wrap module whose %params set the values of the attributes listed below.</dd> 
<dt><b>wrap ($text)</b></dt> 
<dd>This method will accept a bunch of text, it will then return a new string which is wrapped to the expected width.</dd>
</dl> <h3>Attribute Accessors</h3>
<dl> 
<dt><b>check_width (\&amp;code)</b></dt> 
<dd>This attribute is required, and must be a CODE reference. This will be used to determine if the width of the text is appropriate. It will get as an argument, a string which is should check the width of. It should return a Boolean value, true if the string is not exceeded the max width and false if it has.</dd> 
<dt><b>line_break ($str)</b></dt> 
<dd>This is the line break character used when assembling and disassembling the text, it defaults to the newline character &quot;\n&quot;.</dd> 
<dt><b>paragraph_boundry ($str)</b></dt> 
<dd>This is the paragraph boundry marker used when disassembling the text, it defaults to the string &quot;\n&quot;.</dd> 
<dt><b>paragraph_break ($str)</b></dt> 
<dd>This is the paragraph breaker used when re-assembling the text, it defaults to the string &quot;\n\n&quot;.</dd> 
<dt><b>word_boundry ($str)</b></dt> 
<dd>This is the word boundry marker used when disassembling the text, it defaults to a single space character.</dd> 
<dt><b>word_break ($str)</b></dt> 
<dd>This is the paragraph breaker used when re-assembling the text, it defaults to a single space character.</dd>
</dl> <h3>Paragraph Disassembling</h3>
<p>These methods deal with breaking up the paragraphs into its parts, which can then be processed through the re-assembling methods.</p>
<p>These methods are mostly used internally, but more sophisticated tools might need to access them as well (see Text::Flow).</p>
<dl> 
<dt><b>disassemble_paragraph</b></dt> 
 
<dt><b>disassemble_paragraphs</b></dt> 

</dl> <h3>Paragraph Reassembling</h3>
<p>These methods deal with putting the paragraph parts back together after the disassembling methods have done thier work.</p>
<p>These methods are mostly used internally, but more sophisticated tools might need to access them as well (see Text::Flow)</p>
<dl> 
<dt><b>reassemble_paragraph</b></dt> 
 
<dt><b>reassemble_paragraphs</b></dt> 

</dl> <h3>Introspection</h3>
<dl> 
<dt><b>meta</b></dt> 
<dd>Returns the Moose meta object associated with this class.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

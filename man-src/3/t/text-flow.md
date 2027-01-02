---
title: "Text::Flow(3)"
name: "text-flow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-flow/"
description: "Text::Flow – Flexible text flowing and word wrapping for not just ASCII output."
---

<p>Text::Flow – Flexible text flowing and word wrapping for not just ASCII output.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Flow;
  
  # use it on ASCII text ...
  my $flow = Text::Flow-&gt;new(
      check_height =&gt; sub { 
          my $paras = shift; 
          sum(map { scalar @$_ } @$paras) &lt;= 10;
      },
      wrapper =&gt; Text::Flow::Wrap-&gt;new(
          check_width  =&gt; sub { length($_[0]) &lt; 70 }
      ),
  );
  
  my @sections = $flow-&gt;flow($text);
  
  # @sections will now be an array of strings, each string 
  # will contain no more than 10 lines of text each of which 
  # will be no longer then 70 characters long
  
  # or use it on text in a PDF file ...
  my $flow = Text::Flow-&gt;new(
      check_height =&gt; sub { 
          my $paras = shift; 
          (sum(map { scalar @$_ } @$paras) * $pdf-&gt;get_font_height) &lt; 200;
      },        
      wrapper =&gt; Text::Flow::Wrap-&gt;new(
          check_width =&gt; sub {
              my $string = shift;
              $pdf-&gt;get_string_width($string) &lt; 100
          },
      )
  );
  
  my @sections = $flow-&gt;flow($text);
  
  # @sections will now be an array of strings, each string 
  # will contain text which will fit within 200 pts and 
  # each line will be no longer then 100 pts wide</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a flexible way to wrap and flow text for both ASCII and non-ASCII outputs.</p> <h3>Another Text Wrap module!!?!?!</h3>
<p>The main purpose of this module is to provide text wrapping and flowing features without being tied down to ASCII based output and fixed-width fonts. My needs were for a more sophisticated text control in PDF and GIF output formats in particular.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%params)</b></dt> 
<dd>This constructs the new Text::Flow instance, and accepts parameters for the &quot;wrapper&quot; and &quot;check_height&quot; variables.</dd> 
<dt><b>wrapper (?$wrapper)</b></dt> 
<dd>This is the accessor for the internally help Text::Flow::Wrapper instance which is used by Text::Flow to wrap the individual lines.</dd> 
<dt><b>check_height</b></dt> 
<dd>This is the accessor for the CODE ref which is used to check the height of the current paragraph. It gets as an argument, an array-ref of paragraphs, each of which is also an array-ref of text lines. The most common usage is shown in the SYNOPSIS above, but you can really do anything you want with them. It is expected to return a Boolean value, true if the height is still okay, and false if the max height has been reached.</dd> 
<dt><b>flow ($text)</b></dt> 
<dd>This method preforms the text flowing. It returns an array of strings which can be treated as complete blocks of text. It will handle paragraph breaks and line breaks for you.</dd>
</dl> <h3>Introspection</h3>
<dl> 
<dt><b>meta</b></dt> 
<dd>Returns the Moose meta object associated with this class.</dd>
</dl> <h2>TODO</h2>
<p>I wanted to write some tests for using this with GD modules as well. I suppose we will have to wait until 0.02 for that.</p> <h2>SIMILAR MODULES</h2>
<p>There are a bunch of other text wrapping and flowing modules out there, but they are all meant for use in ASCII outout only. This just didn't work for my needs, so I wrote this one. If you need to wrap ASCII text and want to do it in a much simpler manner then this module provides, then I suggest checking out those modules. This module is specifically made for when those other modules are no longer powerful and flexible enough.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

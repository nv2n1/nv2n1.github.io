---
title: "HTML::Filter(3)"
name: "html-filter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-filter/"
description: "HTML::Filter – Filter HTML text through the parser"
---

<p>HTML::Filter – Filter HTML text through the parser</p> <h2>NOTE</h2>
<p><b>This module is deprecated.</b> The &quot;HTML::Parser&quot; now provides the functionally of &quot;HTML::Filter&quot; much more efficiently with the &quot;default&quot; handler.</p> <h2>SYNOPSIS</h2>
<pre><code> require HTML::Filter;
 $p = HTML::Filter-&gt;new-&gt;parse_file("index.html");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::Filter&quot; is an HTML parser that by default prints the original text of each HTML element (a slow version of <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) basically). The callback methods may be overridden to modify the filtering for some HTML elements and you can override <b>output()</b> method which is called to print the HTML text.</p>
<p>&quot;HTML::Filter&quot; is a subclass of &quot;HTML::Parser&quot;. This means that the document should be given to the parser by calling the $p-&gt;<b>parse()</b> or $p-&gt;<b>parse_file()</b> methods.</p> <h2>EXAMPLES</h2>
<p>The first example is a filter that will remove all comments from an HTML file. This is achieved by simply overriding the comment method to do nothing.</p>

<pre>  package CommentStripper;
  require HTML::Filter;
  @ISA=qw(HTML::Filter);
  sub comment { }  # ignore comments
</pre>
<p>The second example shows a filter that will remove any &lt;TABLE&gt;s found in the HTML file. We specialize the <b>start()</b> and <b>end()</b> methods to count table tags and then make output not happen when inside a table.</p>

<pre>  package TableStripper;
  require HTML::Filter;
  @ISA=qw(HTML::Filter);
  sub start
  {
     my $self = shift;
     $self-&gt;{table_seen}++ if $_[0] eq &quot;table&quot;;
     $self-&gt;SUPER::start(@_);
  }
  sub end
  {
     my $self = shift;
     $self-&gt;SUPER::end(@_);
     $self-&gt;{table_seen}-- if $_[0] eq &quot;table&quot;;
  }
  sub output
  {
      my $self = shift;
      unless ($self-&gt;{table_seen}) {
          $self-&gt;SUPER::output(@_);
      }
  }
</pre>
<p>If you want to collect the parsed text internally you might want to do something like this:</p>

<pre>  package FilterIntoString;
  require HTML::Filter;
  @ISA=qw(HTML::Filter);
  sub output { push(@{$_[0]-&gt;{fhtml}}, $_[1]) }
  sub filtered_html { join(&quot;&quot;, @{$_[0]-&gt;{fhtml}}) }
</pre> <h2>SEE ALSO</h2>
<p>HTML::Parser</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997-1999 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

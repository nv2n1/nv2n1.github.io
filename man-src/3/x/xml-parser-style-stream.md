---
title: "XML::Parser::Style::Stream(3)"
name: "xml-parser-style-stream"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-style-stream/"
description: "XML::Parser::Style::Stream – Stream style for XML::Parser"
---

<p>XML::Parser::Style::Stream – Stream style for XML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser;
  my $p = XML::Parser-&gt;new(Style =&gt; 'Stream', Pkg =&gt; 'MySubs');
  $p-&gt;parsefile('foo.xml');
  
  {
    package MySubs;
    
    sub StartTag {
      my ($e, $name) = @_;
      # do something with start tags
    }
    
    sub EndTag {
      my ($e, $name) = @_;
      # do something with end tags
    }
    
    sub Characters {
      my ($e, $data) = @_;
      # do something with text nodes
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This style uses the Pkg option to find subs in a given package to call for each event. If none of the subs that this style looks for is there, then the effect of parsing with this style is to print a canonical copy of the document without comments or declarations. All the subs receive as their 1st parameter the Expat instance for the document they're parsing.</p>
<p>It looks for the following routines:</p>
<ul> <li>StartDocument <p>Called at the start of the parse .</p> </li> <li>StartTag <p>Called for every start tag with a second parameter of the element type. The $_ variable will contain a copy of the tag and the %_ variable will contain attribute values supplied for that element.</p> </li> <li>EndTag <p>Called for every end tag with a second parameter of the element type. The $_ variable will contain a copy of the end tag.</p> </li> <li>Text <p>Called just before start or end tags with accumulated non-markup text in the $_ variable.</p> </li> <li>PI <p>Called for processing instructions. The $_ variable will contain a copy of the PI and the target and data are sent as 2nd and 3rd parameters respectively.</p> </li> <li>EndDocument <p>Called at conclusion of the parse.</p> </li>
</ul>

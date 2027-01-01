---
title: "CSS(3)"
name: "css"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css/"
description: "CSS – Object oriented access to Cascading Style Sheets (CSS)"
---

<p>CSS – Object oriented access to Cascading Style Sheets (CSS)</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;
  # create a CSS object with the default options  
  my $css = CSS-&gt;new();
  # create a CSS object with a specific parser
  my $css = CSS-&gt;new( { 'parser' =&gt; 'CSS::Parse::Lite' } );
  my $css = CSS-&gt;new( { 'parser' =&gt; 'CSS::Parse::Heavy' } );
  my $css = CSS-&gt;new( { 'parser' =&gt; 'CSS::Parse::Compiled' } );
  # create a CSS object with a specific adaptor
  my $css = CSS-&gt;new( { 'adaptor' =&gt; 'CSS::Adaptor' } );
  my $css = CSS-&gt;new( { 'adaptor' =&gt; 'CSS::Adaptor::Pretty' } );
  my $css = CSS-&gt;new( { 'adaptor' =&gt; 'CSS::Adaptor::Debug' } );
  # parse some CSS from a string
  $css-&gt;read_string( $css_data );
  $css-&gt;read_string( ( $css_data, $more_css_data ) );
  # parse some CSS from a file
  $css-&gt;read_file( 'my_file.css' );
  $css-&gt;read_file( ( 'my_file.css', 'my_other_file.css' ) );
  # output the CSS using the current adaptor
  print $css-&gt;output();
  # set a new adaptor and then output the CSS
  $css-&gt;set_adaptor( 'CSS::Adaptor::Foo' );
  print $css-&gt;output();
  # output the CSS using a tempory adaptor
  print $css-&gt;output( 'CSS::Adaptor::Bar' );
  # forget about the CSS we've already parsed
  $css-&gt;purge();</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used, along with a CSS::Parse::* module, to parse CSS data and represent it as a tree of objects. Using a CSS::Adaptor::* module, the CSS data tree can then be transformed into other formats.</p> <h2>NOTICE</h2>
<p>From version 1.00 of this module onwards, backwards compatibility is broken. This is due to large changes in the way data is parsed and then represented internally. Version 0.08 is still available on CPAN: &lt;http://search.cpan.org/author/IAMCAL/CSS-0.08/&gt;</p> <h2>TREE STRUCTURE</h2>
<p>The CSS object is the head of the tree. It contains a list of CSS::Style objects which each represent a CSS ruleset. Each of these objects contains a list of selectors and properties. Each selector is stored as a CSS::Selector object. Each property object is stored as a CSS::Property object and contains a list of values. These values are stored as CSS::Value objects.</p>

<pre>  foo, bar {
      baz: fop;
      woo: yay houpla;
  }
</pre>
<p>The above example would be represented as a single CSS::Style object. That object would then have two CSS::Selector objects representing 'foo' and 'bar'. It would also have two CSS::Property objects representing 'baz' and 'woo'. The 'baz' object then has a single child CSS::Value object for 'fop', whilst the 'woo' object has two child objects for 'yay' and 'houpla'.</p> <h2>METHODS</h2> <h3>CONSTRUCTOR</h3>
<dl> 
<dt>new() or &quot;new( { ..options.. } )&quot;</dt> 
<dd>An optional hash can contain arguments:  <pre>  parser        module to use as the CSS parser
  adaptor       adaptor to use for output
    </pre> </dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>read_file( $filename ) or read_file( @filenames )</dt> 
<dd>Read one or mores files and parse the CSS within them.</dd> 
<dt>read_string( $scalar ) or read_string( @strings )</dt> 
<dd>Read one or more strings and parse the CSS within them.</dd> 
<dt>output() or output( 'CSS::Adaptor::Foo' )</dt> 
<dd>Return a string representation of the CSS tree, using either the current adaptor or the specified one.</dd> 
<dt>set_adaptor( 'CSS::Adaptor::Bar' )</dt> 
<dd>Set the current adaptor for the CSS tree.</dd> 
<dt>purge()</dt> 
<dd>Forget all the objects in the CSS tree;</dd> 
<dt>get_style_by_selector( 'selector_name' )</dt> 
<dd>Returns the first CSS::Style object with the specified selector name attached. Returns zero on failure.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright (C) 2001-2002, Allen Day &lt;allenday@ucla.edu&gt;</p>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS::Style, CSS::Selector, CSS::Property, CSS::Value, CSS::Parse, CSS::Parse::Lite, CSS::Parse::Heavy, CSS::Parse::Compiled, CSS::Parse::PRDGrammar, CSS::Adaptor, CSS::Adaptor::Pretty, CSS::Adaptor::Debug, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>

---
title: "CSS::Adaptor(3)"
name: "css-adaptor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-adaptor/"
description: "CSS::Adaptor – Arbitrarily map CSS data for use in another context."
---

<p>CSS::Adaptor – Arbitrarily map CSS data for use in another context.</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;
  # create a CSS object with an adaptor
  my $css = new CSS({
       'adaptor' =&gt; 'CSS::Adaptor',
  });
  # load some CSS data
  $css-&gt;read_file( "my_file.css" );
  # change the adaptor
  $css-&gt;set_adaptor( "CSS::Adaptor::Pretty" );
  # output CSS object using the current adaptor
  print $css-&gt;output();</code></pre><h2>DESCRIPTION</h2>
<p>This class is used by CSS to translate a CSS object to a string. This allows CSS data to be easily mapped into other formats.</p>
<p>This documentation is for people who want to write their own CSS::Adaptor module. For usage information, see the documentation for CSS.</p> <h2>METHODS</h2> <h3>CONSTRUCTOR</h3>
<dl> 
<dt>new()</dt> 
<dd>Called without options.</dd>
</dl> <h3>FUNCTIONS</h3>
<dl> 
<dt>output_rule( $rule )</dt> 
<dd>returns a string containing a formatted CSS::Style object, passed as an object ref</dd> 
<dt>output_selectors( $selectors )</dt> 
<dd>returns a string containing a formatted list of CSS::Selector objects, passed as an array ref</dd> 
<dt>output_properties( $properties )</dt> 
<dd>returns a string containing a formatted list of CSS::Property objects, passed as an array ref</dd> 
<dt>output_values( $values )</dt> 
<dd>returns a string containing a formatted list of CSS::Value objects, passed as an array ref</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright (C) 2001-2002, Allen Day &lt;allenday@ucla.edu&gt;</p>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS</p>

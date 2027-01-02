---
title: "MouseX::NativeTraits::Str(3)"
name: "mousex-nativetraits-str"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mousex-nativetraits-str/"
description: "MouseX::NativeTraits::Str – Helper trait for Str attributes"
---

<p>MouseX::NativeTraits::Str – Helper trait for Str attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Mouse;
  has 'text' =&gt; (
      traits    =&gt; ['String'],
      is        =&gt; 'rw',
      isa       =&gt; 'Str',
      default   =&gt; q{},
      handles   =&gt; {
          add_text     =&gt; 'append',
          replace_text =&gt; 'replace',
      },
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;add_text("foo"); # same as $page-&gt;text($page-&gt;text . "foo");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple string attribute, to which mutating string operations can be applied more easily (no need to make an lvalue attribute metaclass or use temporary variables). Additional methods are provided for completion.</p> <h2>PROVIDED METHODS</h2>
<p>These methods are implemented in MouseX::NativeTraits::MethodProvider::Str. It is important to note that all those methods do in place modification of the value stored in the attribute.</p>
<dl> 
<dt><b>inc</b></dt> 
<dd>Increments the value stored in this slot using the magical string autoincrement operator. Note that Perl doesn't provide analogous behavior in &quot;--&quot;, so &quot;dec&quot; is not available.</dd> 
<dt><b>append($string)</b></dt> 
<dd>Append a string, like &quot;.=&quot;.</dd> 
<dt><b>prepend($string)</b></dt> 
<dd>Prepend a string.</dd> 
<dt><b>replace($pattern, </b><b>$replacement</b><b>)</b></dt> 
<dd>Performs a regexp substitution (&quot;s&quot; in perlop). A code references will be accepted for the replacement, causing the regexp to be modified with a single &quot;e&quot;. &quot;/smxi&quot; can be applied using the &quot;qr&quot; operator.</dd> 
<dt><b>replace($pattern, </b><b>$replacement</b><b>)</b></dt> 
<dd>Performs a regexp substitution (&quot;s&quot; in perlop) with the &quot;g&quot; flag. A code references will be accepted for the replacement, causing the regexp to be modified with a single &quot;e&quot;. &quot;/smxi&quot; can be applied using the &quot;qr&quot; operator.</dd> 
<dt><b>match($pattern)</b></dt> 
<dd>Like &quot;replace&quot; but without the replacement. Provided mostly for completeness.</dd> 
<dt><b>chop</b></dt> 
<dd>&quot;chop&quot; in perlfunc</dd> 
<dt><b>chomp</b></dt> 
<dd>&quot;chomp&quot; in perlfunc</dd> 
<dt><b>clear</b></dt> 
<dd>Sets the string to the empty string (not the value passed to &quot;default&quot;).</dd> 
<dt><b>length</b></dt> 
<dd>&quot;length&quot; in perlfunc</dd> 
<dt><b>substr</b></dt> 
<dd>&quot;substr&quot; in perlfunc. We go to some lengths to match the different functionality based on &quot;substr&quot;'s arity.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>meta</b></dt> 
 
<dt><b>method_provider_class</b></dt> 
 
<dt><b>helper_type</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>MouseX::NativeTraits</p>

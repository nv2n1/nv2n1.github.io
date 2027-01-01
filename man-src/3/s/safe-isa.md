---
title: "Safe::Isa(3)"
name: "safe-isa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-safe-isa/"
description: "Safe::Isa – Call isa, can, does and DOES safely on things that may not be objects"
---

<p>Safe::Isa – Call isa, can, does and DOES safely on things that may not be objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  
  { package Foo; sub new { bless({}, $_[0]) } }
  { package Bar; our @ISA = qw(Foo); sub bar { 1 } }
  
  my $foo = Foo-&gt;new;
  my $bar = Bar-&gt;new;
  my $blam = [ 42 ];
  
  # basic isa usage -
  
  $foo-&gt;isa('Foo');  # true
  $bar-&gt;isa('Foo');  # true
  $blam-&gt;isa('Foo'); # BOOM
  
  $foo-&gt;can('bar');  # false
  $bar-&gt;can('bar');  # true
  $blam-&gt;can('bar'); # BOOM
  
  # Safe::Isa usage -
  
  use Safe::Isa;
  
  $foo-&gt;$_isa('Foo');  # true
  $bar-&gt;$_isa('Foo');  # true
  $blam-&gt;$_isa('Foo'); # false, no boom today
  
  $foo-&gt;$_can('bar');  # false
  $bar-&gt;$_can('bar');  # true
  $blam-&gt;$_can('bar'); # false, no boom today</code></pre><p>Similarly:</p><pre><code>  $maybe_an_object-&gt;$_does('RoleName'); # true or false, no boom today
  $maybe_an_object-&gt;$_DOES('RoleName'); # true or false, no boom today</code></pre><p>And just in case we missed a method or two:</p><pre><code>  $maybe_an_object-&gt;$_call_if_object(name =&gt; @args);
  $maybe_an_object-&gt;$_call_if_can(name =&gt; @args);</code></pre><p>Or to re-use a previous example for purposes of explication:</p><pre><code>  $foo-&gt;$_call_if_object(isa =&gt; 'Foo');  # true
  $bar-&gt;$_call_if_object(isa =&gt; 'Foo');  # true
  $blam-&gt;$_call_if_object(isa =&gt; 'Foo'); # false, no boom today</code></pre><h2>DESCRIPTION</h2>
<p>How many times have you found yourself writing:</p>

<pre>  if ($obj-&gt;isa('Something')) {
</pre>
<p>and then shortly afterwards cursing and changing it to:</p>

<pre>  if (Scalar::Util::blessed($obj) and $obj-&gt;isa('Something')) {
</pre>
<p>Right. That's why this module exists.</p>
<p>Since perl allows us to provide a subroutine reference or a method name to the -&gt; operator when used as a method call, and a subroutine doesn't require the invocant to actually be an object, we can create safe versions of isa, can and friends by using a subroutine reference that only tries to call the method if it's used on an object. So:</p>

<pre>  my $isa_Foo = $maybe_an_object-&gt;$_call_if_object(isa =&gt; 'Foo');
</pre>
<p>is equivalent to</p>

<pre>  my $isa_Foo = do {
    if (Scalar::Util::blessed($maybe_an_object)) {
      $maybe_an_object-&gt;isa('Foo');
    } else {
      undef;
    }
  };
</pre>
<p>Note that we don't handle trying class names, because many things are valid class names that you might not want to treat as one (like say &quot;Matt&quot;) - the &quot;is_module_name&quot; function from Module::Runtime is a good way to check for something you might be able to call methods on if you want to do that.</p>
<p>We are careful to make sure that scalar/list context is preserved for the method that is eventually called.</p> <h2>EXPORTS</h2> <h3>$_isa</h3>
<pre>  $maybe_an_object-&gt;$_isa('Foo');
</pre>
<p>If called on an object, calls &quot;isa&quot; on it and returns the result, otherwise returns nothing.</p> <h3>$_can</h3>
<pre>  $maybe_an_object-&gt;$_can('Foo');
</pre>
<p>If called on an object, calls &quot;can&quot; on it and returns the result, otherwise returns nothing.</p> <h3>$_does</h3>
<pre>  $maybe_an_object-&gt;$_does('Foo');
</pre>
<p>If called on an object, calls &quot;does&quot; on it and returns the result, otherwise returns nothing. If the &quot;does&quot; method does not exist, returns nothing rather than failing.</p> <h3>$_DOES</h3>
<pre>  $maybe_an_object-&gt;$_DOES('Foo');
</pre>
<p>If called on an object, calls &quot;DOES&quot; on it and returns the result, otherwise returns nothing. On perl versions prior to 5.10.0, the built in core &quot;DOES&quot; method doesn't exist. If the method doesn't exist, this will fall back to calling &quot;isa&quot; just like the core &quot;DOES&quot; method.</p> <h3>$_call_if_object</h3>
<pre>  $maybe_an_object-&gt;$_call_if_object(method_name =&gt; @args);
</pre>
<p>If called on an object, calls &quot;method_name&quot; on it and returns the result, otherwise returns nothing.</p> <h3>$_call_if_can</h3>
<pre>  $maybe_an_object-&gt;$_call_if_can(name =&gt; @args);
</pre>
<p>If called on an object, calls &quot;can&quot; on it; if that returns true, then calls &quot;method_name&quot; on it and returns the result; if any condition is false returns nothing.</p> <h2>SEE ALSO</h2>
<p>I gave a lightning talk on this module (and curry and Import::Into) at YAPC::NA 2013 &lt;https://www.youtube.com/watch?v=wFXWV2yY7gE&amp;t=46m05s&gt;.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>None yet. Well volunteered? :)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012 the Safe::Isa &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>

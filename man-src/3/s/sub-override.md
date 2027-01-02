---
title: "Sub::Override(3)"
name: "sub-override"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-override/"
description: "Sub::Override – Perl extension for easily overriding subroutines"
---

<p>Sub::Override – Perl extension for easily overriding subroutines</p> <h2>VERSION</h2>
<p>0.12</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sub::Override;
  sub foo { 'original sub' };
  print foo(); # prints 'original sub'
  my $override = Sub::Override-&gt;new( foo =&gt; sub { 'overridden sub' } );
  print foo(); # prints 'overridden sub'
  $override-&gt;restore;
  print foo(); # prints 'original sub'</code></pre><h2>DESCRIPTION</h2> <h3>The Problem</h3>
<p>Sometimes subroutines need to be overridden. In fact, your author does this frequently for tests. Particularly when testing, using a Mock Object can be overkill when all you want to do is override one tiny, little function.</p>
<p>Overriding a subroutine is often done with syntax similar to the following.</p>

<pre> {
   local *Some::sub = sub {'some behavior'};
   # do something
 }
 # original subroutine behavior restored
</pre>
<p>This has a few problems.</p>

<pre> {
   local *Get::some_feild = { 'some behavior' };
   # do something
 }
</pre>
<p>In the above example, not only have we probably misspelled the subroutine name, but even if there had been a subroutine with that name, we haven't overridden it. These two bugs can be subtle to detect.</p>
<p>Further, if we're attempting to localize the effect by placing this code in a block, the entire construct is cumbersome.</p>
<p>Hook::LexWrap also allows us to override sub behavior, but I can never remember the exact syntax.</p> <h3>An easier way to replace subroutines</h3>
<p>Instead, &quot;Sub::Override&quot; allows the programmer to simply name the sub to replace and to supply a sub to replace it with.</p>

<pre>  my $override = Sub::Override-&gt;new('Some::sub', sub {'new data'});
  # which is equivalent to:
  my $override = Sub::Override-&gt;new;
  $override-&gt;replace('Some::sub', sub { 'new data' });
</pre>
<p>You can replace multiple subroutines, if needed:</p>

<pre>  $override-&gt;replace('Some::sub1', sub { 'new data1' });
  $override-&gt;replace('Some::sub2', sub { 'new data2' });
  $override-&gt;replace('Some::sub3', sub { 'new data3' });
</pre>
<p>If replacing the subroutine succeeds, the object is returned. This allows the programmer to chain the calls, if this style of programming is preferred:</p>

<pre>  $override-&gt;replace('Some::sub1', sub { 'new data1' })
           -&gt;replace('Some::sub2', sub { 'new data2' })
           -&gt;replace('Some::sub3', sub { 'new data3' });
</pre>
<p>If the subroutine has a prototype, the new subroutine should be declared with same prototype as original one:</p>

<pre>  $override-&gt;replace('Some::sub_with_proto', sub ($$) { ($_[0], $_ [1]) });
</pre>
<p>A subroutine may be replaced as many times as desired. This is most useful when testing how code behaves with multiple conditions.</p>

<pre>  $override-&gt;replace('Some::thing', sub { 0 });
  is($object-&gt;foo, 'wibble', 'wibble is returned if Some::thing is false');
  $override-&gt;replace('Some::thing', sub { 1 });
  is($object-&gt;foo, 'puppies', 'puppies are returned if Some::thing is true');
</pre> <h3>Injecting a subroutine</h3>
<p>If you want to inject a subroutine into a package, you can use the inject() method. This is identical to replace(), except that it requires that the subroutine does not exist:</p>

<pre>  $override-&gt;inject('Some::sub', sub {'new data'});
</pre>
<p>This is useful if you want to add a subroutine to a package that doesn't already have it.</p>
<p>If you attempt to inject a subroutine that already exists, an exception will be thrown.</p>

<pre>  $override-&gt;inject('Some::sub', sub {'new data'}); # works
  $override-&gt;inject('Some::sub', sub {'new data'}); # throws an exception
</pre>
<p>Calling restore() or allowing the $override to go out of scope will remove the injected subroutine.</p>

<pre>  $override-&gt;inject('Some::sub', sub {'new data'});
  $override-&gt;restore('Some::sub'); # removes the injected subroutine
</pre> <h3>Inheriting a subroutine</h3>
<p>Similar to 'inject', 'inherit' will only allow you to create a new subroutine on a child object that inherits the routine from the parent, and doesn't exist in the child:</p>

<pre>  package Parent;
  sub foo {}
  sub bar {}
  package Child;
  use parent 'Parent';
  sub foo {}
</pre>
<p>'Inherit' will allow you to set up a new 'Child::bar' subroutine since it is inherited from Parent. Attempting to 'inherit' 'Child::foo' will result in an exception being thrown since 'foo' already exists in Child. Similarly, attempting to 'inherit' new subroutine 'something' in Child will also result in an exception since it doesn't exist in Parent and won't be inherited by Child.</p> <h3>Wrapping a subroutine</h3>
<p>There may be times when you want to 'conditionally' replace a subroutine - for example, to override the original subroutine only if certain args are passed. For this you can specify &quot;wrap&quot; instead of &quot;replace&quot;. &quot;wrap&quot; is identical to &quot;replace&quot;, except the original subroutine is passed as the first arg to your new subroutine. You can call the original sub via 'shift-&gt;(@_)':</p>

<pre>  $override-&gt;wrap('Some::sub',
    sub {
      my ($old_sub, @args) = @_;
      return 1 if $args[0];
      return $old_sub-&gt;(@args);
    }
  );
</pre> <h3>Restoring subroutines</h3>
<p>If the object falls out of scope, the original subs are restored. However, if you need to restore a subroutine early, just use the restore() method:</p>

<pre>  my $override = Sub::Override-&gt;new('Some::sub', sub {'new data'});
  # do stuff
  $override-&gt;restore;
</pre>
<p>Which is somewhat equivalent to:</p>

<pre>  {
    my $override = Sub::Override-&gt;new('Some::sub', sub {'new data'});
    # do stuff
  }
</pre>
<p>If you have overridden more than one subroutine with an override object, you will have to explicitly name the subroutine you wish to restore:</p>

<pre>  $override-&gt;restore('This::sub');
</pre>
<p>Note restore() will always restore the original behavior of the subroutine no matter how many times you have overridden it.</p> <h3>Which package is the subroutine in?</h3>
<p>Ordinarily, you want to fully qualify the subroutine by including the package name. However, failure to fully qualify the subroutine name will assume the current package.</p>

<pre>  package Foo;
  use Sub::Override;
  sub foo { 23 };
  my $override = Sub::Override-&gt;new( foo =&gt; sub { 42 } ); # assumes Foo::foo
  print foo(); # prints 42
  $override-&gt;restore;
  print foo(); # prints 23
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $sub = Sub::Override-&gt;new;
  my $sub = Sub::Override-&gt;new($sub_name, $sub_ref);
</pre>
<p>Creates a new &quot;Sub::Override&quot; instance. Optionally, you may override a subroutine while creating a new object.</p> <h3>replace</h3>
<pre> $sub-&gt;replace($sub_name, $sub_body);
</pre>
<p>Temporarily replaces a subroutine with another subroutine. Returns the instance, so chaining the method is allowed:</p>

<pre> $sub-&gt;replace($sub_name, $sub_body)
     -&gt;replace($another_sub, $another_body);
</pre>
<p>This method will &quot;croak&quot; if the subroutine to be replaced does not exist.</p> <h3>override</h3>
<pre> my $sub = Sub::Override-&gt;new;
 $sub-&gt;override($sub_name, $sub_body);
</pre>
<p>&quot;override&quot; is an alternate name for &quot;replace&quot;. They are the same method.</p> <h3>inject</h3>
<pre> $sub-&gt;inject($sub_name, $sub_body);
</pre>
<p>Temporarily injects a subroutine into a package. Returns the instance, so chaining the method is allowed:</p>

<pre> $sub-&gt;inject($sub_name, $sub_body)
     -&gt;inject($another_sub, $another_body);
</pre> <h3>inherit</h3>
<pre> $sub-&gt;inherit($sub_name, $sub_body);
</pre>
<p>Checks that the subroutine exists in a parent class, but not in the current class, and injects it into the current class to inherit the parent's version.</p> <h3>restore</h3>
<pre> $sub-&gt;restore($sub_name);
</pre>
<p>Restores the previous behavior of the subroutine. This will happen automatically if the &quot;Sub::Override&quot; object falls out of scope.</p> <h3>wrap</h3>
<pre> $sub-&gt;wrap($sub_name, $sub_body);
</pre>
<p>Temporarily wraps a subroutine with another subroutine. The original subroutine is passed as the first arg to the new subroutine.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>CAVEATS</h2>
<p>If you need to override the same sub several times do not create a new &quot;Sub::Override&quot; object, but instead always reuse the existing one and call &quot;replace&quot; on it. Creating a new object to override the same sub will result in weird behavior.</p>

<pre> # Do not do this!
 my $sub_first = Sub::Override-&gt;new( 'Foo:bar' =&gt; sub { 'first' } );
 my $sub_second = Sub::Override-&gt;new( 'Foo::bar' =&gt; sub { 'second' } );
 # Do not do this either!
 my $sub = Sub::Override-&gt;new( 'Foo::bar' =&gt; sub { 'first' } );
 $sub = Sub::Override-&gt;new( 'Foo::bar' =&gt; sub { 'second' } );
</pre>
<p>Both of those usages could result in of your subs being lost, depending on the order in which you restore them.</p>
<p>Instead, call &quot;replace&quot; on the existing $sub.</p>

<pre> my $sub = Sub::Override-&gt;new( 'Foo::bar' =&gt; sub { 'first' } );
 $sub-&gt;replace( 'Foo::bar' =&gt; sub { 'second' } );
</pre> <h2>BUGS</h2>
<p>Probably. Tell me about 'em.</p> <h2>SEE ALSO</h2>
<ul> <li>Hook::LexWrap -- can also override subs, but with different capabilities</li> <li>Test::MockObject -- use this if you need to alter an entire class</li>
</ul> <h2>MAINTAINER</h2>
<p>Robin Murray (mvsjes2 on github)</p> <h2>AUTHOR</h2>
<p>Curtis &quot;Ovid&quot; Poe, &quot;&lt;ovid [at] cpan [dot] org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004-2013 by Curtis &quot;Ovid&quot; Poe</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>

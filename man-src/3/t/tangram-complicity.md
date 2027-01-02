---
title: "Tangram::Complicity(3)"
name: "tangram-complicity"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-complicity/"
description: "Tangram::Complicity – How to make Tangram-friendly classes"
---

<p>Tangram::Complicity – How to make Tangram-friendly classes</p> <h2>SYNOPSIS</h2>
<pre><code>  package YourNastyXSClass;
  sub px_freeze {
      return [ (shift)-&gt;gimme_as_perl ];
  }
  sub px_thaw {
      my $class = shift;
      my $self = $class-&gt;new( @_ );
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p><b>Tangram::Complicity</b> does not exist. To make matters worse, it isn't even implemented. This page is a big FIXME for the code it refers to. This page merely documents the API that classes must implement to be safely stored by &quot;Tangram::Type::Dump::flatten&quot;.</p>
<p>Note that to avoid unnecessary copying of memory structures from A to B, this method operates &quot;in-place&quot;.</p>
<p>So, therefore it is necessary for the reference type used in the return value, to be the same as the one in the real object. This is explained later under &quot;reftype mismatch&quot;.</p>
<p>So - for instance, for Set::Object objects, which have a &quot;px_freeze&quot; method of:</p>

<pre>  sub px_freeze {
      my $self = shift;
      return $self-&gt;members;
  }
  sub px_thaw {
      my $class = shift;
      return $class-&gt;new(@_);
  }
</pre>
<p>[ note: This differs from the Storable API (&quot;STORABLE_freeze&quot; and &quot;STORABLE_thaw&quot;). This interface is actually reasonably sane - the Storable API required custom XS magic for Set::Object, for instance. Which has been implemented, but we've learned the lesson now :) ]</p>
<p>In essence, the &quot;px_freeze&quot; method means &quot;marshall yourself to pure Perl data types&quot;. Note that different serialisation tools will treat ties, overload and magic remaining on the structure in their own way - so, create your own type of magic (a la Pixie::Info) if you really want to hang out-of-band information off them.</p> <h3>reftype mismatch</h3>
<p>If you get a &quot;reftype mismatch&quot; error, it is because your <b>YourClass-&gt;px_thaw</b> function returned a different type of reference than the one that was passed to store to <b>YourClass-&gt;px_freeze</b>.</p>
<p>This restriction only applies to the return value of the constructor &quot;px_thaw&quot;, so this is usually fine. The return value from &quot;px_freeze&quot; will be wrapped in a (blessed) container of the correct reference type, regardless of its return type.</p>
<p>ie. your function is called as:</p>

<pre>   %{ $object } = %{ YourClass-&gt;px_thaw(@icicle) };
   @{ $object } = @{ YourClass-&gt;px_thaw(@icicle) };
   ${ $object } = ${ YourClass-&gt;px_thaw(@icicle) };
   *{ $object } = *{ YourClass-&gt;px_thaw(@icicle) };
   my $tmp = YourClass-&gt;px_thaw(@icicle);
   $object = sub { goto $tmp };
</pre>
<p>This is an analogy, no temporary object is actually used in the scalar case, for instance; due to the use of tie.</p>
<p>The reason for this is to allow for circular and back-references in the data structure; those references that point back point to the real blessed object, so to avoid the overhead of a two-pass algorithm, this restriction is made. This is why the value is passed into STORABLE_thaw as $_[0]. For most people, it won't make a difference.</p>
<p>However, it <i>does</i> have the nasty side effect that serialisers that can't handle all types of pure Perl data structures (such as, all current versions of YAML) are unable to store blessed scalars (eg, Set::Object's).</p>

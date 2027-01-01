---
title: "Moose::Cookbook::Meta::Labeled_AttributeTrait(3)"
name: "moose-cookbook-meta-labeled_attributetrait"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-meta-labeled_attributetrait/"
description: "Moose::Cookbook::Meta::Labeled_AttributeTrait – Labels implemented via attribute traits"
---

<p>Moose::Cookbook::Meta::Labeled_AttributeTrait – Labels implemented via attribute traits</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Meta::Attribute::Trait::Labeled;
  use Moose::Role;
  Moose::Util::meta_attribute_alias('Labeled');
  has label =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'Str',
      predicate =&gt; 'has_label',
  );
  package MyApp::Website;
  use Moose;
  has url =&gt; (
      traits =&gt; [qw/Labeled/],
      is     =&gt; 'rw',
      isa    =&gt; 'Str',
      label  =&gt; "The site's URL",
  );
  has name =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );
  sub dump {
      my $self = shift;
      my $meta = $self-&gt;meta;
      my $dump = '';
      for my $attribute ( map { $meta-&gt;get_attribute($_) }
          sort $meta-&gt;get_attribute_list ) {
          if (   $attribute-&gt;does('MyApp::Meta::Attribute::Trait::Labeled')
              &amp;&amp; $attribute-&gt;has_label ) {
              $dump .= $attribute-&gt;label;
          }
          else {
              $dump .= $attribute-&gt;name;
          }
          my $reader = $attribute-&gt;get_read_method;
          $dump .= ": " . $self-&gt;$reader . "\n";
      }
      return $dump;
  }
  package main;
  my $app = MyApp::Website-&gt;new( url =&gt; "http://google.com", name =&gt; "Google" );</code></pre><h2>SUMMARY</h2>
<p>In this recipe, we begin to delve into the wonder of meta-programming. Some readers may scoff and claim that this is the arena of only the most twisted Moose developers. Absolutely not! Any sufficiently twisted developer can benefit greatly from going more meta.</p>
<p>Our goal is to allow each attribute to have a human-readable &quot;label&quot; attached to it. Such labels would be used when showing data to an end user. In this recipe we label the &quot;url&quot; attribute with &quot;The site's URL&quot; and create a simple method showing how to use that label.</p> <h2>META-ATTRIBUTE OBJECTS</h2>
<p>All the attributes of a Moose-based object are actually objects themselves. These objects have methods and attributes. Let's look at a concrete example.</p>

<pre>  has 'x' =&gt; ( isa =&gt; 'Int', is =&gt; 'ro' );
  has 'y' =&gt; ( isa =&gt; 'Int', is =&gt; 'rw' );
</pre>
<p>Internally, the metaclass for &quot;Point&quot; has two Moose::Meta::Attribute objects. There are several methods for getting meta-attributes out of a metaclass, one of which is &quot;get_attribute_list&quot;. This method is called on the metaclass object.</p>
<p>The &quot;get_attribute_list&quot; method returns a list of attribute names. You can then use &quot;get_attribute&quot; to get the Moose::Meta::Attribute object itself.</p>
<p>Once you have this meta-attribute object, you can call methods on it like this:</p>

<pre>  print $point-&gt;meta-&gt;get_attribute('x')-&gt;type_constraint;
     =&gt; Int
</pre>
<p>To add a label to our attributes there are two steps. First, we need a new attribute metaclass trait that can store a label for an attribute. Second, we need to apply that trait to our attributes.</p> <h2>TRAITS</h2>
<p>Roles that apply to metaclasses have a special name: traits. Don't let the change in nomenclature fool you, <b>traits are just roles</b>.</p>
<p>&quot;has&quot; in Moose allows you to pass a &quot;traits&quot; parameter for an attribute. This parameter takes a list of trait names which are composed into an anonymous metaclass, and that anonymous metaclass is used for the attribute.</p>
<p>Yes, we still have lots of metaclasses in the background, but they're managed by Moose for you.</p>
<p>Traits can do anything roles can do. They can add or refine attributes, wrap methods, provide more methods, define an interface, etc. The only difference is that you're now changing the attribute metaclass instead of a user-level class.</p> <h2>DISSECTION</h2>
<p>We start by creating a package for our trait.</p>

<pre>  package MyApp::Meta::Attribute::Trait::Labeled;
  use Moose::Role;
  has label =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'Str',
      predicate =&gt; 'has_label',
  );
</pre>
<p>You can see that a trait is just a Moose::Role. In this case, our role contains a single attribute, &quot;label&quot;. Any attribute which does this trait will now have a label.</p>
<p>We also register our trait with Moose:</p>

<pre>  Moose::Util::meta_attribute_alias('Labeled');
</pre>
<p>This allows Moose to find our trait by the short name &quot;Labeled&quot; when passed to the &quot;traits&quot; attribute option, rather than requiring the full package name to be specified.</p>
<p>Finally, we pass our trait when defining an attribute:</p>

<pre>  has url =&gt; (
      traits =&gt; [qw/Labeled/],
      is     =&gt; 'rw',
      isa    =&gt; 'Str',
      label  =&gt; &quot;The site's URL&quot;,
  );
</pre>
<p>The &quot;traits&quot; parameter contains a list of trait names. Moose will build an anonymous attribute metaclass from these traits and use it for this attribute.</p>
<p>The reason that we can pass the name &quot;Labeled&quot;, instead of &quot;MyApp::Meta::Attribute::Trait::Labeled&quot;, is because of the &quot;register_implementation&quot; code we touched on previously.</p>
<p>When you pass a metaclass to &quot;has&quot;, it will take the name you provide and prefix it with &quot;Moose::Meta::Attribute::Custom::Trait::&quot;. Then it calls &quot;register_implementation&quot; in the package. In this case, that means Moose ends up calling &quot;register_implementation&quot; from &quot;Moose::Meta::Attribute::Custom::Trait::Labeled&quot;.</p>
<p>If this function exists, it should return the <i>real</i> trait's package name. This is exactly what our code does, returning &quot;MyApp::Meta::Attribute::Trait::Labeled&quot;. This is a little convoluted, and if you don't like it, you can always use the fully-qualified name.</p>
<p>We can access this meta-attribute and its label like this:</p>

<pre>  $website-&gt;meta-&gt;get_attribute('url')-&gt;label()
  MyApp::Website-&gt;meta-&gt;get_attribute('url')-&gt;label()
</pre>
<p>We also have a regular attribute, &quot;name&quot;:</p>

<pre>  has name =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );
</pre>
<p>Finally, we have a &quot;dump&quot; method, which creates a human-readable representation of a &quot;MyApp::Website&quot; object. It will use an attribute's label if it has one.</p>

<pre>  sub dump {
      my $self = shift;
      my $meta = $self-&gt;meta;
      my $dump = '';
      for my $attribute ( map { $meta-&gt;get_attribute($_) }
          sort $meta-&gt;get_attribute_list ) {
          if (   $attribute-&gt;does('MyApp::Meta::Attribute::Trait::Labeled')
              &amp;&amp; $attribute-&gt;has_label ) {
              $dump .= $attribute-&gt;label;
          }
</pre>
<p>This is a bit of defensive code. We cannot depend on every meta-attribute having a label. Even if we define one for every attribute in our class, a subclass may neglect to do so. Or a superclass could add an attribute without a label.</p>
<p>We also check that the attribute has a label using the predicate we defined. We could instead make the label &quot;required&quot;. If we have a label, we use it, otherwise we use the attribute name:</p>

<pre>          else {
              $dump .= $attribute-&gt;name;
          }
          my $reader = $attribute-&gt;get_read_method;
          $dump .= &quot;: &quot; . $self-&gt;$reader . &quot;\n&quot;;
      }
      return $dump;
  }
</pre>
<p>The &quot;get_read_method&quot; is part of the Moose::Meta::Attribute API. It returns the name of a method that can read the attribute's value, <i>when</i> <i>called on the real object</i> (don't call this on the meta-attribute).</p> <h2>CONCLUSION</h2>
<p>You might wonder why you'd bother with all this. You could just hardcode &quot;The Site's URL&quot; in the &quot;dump&quot; method. But we want to avoid repetition. If you need the label once, you may need it elsewhere, maybe in the &quot;as_form&quot; method you write next.</p>
<p>Associating a label with an attribute just makes sense! The label is a piece of information <i>about</i> the attribute.</p>
<p>It's also important to realize that this was a trivial example. You can make much more powerful metaclasses that <i>do</i> things, as opposed to just storing some more information. For example, you could implement a metaclass that expires attributes after a certain amount of time:</p>

<pre>   has site_cache =&gt; (
       traits        =&gt; ['TimedExpiry'],
       expires_after =&gt; { hours =&gt; 1 },
       refresh_with  =&gt; sub { get( $_[0]-&gt;url ) },
       isa           =&gt; 'Str',
       is            =&gt; 'ro',
   );
</pre>
<p>The sky's the limit!</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Class::Type::Enum(3)"
name: "class-type-enum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-type-enum/"
description: "Class::Type::Enum – Build Enum-like classes"
---

<p>Class::Type::Enum – Build Enum-like classes</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>  package Toast::Status {
    use Class::Type::Enum values =&gt; ['bread', 'toasting', 'toast', 'burnt'];
  }
  package Toast {
    use Moo;
    has status =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; Toast::Status-&gt;type_constraint,
      coerce  =&gt; 1,
      handles =&gt; [ Toast::Status-&gt;list_is_methods ],
    );
  }
  my @toast = map { Toast-&gt;new(status =&gt; $_) } qw( toast burnt bread bread toasting toast );
  my @trashcan = grep { $_-&gt;is_burnt } @toast;
  my @plate    = grep { $_-&gt;is_toast } @toast;
  my $ready_status   = Toast::Status-&gt;new('toast');
  my @eventual_toast = grep { $_-&gt;status &lt; $ready_status } @toast;
  # or:
  @eventual_toast = grep { $_-&gt;status lt 'toast' } @toast;
  # or:
  @eventual_toast = grep { $_-&gt;status-&gt;none('toast', 'burnt') } @toast;</code></pre><h2>DESCRIPTION</h2>
<p>Class::Type::Enum is a class builder for type-like classes to represent your enumerated values. In particular, it was built to scratch an itch with DBIx::Class value inflation.</p>
<p>I wouldn't consider the interface stable yet; I'd love feedback on this dist.</p>
<p>When &quot;use&quot;ing Class::Type::Enum:</p>
<dl> 
<dt>•</dt> 
<dd>Required:</dd>
</dl> <dl> 
<dt>values =&gt; [@symbols]</dt> 
<dd>The list of symbolic values in your enum, in ascending order if relevant.</dd> 
<dt>values =&gt; {symbol =&gt; ordinal, ...}</dt> 
<dd>The list of symbols and ordinal values in your enum. There is no check that a given ordinal isn't reused.</dd>
</dl>  <h3>Custom Ordinal Values</h3>
<p>If you'd like to build an enum that works like a bitfield or some other custom setup, you need only pass a more explicit hashref to Class::Type::Enum.</p>

<pre>  package BitField {
    use Class::Type::Enum values =&gt; {
      READ    =&gt; 1,
      WRITE   =&gt; 2,
      EXECUTE =&gt; 4,
    };
  }
</pre> <h2>METHODS</h2> <h3>$class-&gt;import(values =&gt; ...)</h3>
<p>Sets up the consuming class as a subclass of Class::Type::Enum and installs functions that are unique to the class.</p> <h3>$class-&gt;new($value)</h3>
<p>Your basic constructor, expects only a value corresponding to a symbol in the enum type. Also works as an instance method for enums of the same class.</p> <h3>$class-&gt;inflate_symbol($symbol)</h3>
<p>Does the actual work of &quot;$class-&gt;new($value)&quot;, also used when inflating values for DBIx::Class::InflateColumn::ClassTypeEnum.</p> <h3>$class-&gt;inflate_ordinal($ord)</h3>
<p>Used when inflating ordinal values for DBIx::Class::InflateColumn::ClassTypeEnum or if you need to work with ordinals directly.</p> <h3>$class-&gt;sym_to_ord</h3>
<p>Returns a hashref keyed by symbol, with ordinals as values.</p> <h3>$class-&gt;ord_to_sym</h3>
<p>Returns a hashref keyed by ordinal, with symbols as values.</p> <h3>$class-&gt;values</h3>
<p>Returns an arrayref of valid symbolic values, in order.</p> <h3>$class-&gt;list_is_methods</h3>
<p>Returns a list of &quot;is_&quot; methods defined for each symbolic value for the class.</p> <h3>$class-&gt;type_constraint</h3>
<p>This method requires the optional dependency Type::Tiny.</p>
<p>Returns a type constraint suitable for use with Moo and friends.</p> <h3>$class-&gt;test_symbol($value)</h3>
<p>Test whether or not the given value is a valid symbol in this enum class.</p> <h3>$class-&gt;test_ordinal($value)</h3>
<p>Test whether or not the given value is a valid ordinal in this enum class.</p> <h3>$class-&gt;coerce_symbol($value)</h3>
<p>If the given value is already a $class, return it, otherwise try to inflate it as a symbol. Dies on invalid value.</p> <h3>$class-&gt;coerce_ordinal($value)</h3>
<p>If the given value is already a $class, return it, otherwise try to inflate it as an ordinal. Dies on invalid value.</p> <h3>$class-&gt;coerce_any($value)</h3>
<p>If the given value is already a $class, return it, otherwise try to inflate it first as an ordinal, then as a symbol. Dies on invalid value.</p> <h3>$o-&gt;is($value)</h3>
<p>Given a test symbol, test that the enum instance's value is equivalent.</p>
<p>An exception is thrown if an invalid symbol is provided</p> <h3>$o-&gt;is_$value</h3>
<p>Shortcut for &quot;$o-&gt;is($value)&quot;</p> <h3>$o-&gt;stringify</h3>
<p>Returns the symbolic value.</p> <h3>$o-&gt;numify</h3>
<p>Returns the ordinal value.</p> <h3>$o-&gt;cmp($other, $reversed = undef)</h3>
<p>The string-compare implementation used by overloading. Returns the same values as &quot;cmp&quot;. The optional third argument is an artifact of overload, set to true if the order of $o and $other have been reversed in order to make the overloaded method call work.</p> <h3>$o-&gt;any(@cases)</h3>
<p>True if &quot;$o-&gt;is(..)&quot; for any of the given cases.</p> <h3>$o-&gt;none(@cases)</h3>
<p>True if &quot;$o-&gt;is(..)&quot; for none of the given cases.</p> <h2>SEE ALSO</h2>
<ul> <li>Object::Enum</li> <li>Class::Enum</li> <li>Enumeration</li>
</ul> <h2>AUTHOR</h2>
<p>Meredith Howard &lt;mhoward@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Meredith Howard.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

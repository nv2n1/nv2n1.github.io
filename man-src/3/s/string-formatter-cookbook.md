---
title: "String::Formatter::Cookbook(3)"
name: "string-formatter-cookbook"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-formatter-cookbook/"
description: "String::Formatter::Cookbook – ways to put String::Formatter to use"
---

<p>String::Formatter::Cookbook – ways to put String::Formatter to use</p> <h2>VERSION</h2>
<p>version 1.235</p> <h2>OVERVIEW</h2>
<p>String::Formatter is a pretty simple system for building formatting routines, but it can be hard to get started without an idea of the sort of things that are possible.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>BASIC RECIPES</h2> <h3>constants only</h3>
<p>The simplest stringf interface you can provide is one that just formats constant strings, allowing the user to put them inside other fixed strings with alignment:</p>

<pre>  use String::Formatter stringf =&gt; {
    input_processor =&gt; 'forbid_input',
    codes =&gt; {
      a =&gt; 'apples',
      b =&gt; 'bananas',
      w =&gt; 'watermelon',
    },
  };
  print stringf('I eat %a and %b but never %w.');
  # Output:
  # I eat apples and bananas but never watermelon.
</pre>
<p>If the user tries to parameterize the string by passing arguments after the format string, an exception will be raised.</p> <h3>sprintf-like conversions</h3>
<p>Another common pattern is to create a routine that behaves like Perl's &quot;sprintf&quot;, but with a different set of conversion routines. (It will also almost certainly have much simpler semantics than Perl's wildly complex behavior.)</p>

<pre>  use String::Formatter stringf =&gt; {
    codes =&gt; {
      s =&gt; sub { $_ },     # string itself
      l =&gt; sub { length }, # length of input string
      e =&gt; sub { /[^\x00-\x7F]/ ? '8bit' : '7bit' }, # ascii-safeness
    },
  };
  print stringf(
    &quot;My name is %s.  I am about %l feet tall.  I use an %e alphabet.\n&quot;,
    'Ricardo',
    'ffffff',
    'abcchdefghijklllmnñopqrrrstuvwxyz',
  );
  # Output:
  # My name is Ricardo.  I am about 6 feet tall.  I use an 8bit alphabet.
</pre>
<p><b>Warning</b>: The behavior of positional string replacement when the conversion codes mix constant strings and code references is currently poorly nailed-down. Do not rely on it yet.</p> <h3>named conversions</h3>
<p>This recipe acts a bit like Python's format operator when given a dictionary. Rather than matching format code position with input ordering, inputs can be chosen by name.</p>

<pre>  use String::Formatter stringf =&gt; {
    input_processor =&gt; 'require_named_input',
    string_replacer =&gt; 'named_replace',
    codes =&gt; {
      s =&gt; sub { $_ },     # string itself
      l =&gt; sub { length }, # length of input string
      e =&gt; sub { /[^\x00-\x7F]/ ? '8bit' : '7bit' }, # ascii-safeness
    },
  };
  print stringf(
    &quot;My %{which}s name is %{name}s.  My name is %{name}l letters long.&quot;,
    {
      which =&gt; 'first',
      name  =&gt; 'Marvin',
    },
  );
  # Output:
  # My first name is Marvin.  My name is 6 letters long.
</pre>
<p>Because this is a useful recipe, there is a shorthand for it:</p>

<pre>  use String::Formatter named_stringf =&gt; {
    codes =&gt; {
      s =&gt; sub { $_ },     # string itself
      l =&gt; sub { length }, # length of input string
      e =&gt; sub { /[^\x00-\x7F]/ ? '8bit' : '7bit' }, # ascii-safeness
    },
  };
</pre> <h3>method calls</h3>
<p>Some objects provide methods to stringify them flexibly. For example, many objects that represent timestamps allow you to call &quot;strftime&quot; or something similar. The &quot;method_replace&quot; string replacer comes in handy here:</p>

<pre>  use String::Formatter stringf =&gt; {
    input_processor =&gt; 'require_single_input',
    string_replacer =&gt; 'method_replace',
    codes =&gt; {
      f =&gt; 'strftime',
      c =&gt; 'format_cldr',
      s =&gt; sub { &quot;$_[0]&quot; },
    },
  };
  print stringf(
    &quot;%{%Y-%m-%d}f is also %{yyyy-MM-dd}c.  Default string is %s.&quot;,
    DateTime-&gt;now,
  );
  # Output:
  # 2009-11-17 is also 2009-11-17.  Default string is 2009-11-17T15:35:11.
</pre>
<p>This recipe is available as the export &quot;method_stringf&quot;:</p>

<pre>  use String::Formatter method_stringf =&gt; {
    codes =&gt; {
      f =&gt; 'strftime',
      c =&gt; 'format_cldr',
      s =&gt; sub { &quot;$_[0]&quot; },
    },
  };
</pre>
<p>You can easily use this to implement an actual stringf-like method:</p>

<pre>  package MyClass;
  use String::Formatter method_stringf =&gt; {
    -as =&gt; '_stringf',
    codes =&gt; {
      f =&gt; 'strftime',
      c =&gt; 'format_cldr',
      s =&gt; sub { &quot;$_[0]&quot; },
    },
  };
  sub format {
    my ($self, $format) = @_;
    return _stringf($format, $self);
  }
</pre> <h2>AUTHORS</h2>
<ul> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li> <li>Darren Chamberlain &lt;darren@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2022 by Ricardo Signes &lt;cpan@semiotic.systems&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>

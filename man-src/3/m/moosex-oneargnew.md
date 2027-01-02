---
title: "MooseX::OneArgNew(3)"
name: "moosex-oneargnew"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-oneargnew/"
description: "MooseX::OneArgNew – teach ->new to accept single, non-hashref arguments"
---

<p>MooseX::OneArgNew – teach -&gt;new to accept single, non-hashref arguments</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<p>In our class definition:</p><pre><code>  package Delivery;
  use Moose;
  with('MooseX::OneArgNew' =&gt; {
    type     =&gt; 'Existing::Message::Type',
    init_arg =&gt; 'message',
  });
  has message =&gt; (isa =&gt; 'Existing::Message::Type', required =&gt; 1);
  has to =&gt; (
    is   =&gt; 'ro',
    isa  =&gt; 'Str',
    lazy =&gt; 1,
    default =&gt; sub {
      my ($self) = @_;
      $self-&gt;message-&gt;get('To');
    },
  );</code></pre><p>When making a message:</p><pre><code>  # The traditional way:
  my $delivery = Delivery-&gt;new({ message =&gt; $message });
  # or
  my $delivery = Delivery-&gt;new({ message =&gt; $message, to =&gt; $to });
  # With one-arg new:
  my $delivery = Delivery-&gt;new($message);</code></pre><h2>DESCRIPTION</h2>
<p>MooseX::OneArgNew lets your constructor take a single argument, which will be translated into the value for a one-entry hashref. It is a parameterized role with three parameters:</p>
<dl> 
<dt>type</dt> 
<dd>The Moose type that the single argument must be for the one-arg form to work. This should be an existing type, and may be either a string type or a MooseX::Type.</dd> 
<dt>init_arg</dt> 
<dd>This is the string that will be used as the key for the hashref constructed from the one-arg call to new.</dd> 
<dt>coerce</dt> 
<dd>If true, a single argument to new will be coerced into the expected type if possible. Keep in mind that if there are no coercions for the type, this will be an error, and that if a coercion from HashRef exists, you might be getting yourself into a weird situation.</dd>
</dl> <h3>WARNINGS</h3>
<p>You can apply MooseX::OneArgNew more than once, but if more than one application's type matches a single argument to &quot;new&quot;, the behavior is undefined and likely to cause bugs.</p>
<p>It would be a <b>very bad idea</b> to supply a type that could accept a normal hashref of arguments to &quot;new&quot;.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>George Hartzell &lt;hartzell@alerce.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>William Orr &lt;will@worrbase.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

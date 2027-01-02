---
title: "Role::HasMessage::Errf(3)"
name: "role-hasmessage-errf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-hasmessage-errf/"
description: "Role::HasMessage::Errf – a thing with a String::Errf-powered message"
---

<p>Role::HasMessage::Errf – a thing with a String::Errf-powered message</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<p>In your class...</p><pre><code>  package Errfy;
  use Moose;
  with 'Role::HasMessage::Errf';
  has payload =&gt; (
    is  =&gt; 'ro',
    isa =&gt; 'HashRef',
    required =&gt; 1,
  );</code></pre><p>Then...</p><pre><code>  my $thing = Errfy-&gt;new({
    message =&gt; "%{error_count;error}n encountered at %{when}t",
    payload =&gt; {
      error_count =&gt; 2,
      when        =&gt; time,
    },
  });
  # prints: 2 errors encountered at 2010-10-20 19:23:42
  print $thing-&gt;message;</code></pre><h2>DESCRIPTION</h2>
<p>Role::HasMessage::Errf is an implementation of Role::HasMessage that uses String::Errf to format &quot;sprintf&quot;-like message strings. It adds a &quot;message_fmt&quot; attribute, initialized by the &quot;message&quot; argument. The value should be a String::Errf format string.</p>
<p>When the provided &quot;message&quot; method is called, it will fill in the format string with the hashref returned by calling the &quot;payload&quot; method, which <i>must</i> <i>be implemented by the including class</i>.</p>
<p>Role::HasMessage::Errf is a parameterized role. The &quot;default&quot; parameter lets you set a default format string or callback. The &quot;lazy&quot; parameter sets whether or not the &quot;message_fmt&quot; attribute is lazy. Setting it lazy will require that a default is provided.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

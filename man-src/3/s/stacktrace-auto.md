---
title: "StackTrace::Auto(3)"
name: "stacktrace-auto"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stacktrace-auto/"
description: "StackTrace::Auto – a role for generating stack traces during instantiation"
---

<p>StackTrace::Auto – a role for generating stack traces during instantiation</p> <h2>VERSION</h2>
<p>version 1.001</p> <h2>SYNOPSIS</h2>
<p>First, include StackTrace::Auto in a Moose or Mooclass...</p><pre><code>  package Some::Class;
  # NOTE: Moo can also be used here instead of Moose
  use Moose;
  with 'StackTrace::Auto';</code></pre><p>...then create an object of that class...</p><pre><code>  my $obj = Some::Class-&gt;new;</code></pre><p>...and now you have a stack trace for the object's creation.</p><pre><code>  print $obj-&gt;stack_trace-&gt;as_string;</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>stack_trace</h3>
<p>This attribute will contain an object representing the stack at the point when the error was generated and thrown. It must be an object performing the &quot;as_string&quot; method.</p> <h3>stack_trace_class</h3>
<p>This attribute may be provided to use an alternate class for stack traces. The default is Devel::StackTrace.</p>
<p>In general, you will not need to think about this attribute.</p> <h3>stack_trace_args</h3>
<p>This attribute is an arrayref of arguments to pass when building the stack trace. In general, you will not need to think about it.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Throwable::Error(3)"
name: "throwable-error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-throwable-error/"
description: "Throwable::Error – an easy-to-use class for error objects"
---

<p>Throwable::Error – an easy-to-use class for error objects</p> <h2>VERSION</h2>
<p>version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Error;
  # NOTE: Moo can also be used here instead of Moose
  use Moose;
  extends 'Throwable::Error';
  has execution_phase =&gt; (
    is  =&gt; 'ro',
    isa =&gt; 'MyApp::Phase',
    default =&gt; 'startup',
  );</code></pre><p>...and in your app...</p><pre><code>  MyApp::Error-&gt;throw("all communications offline");
  # or...
  MyApp::Error-&gt;throw({
    message         =&gt; "all communications offline",
    execution_phase =&gt; 'shutdown',
  });</code></pre><h2>DESCRIPTION</h2>
<p>Throwable::Error is a base class for exceptions that will be thrown to signal errors and abort normal program flow. Throwable::Error is an alternative to Exception::Class, the features of which are largely provided by the Moo object system atop which Throwable::Error is built.</p>
<p>Throwable::Error performs the Throwable and StackTrace::Auto roles. That means you can call &quot;throw&quot; on it to create and throw an error object in one call, and that every error object will have a stack trace for its creation.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>message</h3>
<p>This attribute must be defined and must contain a string describing the error condition. This string will be printed at the top of the stack trace when the error is stringified.</p> <h3>stack_trace</h3>
<p>This attribute, provided by StackTrace::Auto, will contain a stack trace object guaranteed to respond to the &quot;as_string&quot; method. For more information about the stack trace and associated behavior, consult the StackTrace::Auto docs.</p> <h2>METHODS</h2> <h3>as_string</h3>
<p>This method will provide a string representing the error, containing the error's message followed by the its stack trace.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

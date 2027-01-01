---
title: "IO::TieCombine(3)"
name: "io-tiecombine"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-tiecombine/"
description: "IO::TieCombine – produce tied (and other) separate but combined variables"
---

<p>IO::TieCombine – produce tied (and other) separate but combined variables</p> <h2>VERSION</h2>
<p>version 1.005</p> <h2>SYNOPSIS</h2>
<p>First, we set up a bunch of access points:</p><pre><code>  my $hub = IO::TieCombine-&gt;new;
  my $str_ref  = $hub-&gt;scalar_ref('x');
  my $fh       = $hub-&gt;fh('x');
  my $callback = $hub-&gt;callback('x');
  tie my $scalar, $hub, 'x';
  tie local *STDOUT, $hub, 'x';
  tie local *STDERR, $hub, 'err';</code></pre><p>Then we write to things:</p><pre><code>  $$str_ref .= 'And ';
  print $fh "now ";
  $callback-&gt;('for ');
  $scalar .= 'something ';
  print "completely ";
  warn "different.\n";</code></pre><p>And then:</p><pre><code>  $hub-&gt;combined_contents;    # And now for something completely different.
  $hub-&gt;slot_contents('x');   # And now for something completely
  $hub-&gt;slot_contents('err'); # different.</code></pre><p>ACHTUNG!! Because of a serious problem with Perl 5.10.0, output sent to a tied filehandle using "say" will not have the expected newline. 5.10.1 or later is needed. Since 5.10.0 is broken in so many other ways, you should really upgrade anyway.</p><p>ACHTUNG!! Because of a different problem with Perls 5.10.1 - 5.16.3, if you send output to a tied filehandle using "say", and "$\" is undefined (which is the default), "$\" will not be restored to "undef" after the "say"! This means that once you've used "say" to print to any tied filehandle, you have corrupted the global state of your program. Either start your program by setting "$\" to an empty string, which should be safe, or upgrade to 5.18.0.</p><h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes no arguments.</p> <h3>combined_contents</h3>
<p>This method returns the contents of all collected data.</p> <h3>slot_contents</h3>
<pre>  my $str = $hub-&gt;slot_contents( $slot_name );
</pre>
<p>This method returns the contents of all collected data for the named slot.</p> <h3>clear_slot</h3>
<pre>  $hub-&gt;clear_slot( $slot_name );
</pre>
<p>This sets the slot back to an empty string.</p> <h3>fh</h3>
<pre>  my $fh = $hub-&gt;fh( $slot_name );
</pre>
<p>This method returns a reference to a tied filehandle. When printed to, output is collected in the named slot.</p> <h3>scalar_ref</h3>
<pre>  my $str_ref = $hub-&gt;scalar_ref( $slot_name );
</pre>
<p>This method returns a reference to scalar. When appended to, the new content is collected in the named slot. Attempting to alter the string other than by adding new content to its end will result in an exception.</p> <h3>callback</h3>
<pre>  my $code = $hub-&gt;callback( $slot_name );
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;rjbs@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

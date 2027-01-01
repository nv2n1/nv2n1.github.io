---
title: "Plack::Runner(3)"
name: "plack-runner"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-runner/"
description: "Plack::Runner – plackup core"
---

<p>Plack::Runner – plackup core</p> <h2>SYNOPSIS</h2>
<pre><code>  # Your bootstrap script
  use Plack::Runner;
  my $app = sub { ... };
  my $runner = Plack::Runner-&gt;new;
  $runner-&gt;parse_options(@ARGV);
  $runner-&gt;run($app);</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Runner is the core of plackup runner script. You can create your own frontend to run your application or framework, munge command line options and pass that to &quot;run&quot; method of this class.</p>
<p>&quot;run&quot; method does exactly the same thing as the plackup script does, but one notable addition is that you can pass a PSGI application code reference directly to the method, rather than via &quot;.psgi&quot; file path or with &quot;-e&quot; switch. This would be useful if you want to make an installable PSGI application.</p>
<p>Also, when &quot;-h&quot; or &quot;--help&quot; switch is passed, the usage text is automatically extracted from your own script using Pod::Usage.</p> <h2>NOTES</h2>
<p>Do not directly call this module from your &quot;.psgi&quot;, since that makes your PSGI application unnecessarily depend on plackup and won't run other backends like Plack::Handler::Apache2 or mod_psgi.</p>
<p>If you <i>really</i> want to make your &quot;.psgi&quot; runnable as a standalone script, you can do this:</p>

<pre>  my $app = sub { ... };
  unless (caller) {
      require Plack::Runner;
      my $runner = Plack::Runner-&gt;new;
      $runner-&gt;parse_options(@ARGV);
      $runner-&gt;run($app);
      exit 0;
  }
  return $app;
</pre>
<p><b>WARNING</b>: this section used to recommend &quot;if (__FILE__ eq $0)&quot; but it's known to be broken since Plack 0.9971, since $0 is now <i>always</i> set to the .psgi file path even when you run it from plackup.</p> <h2>SEE ALSO</h2>
<p>plackup</p>

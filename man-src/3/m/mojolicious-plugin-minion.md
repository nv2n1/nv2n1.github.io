---
title: "Mojolicious::Plugin::Minion(3)"
name: "mojolicious-plugin-minion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-plugin-minion/"
description: "Mojolicious::Plugin::Minion – Minion job queue plugin"
---

<p>Mojolicious::Plugin::Minion – Minion job queue plugin</p> <h2>SYNOPSIS</h2>
<pre><code>  # Mojolicious (choose a backend)
  $self-&gt;plugin(Minion =&gt; {Pg =&gt; 'postgresql://postgres@/test'});
  # Mojolicious::Lite (choose a backend)
  plugin Minion =&gt; {Pg =&gt; 'postgresql://postgres@/test'};
  # Share the database connection cache (PostgreSQL backend)
  helper pg =&gt; sub { state $pg = Mojo::Pg-&gt;new('postgresql://postgres@/test') };
  plugin Minion =&gt; {Pg =&gt; app-&gt;pg};
  # Add tasks to your application
  app-&gt;minion-&gt;add_task(slow_log =&gt; sub ($job, $msg) {
    sleep 5;
    $job-&gt;app-&gt;log-&gt;debug(qq{Received message "$msg"});
  });
  # Start jobs from anywhere in your application
  $c-&gt;minion-&gt;enqueue(slow_log =&gt; ['test 123']);
  # Perform jobs in your tests
  $t-&gt;get_ok('/start_slow_log_job')-&gt;status_is(200);
  $t-&gt;get_ok('/start_another_job')-&gt;status_is(200);
  $t-&gt;app-&gt;minion-&gt;perform_jobs;</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Plugin::Minion is a Mojolicious plugin for the Minion job queue.</p> <h2>HELPERS</h2>
<p>Mojolicious::Plugin::Minion implements the following helpers.</p> <h3>minion</h3>
<pre>  my $minion = $app-&gt;minion;
  my $minion = $c-&gt;minion;
</pre>
<p>Get Minion object for application.</p>

<pre>  # Add job to the queue
  $c-&gt;minion-&gt;enqueue(foo =&gt; ['bar', 'baz']);
  # Perform jobs for testing
  $app-&gt;minion-&gt;perform_jobs;
</pre> <h2>METHODS</h2>
<p>Mojolicious::Plugin::Minion inherits all methods from Mojolicious::Plugin and implements the following new ones.</p> <h3>register</h3>
<pre>  $plugin-&gt;register(Mojolicious-&gt;new, {Pg =&gt; 'postgresql://postgres@/test'});
</pre>
<p>Register plugin in Mojolicious application.</p> <h2>SEE ALSO</h2>
<p>Minion, Minion::Guide, &lt;https://minion.pm&gt;, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>

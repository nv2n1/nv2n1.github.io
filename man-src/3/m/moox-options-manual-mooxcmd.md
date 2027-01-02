---
title: "MooX::Options::Manual::MooXCmd(3)"
name: "moox-options-manual-mooxcmd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options-manual-mooxcmd/"
description: "MooX::Options::Manual::MooXCmd – Manage your tools with MooX::Cmd"
---

<p>MooX::Options::Manual::MooXCmd – Manage your tools with MooX::Cmd</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyTool;
  use strict; use warnings all =&gt; "FATAL";
  use Class::Load qw(load_class);
  use DBIx::LogAny;
  use Moo;
  use MooX::Cmd =&gt; with_config_from_file; # enable MooX::Cmd driven _build_config_prefixes
  use MooX::Options =&gt; with_config_from_file; # enable --config-files and --config-prefix
  with "MooX::Log::Any";
  option option log_adapter =&gt; (is =&gt; "ro", required =&gt; 1, trigger =&gt; 1, json =&gt; 1 );
  option connection =&gt; (is =&gt; "ro", required =&gt; 1, json =&gt; 1);
  sub _trigger_log_adapter { my ( $self, $opts ) = @_; load_class("Log::Any::Adapter")-&gt;set( @{$opts} ); }
  sub execute {
      my $self = shift;
      my $conn = $self-&gt;connection;
      $conn-&gt;[3] ||= {};
      $conn-&gt;[3]-&gt;{dbix_la_logger} = $self-&gt;log;
      my $dbh = DBIx::LogAny-&gt;connect( @{$conn} );
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>MooX::Cmd gives you an easy way to organize your tools into many subcommands.</p>
<p>We can take 'git' as a example.</p>

<pre>  git checkout [params]
  git commit [params]
</pre>
<p>MooX::ConfigFromFile gives one a more easy way to configure recurring or complex parameters. &quot;MooX::ConfigFromFile&quot; finds and loads several configuration files based on your setup. Please read MooX::ConfigFromFile::Role carefully to learn which files from which location are loaded and how this can tuned.</p>
<p>MooX::Options plays natively with these tools and they do with &quot;MooX::Options&quot;.</p>

<pre>  $ cat bin/mytool
  #!/opt/myprj/bin/perl
  use strict; use warnings all =&gt; &quot;FATAL&quot;;
  use MyTool;
  MyTool-&gt;new_with_cmd-&gt;execute
</pre>
<p>&quot;MooX::Options&quot; improves the help message to display automatically the subcommands.</p> <h2>SEE ALSO</h2>
<p>MooX::Options</p>
<p>MooX::Cmd</p>
<p>MooX::ConfigFromFile</p>
<p>MooX::Log::Any</p> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

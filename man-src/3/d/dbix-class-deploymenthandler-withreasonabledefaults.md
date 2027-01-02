---
title: "DBIx::Class::DeploymentHandler::WithReasonableDefaults(3)"
name: "dbix-class-deploymenthandler-withreasonabledefaults"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-deploymenthandler-withreasonabledefaults/"
description: "DBIx::Class::DeploymentHandler::WithReasonableDefaults – Make default arguments to a few methods sensible"
---

<p>DBIx::Class::DeploymentHandler::WithReasonableDefaults – Make default arguments to a few methods sensible</p> <h2>CONVENIENCE</h2>
<p>The whole point of this role is to set defaults for arguments of various methods. It's a little awesome.</p> <h2>METHODS</h2> <h3>prepare_upgrade</h3>
<p>Defaulted args:</p>

<pre>  my $from_version = $self-&gt;initial_version;
  my $to_version   = $self-&gt;schema_version;
  my $version_set  = [$from_version, $to_version];
</pre> <h3>prepare_downgrade</h3>
<p>Defaulted args:</p>

<pre>  my $from_version = $self-&gt;schema_version;
  my $to_version   = $self-&gt;data_version;
  my $version_set  = [$from_version, $to_version];
</pre> <h3>install_resultsource</h3>
<p>Defaulted args:</p>

<pre>  my $version = $self-&gt;to_version;
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

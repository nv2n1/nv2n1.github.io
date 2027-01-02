---
title: "Menlo::CLI::Compat(3)"
name: "menlo-cli-compat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menlo-cli-compat/"
description: "Menlo::CLI::Compat – cpanm compatible CPAN installer"
---

<p>Menlo::CLI::Compat – cpanm compatible CPAN installer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Menlo::CLI::Compat;
  my $app = Menlo::CLI::Compat-&gt;new;
  $app-&gt;parse_options(@ARGV);
  $app-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Menlo::CLI::Compat is a port of App::cpanminus to Menlo, and provides a compatibility layer for users and clients to depend on the specific cpanm behaviors.</p> <h2>SEE ALSO</h2>
<p>Menlo, Menlo::Legacy</p>

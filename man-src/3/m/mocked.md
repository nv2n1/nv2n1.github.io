---
title: "mocked(3)"
name: "mocked"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mocked/"
description: "mocked – use mocked libraries in unit tests"
---

<p>mocked – use mocked libraries in unit tests</p> <h2>SYNOPSIS</h2>
<pre><code>  # use a fake LWP::Simple for testing from t/lib/LWP/Simple.pm
  use mocked 'LWP::Simple';
  my $text = get($url);
  # use a fake WWW::Mechanize for testing from t/mock-libs/WWW/Mechanize.pm
  use mocked [qw(WWW::Mechanize t/mock-libs)];</code></pre><h2>DESCRIPTION</h2>
<p>Often during unit testing, you may find the need to use mocked libraries to test edge cases, or prevent unit tests from using slow or external code.</p>
<p>This is where mocking libraries can help.</p>
<p>When you mock a library, you are creating a fake one that will be used in place of the real one. The code can do as much or as little as is needed.</p>
<p>Use mocked.pm as a safety measure (be sure you're actually using the mocked module), and as a way to document the tests for future maintainers.</p> <h2>VARIABLES</h2> <h3>real_inc_paths</h3>
<p>The real @INC that we are over-ridding is stored here while we are loading the mocked library.</p> <h2>FUNCTIONS</h2> <h3>import</h3>
<p>With a package name, this function will ensure that the module you specify is loaded from t/lib.</p>
<p>You can also pass an array reference containing the package name and a directory from which to load it from.</p> <h2>AUTHOR</h2>
<p>Luke Closs, &quot;&lt;cpan at 5thplane.com&gt;&quot; Scott McWhirter, &quot;&lt;kungfuftr at cpan.org&gt;&quot;</p> <h2>MAD CREDS TO</h2>
<p>Ingy döt net, for only.pm</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

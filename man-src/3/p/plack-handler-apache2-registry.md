---
title: "Plack::Handler::Apache2::Registry(3)"
name: "plack-handler-apache2-registry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-apache2-registry/"
description: "Plack::Handler::Apache2::Registry – Runs .psgi files."
---

<p>Plack::Handler::Apache2::Registry – Runs .psgi files.</p> <h2>SYNOPSIS</h2>
<pre><code>  PerlModule Plack::Handler::Apache2::Registry;
  &lt;Location /psgi-bin&gt;
  SetHandler modperl
  PerlHandler Plack::Handler::Apache2::Registry
  &lt;/Location&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is a handler module to run any *.psgi files with mod_perl2, just like ModPerl::Registry.</p> <h2>AUTHOR</h2>
<p>Masahiro Honma &lt;hiratara@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Plack::Handler::Apache2</p>

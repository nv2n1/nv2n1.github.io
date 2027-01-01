---
title: "PDL::Install::Files(3)"
name: "pdl-install-files"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-install-files/"
description: "PDL::Install::Files – Module for use by ExtUtils::Depends and Inline"
---

<p>PDL::Install::Files -- Module for use by ExtUtils::Depends and Inline</p> <h2>SYNOPSIS</h2>
<pre><code>  use Inline with =&gt; 'PDL';
  # or alternatively, if your XS module uses PDL:
  use ExtUtils::Depends;
  my $pkg = ExtUtils::Depends-&gt;new(qw(MyPackage PDL));</code></pre><h2>DESCRIPTION</h2>
<p>This module is for use by ExtUtils::Depends and Inline. There are no user-serviceable parts inside.</p>

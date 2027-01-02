---
title: "Crypt::DH::GMP::Compat(3)"
name: "crypt-dh-gmp-compat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-dh-gmp-compat/"
description: "Crypt::DH::GMP::Compat – Compatibility Mode For Crypt::DH"
---

<p>Crypt::DH::GMP::Compat – Compatibility Mode For Crypt::DH</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::DH;
  use Crypt::DH::GMP qw(-compat);</code></pre><h2>DESCRIPTION</h2>
<p>Crypt::DH::GMP::Compat is a very invasive module that rewrites Crypt::DH's @ISA and method names so that it uses Crypt::DH::GMP</p>

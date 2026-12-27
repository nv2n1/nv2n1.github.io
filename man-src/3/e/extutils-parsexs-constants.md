---
title: "ExtUtils::ParseXS::Constants(3)"
name: "extutils-parsexs-constants"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-parsexs-constants/"
description: "ExtUtils::ParseXS::Constants – Initialization values for some globals"
---

<p>ExtUtils::ParseXS::Constants – Initialization values for some globals</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::ParseXS::Constants ();
  $PrototypeRegexp = $ExtUtils::ParseXS::Constants::PrototypeRegexp;</code></pre><h2>DESCRIPTION</h2>
<p>Initialization of certain non-subroutine variables in ExtUtils::ParseXS and some of its supporting packages has been moved into this package so that those values can be defined exactly once and then re-used in any package.</p>
<p>Nothing is exported. Use fully qualified variable names.</p>

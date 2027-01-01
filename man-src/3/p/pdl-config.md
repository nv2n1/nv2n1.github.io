---
title: "PDL::Config(3)"
name: "pdl-config"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-config/"
description: "PDL::Config – vestige of configuration for PDL"
---

<p>PDL::Config – vestige of configuration for PDL</p> <h2>DESCRIPTION</h2>
<p>This was used for control of, and then storage of, various options for building PDL. Many have been replaced with environment variables - consult the various <i>Makefile.PL</i>s in the GD, GSL, etc modules.</p>
<p>To see if a module is installed, use this boolean expression:</p>

<pre>  eval { require PDL::Module::Name; 1 }
</pre>

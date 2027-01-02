---
title: "ExtUtils::ModuleMaker::Defaults(3)"
name: "extutils-modulemaker-defaults"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker-defaults/"
description: "ExtUtils::ModuleMaker::Defaults – Default values for ExtUtils::ModuleMaker objects"
---

<p>ExtUtils::ModuleMaker::Defaults – Default values for ExtUtils::ModuleMaker objects</p> <h2>METHODS</h2>
<p><i></i><i>&quot;default_values()&quot;</i><i></i></p>

<pre>  Usage     : $self-&gt;default_values() within new(); within
              ExtUtils::ModuleMaker::Interactive::_prepare_author_defaults() 
              and _prepare_directives_defaults(); 
              within t/testlib/Testing/Defaults.pm
  Purpose   : Set the default values for ExtUtils::ModuleMaker object elements
  Returns   : Reference to a hash of default values
  Argument  : n/a
  Comment   : Can be overridden by establishing a Personal::Defaults file.
  Comment   : See ExtUtils::ModuleMaker::PBP for an example of subclassing 
              this method.
</pre> <h2>SEE ALSO</h2>
<p><i>ExtUtils::ModuleMaker</i>.</p>

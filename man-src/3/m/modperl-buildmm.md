---
title: "ModPerl::BuildMM(3)"
name: "modperl-buildmm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-buildmm/"
description: "ModPerl::BuildMM – A \"subclass\" of ModPerl::MM used for building mod_perl 2.0"
---

<p>ModPerl::BuildMM -- A &quot;subclass&quot; of ModPerl::MM used for building mod_perl 2.0</p> <h2>SYNOPSIS</h2>
<pre><code>  use ModPerl::BuildMM;
  
  # ModPerl::BuildMM takes care of doing all the dirty job of overriding 
  ModPerl::BuildMM::WriteMakefile(...);
  # if there is a need to extend the methods 
  sub MY::postamble {
      my $self = shift;
  
      my $string = $self-&gt;ModPerl::BuildMM::MY::postamble;
  
      $string .= "\nmydist : manifest tardist\n";
  
      return $string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ModPerl::BuildMM&quot; is a &quot;subclass&quot; of &quot;ModPerl::MM&quot; used for building mod_perl 2.0. Refer to &quot;ModPerl::MM&quot; manpage.</p> <h2>OVERRIDEN METHODS</h2>
<p>&quot;ModPerl::BuildMM&quot; overrides the following methods:</p> <h3>&quot;ModPerl::BuildMM::MY::constants&quot;</h3> <h3>&quot;ModPerl::BuildMM::MY::top_targets&quot;</h3> <h3>&quot;ModPerl::BuildMM::MY::postamble&quot;</h3> <h3>&quot;ModPerl::BuildMM::MY::post_initialize&quot;</h3> <h3>&quot;ModPerl::BuildMM::MY::libscan&quot;</h3>

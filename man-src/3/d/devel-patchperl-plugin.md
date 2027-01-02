---
title: "Devel::PatchPerl::Plugin(3)"
name: "devel-patchperl-plugin"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-patchperl-plugin/"
description: "Devel::PatchPerl::Plugin – Devel::PatchPerl plugins explained"
---

<p>Devel::PatchPerl::Plugin – Devel::PatchPerl plugins explained</p> <h2>VERSION</h2>
<p>version 2.14</p> <h2>DESCRIPTION</h2>
<p>This document explains the Devel::PatchPerl plugin system.</p>
<p>Plugins are a mechanism for providing additional functionality to Devel::PatchPerl.</p>
<p>Plugins are searched for in the Devel::PatchPerl::Plugin namespace.</p> <h2>INITIALISATION</h2>
<p>The plugin constructor is &quot;patchperl&quot;.</p>
<p>A plugin is specified using the &quot;PERL5_PATCHPERL_PLUGIN&quot; environment variable. It may either be specified in full (ie. &quot;Devel::PatchPerl::Plugin::Feegle&quot;) or as the short part (ie. &quot;Feegle&quot;).</p>

<pre>  $ export PERL5_PATCHPERL_PLUGIN=Devel::PatchPerl::Plugin::Feegle
  $ export PERL5_PATCHPERL_PLUGIN=Feegle
</pre>
<p>When Devel::PatchPerl has identified the perl source patch and done its patching it will attempt to load the plugin identified. It will then call the class method &quot;patchperl&quot; for the plugin package, with the following parameters:</p>

<pre>  'version', the Perl version of the source tree;
  'source', the absolute path to the Perl source tree;
  'patchexe', the 'patch' utility that can be used;
</pre>
<p>Plugins are called with the current working directory being the root of the Perl source tree, ie. &quot;source&quot;.</p>
<p>Summarised:</p>

<pre>  $ENV{PERL5_PATCHPERL_PLUGIN} = 'Devel::PatchPerl::Plugin::Feegle';
  my $plugin = $ENV{PERL5_PATCHPERL_PLUGIN};
  eval &quot;require $plugin&quot;;
  eval {
    $plugin-&gt;patchperl( version =&gt; $vers, source =&gt; $srcdir, patchexe =&gt; $patch );
  };
</pre>
<p>Plugins are responsible for checking that their patches apply to the version of perl that is being patched.</p> <h2>WHAT CAN PLUGINS DO?</h2>
<p>Anything you desire to a Perl source tree.</p> <h2>WHY USE AN ENVIRONMENT VARIABLE TO SPECIFY PLUGINS?</h2>
<p>So that indicating a plugin to use can be specified independently of whatever mechanism is calling Devel::PatchPerl to do its bidding.</p>
<p>Think perlbrew.</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Chris Williams and Marcus Holland-Moritz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

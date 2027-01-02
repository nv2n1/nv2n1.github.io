---
title: "Dist::Zilla::Plugin::TemplateModule(3)"
name: "dist-zilla-plugin-templatemodule"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-templatemodule/"
description: "Dist::Zilla::Plugin::TemplateModule – a simple module-from-template plugin"
---

<p>Dist::Zilla::Plugin::TemplateModule – a simple module-from-template plugin</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This is a ModuleMaker used for creating new Perl modules files when minting a new dist with &quot;dzil new&quot;. It uses Text::Template (via Dist::Zilla::Role::TextTemplate) to render a template into a Perl module. The template is given two variables for use in rendering: $name, the module name; and $dist, the Dist::Zilla object. The module is always created as a file under <i>./lib</i>.</p>
<p>By default, the template looks something like this:</p>

<pre>  use strict;
  use warnings;
  package {{ $name }};
  1;
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>template</h3>
<p>The &quot;template&quot; parameter may be given to the plugin to provide a different filename, absolute or relative to the build/profile directory.</p>
<p>If this parameter is not specified, this module will use the boilerplate module template included in this module.</p> <h2>MINTING CONFIGURATION</h2>
<p>This module is part of the standard configuration of the default Dist::Zilla Minting Profile, and all profiles that don't set a custom ':DefaultModuleMaker' so you don't need to normally do anything to configure it.</p>

<pre>  dzil new Some::Module
  # creates ./Some-Module/*
  # creates ./Some-Module/lib/Some/Module.pm
</pre>
<p>However, for those who wish to configure this ( or any subclasses ) this is presently required:</p>

<pre>  [TemplateModule / :DefaultModuleMaker]
  ; template  = SomeFile.pm
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

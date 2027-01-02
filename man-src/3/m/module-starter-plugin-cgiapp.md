---
title: "Module::Starter::Plugin::CGIApp(3)"
name: "module-starter-plugin-cgiapp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter-plugin-cgiapp/"
description: "Module::Starter::Plugin::CGIApp – template based module starter for CGI apps."
---

<p>Module::Starter::Plugin::CGIApp – template based module starter for CGI apps.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Starter qw(
        Module::Starter::Plugin::CGIApp
    );
    Module::Starter-&gt;create_distro(%args);</code></pre><h2>ABSTRACT</h2>
<p>This is a plugin for Module::Starter that builds you a skeleton CGI::Application module with all the extra files needed to package it for CPAN. You can customize the output using HTML::Template.</p> <h2>VERSION</h2>
<p>This document describes version 0.44</p> <h2>DESCRIPTION</h2>
<p>This module subclasses Module::Starter::Simple and includes functionality similar to Module::Starter::Plugin::Template. This document only describes the methods which are overridden from those modules or are new.</p>
<p>Only developers looking to extend this module need to read this. If you just want to use Module::Starter::Plugin::CGIApp, read the docs for cgiapp-starter or titanium-starter instead.</p> <h2>METHODS</h2> <h3>new ( %args )</h3>
<p>This method calls the &quot;new&quot; supermethod from Module::Starter::Plugin::Simple and then initializes the template store. (See &quot;templates&quot;.)</p> <h3>create_distro ( %args )</h3>
<p>This method works as advertised in Module::Starter.</p> <h3>create_LICENSE( )</h3>
<p>This method creates a &quot;LICENSE&quot; file in the distribution's directory which can hold the distribution's license terms.</p> <h3>create_MANIFEST_SKIP( )</h3>
<p>This method creates a &quot;MANIFEST.SKIP&quot; file in the distribution's directory so that unneeded files can be skipped from inclusion in the distribution.</p> <h3>create_modules( @modules )</h3>
<p>This method will create a starter module file for each module named in <i>@modules</i><i></i>. It is only subclassed from Module::Starter::Simple here so we can change the <i>rtname</i> tmpl_var to be the distro name instead of the module name.</p> <h3>create_perlcriticrc( )</h3>
<p>This method creates a &quot;perlcriticrc&quot; in the distribution's author test directory so that the behavior of &quot;perl-critic.t&quot; can be modified.</p> <h3>create_server_pl( )</h3>
<p>This method creates &quot;server.pl&quot; in the distribution's root directory.</p> <h3>create_t( @modules )</h3>
<p>This method creates a bunch of *.t files. <i>@modules</i><i></i> is a list of all modules in the distribution.</p> <h3>create_tmpl( )</h3>
<p>This method takes all the template files ending in .html (representing HTML::Template's and installs them into a directory under the distro tree. For instance if the distro was called &quot;Foo-Bar&quot;, the templates would be installed in &quot;lib/Foo/Bar/templates&quot;.</p>
<p>Note the files will just be copied over not rendered.</p> <h3>create_xt( @modules )</h3>
<p>This method creates a bunch of *.t files for author tests. <i>@modules</i><i></i> is a list of all modules in the distribution.</p> <h3>render( $template, \%options )</h3>
<p>This method is given an HTML::Template and options and returns the resulting document.</p>
<p>Data in the &quot;Module::Starter&quot; object which represents a reference to an array @foo is transformed into an array of hashes with one key called $foo_item in order to make it usable in an HTML::Template &quot;TMPL_LOOP&quot;. For example:</p>

<pre>    $data = ['a'. 'b', 'c'];
</pre>
<p>would become:</p>

<pre>    $data = [
        { data_item =&gt; 'a' },
        { data_item =&gt; 'b' },
        { data_item =&gt; 'c' },
    ];
</pre>
<p>so that in the template you could say:</p>

<pre>    &lt;tmpl_loop data&gt;
        &lt;tmpl_var data_item&gt;
    &lt;/tmpl_loop&gt;
</pre> <h3>templates ( )</h3>
<p>This method reads in the template files and populates the object's templates attribute. The module template directory is found by checking the &quot;MODULE_TEMPLATE_DIR&quot; environment variable and then the config option &quot;template_dir&quot;.</p> <h3>Build_PL_guts($main_module, $main_pm_file)</h3>
<p>This method is called by create_Build_PL and returns text used to populate Build.PL when the builder is Module::Build; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>Changes_guts</h3>
<p>Implements the creation of a &quot;Changes&quot; file.</p> <h3>LICENSE_guts</h3>
<p>Implements the creation of a &quot;LICENSE&quot; file.</p> <h3>Makefile_PL_guts($main_module, $main_pm_file)</h3>
<p>This method is called by create_Makefile_PL and returns text used to populate Makefile.PL when the builder is ExtUtils::MakeMaker; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>MANIFEST_SKIP_guts</h3>
<p>Implements the creation of a &quot;MANIFEST.SKIP&quot; file.</p> <h3>MI_Makefile_PL_guts($main_module, $main_pm_file)</h3>
<p>This method is called by create_MI_Makefile_PL and returns text used to populate Makefile.PL when the builder is Module::Install; <i>$main_pm_file</i><i></i> is the filename of the distribution's main module, <i></i><i>$main_module</i><i></i>.</p> <h3>module_guts($module, $rtname)</h3>
<p>Implements the creation of a &quot;README&quot; file.</p> <h3>README_guts($build_instructions)</h3>
<p>Implements the creation of a &quot;README&quot; file.</p> <h3>perlcriticrc_guts</h3>
<p>Implements the creation of a &quot;perlcriticrc&quot; file.</p> <h3>server_pl_guts</h3>
<p>Implements the creation of a &quot;server.pl&quot; file.</p> <h3>t_guts(@modules)</h3>
<p>Implements the creation of test files. <i>@modules</i><i></i> is a list of all the modules in the distribution.</p> <h3>tmpl_guts</h3>
<p>Implements the creation of template files.</p> <h3>xt_guts(@modules)</h3>
<p>Implements the creation of test files for author tests. <i>@modules</i><i></i> is a list of all the modules in the distribution.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-module-starter-plugin-cgiapp at rt.cpan.org&quot;, or through the web interface at rt.cpan.org &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Jaldhar H. Vyas, &lt;jaldhar at braincells.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015, Consolidated Braincells Inc. All Rights Reserved.</p>
<p>This distribution is free software; you can redistribute it and/or modify it under the terms of either:</p>
<p>a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or</p>
<p>b) the Artistic License version 1.0 or a later version.</p>
<p>The full text of the license can be found in the LICENSE file included with this distribution.</p> <h2>SEE ALSO</h2>
<p>cgiapp-starter, titanium-starter, Module::Starter, Module::Starter::Simple, Module::Starter::Plugin::Template. CGI::Application, Titanium, HTML::Template</p>

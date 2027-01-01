---
title: "Module::Starter::Plugin::Template(3)"
name: "module-starter-plugin-template"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter-plugin-template/"
description: "Module::Starter::Plugin::Template – module starter with templates"
---

<p>Module::Starter::Plugin::Template – module starter with templates</p> <h2>VERSION</h2>
<p>version 1.80</p> <h2>SYNOPSIS</h2>
<pre><code> use Module::Starter qw(
   Module::Starter::Simple
   Module::Starter::Plugin::Template
 );
 Module::Starter-&gt;create_distro(%args);</code></pre><h2>DESCRIPTION</h2>
<p>This plugin is designed to be added to a Module::Starter::Simple-compatible Module::Starter class. It adds stub methods for template retrieval and rendering, and it replaces all of Simple's _guts methods with methods that will retrieve and render the appropriate templates.</p> <h2>CLASS METHODS</h2> <h3>new(%args)</h3>
<p>This plugin calls the &quot;new&quot; supermethod and then initializes the template store and renderer. (See &quot;templates&quot; and &quot;renderer&quot; below.)</p> <h2>OBJECT METHODS</h2> <h3>templates()</h3>
<p>This method is used to initialize the template store on the Module::Starter object. It returns a hash of templates; each key is a filename and each value is the body of the template. The filename <i>Module.pm</i> is used for the module template.</p> <h3>renderer()</h3>
<p>This method is used to initialize the template renderer. Its result is stored in the object's &quot;renderer&quot; entry. The implementation will determine its use.</p> <h3>&quot;render($template, \%options)&quot;</h3>
<p>The &quot;render&quot; method will render the template passed to it, using the data in the Module::Starter object and in the hash of passed parameters.</p> <h3>_guts methods</h3>
<p>All of the &quot;FILE_guts&quot; methods from Module::Starter::Simple are subclassed to look something like this:</p>

<pre>    sub file_guts {
        my $self = shift;
        my %options;
        @options{qw(first second third)} = @_;
        my $template = $self-&gt;{templates}{filename};
        $self-&gt;render($template, \%options);
    }
</pre>
<p>These methods will need to be rewritten when (as is likely) Module::Starter::Simple's _guts methods are refactored into a registry.</p>
<dl> 
<dt>module_guts</dt> 
 
<dt>Makefile_PL_guts</dt> 
 
<dt>MI_Makefile_PL_guts</dt> 
 
<dt>Build_PL_guts</dt> 
 
<dt>Changes_guts</dt> 
 
<dt>README_guts</dt> 
 
<dt>t_guts</dt> 
 
<dt>MANIFEST_guts</dt> 
 
<dt>ignores_guts</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ricardo SIGNES, &quot;&lt;rjbs at cpan.org&gt;&quot;</p> <h2>Bugs</h2>
<p>Please report any bugs or feature requests to the bugtracker for this project on GitHub at: &lt;https://github.com/xsawyerx/module-starter/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2007 Ricardo SIGNES, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Module::Starter(3)"
name: "module-starter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-starter/"
description: "Module::Starter – a simple starter kit for any module"
---

<p>Module::Starter – a simple starter kit for any module</p> <h2>VERSION</h2>
<p>version 1.80</p> <h2>SYNOPSIS</h2>
<p>Nothing in here is meant for public consumption. Use module-starter from the command line.</p><pre><code>    module-starter --module=Foo::Bar,Foo::Bat \
        --author="Andy Lester &lt;andy@petdance.com&gt;"</code></pre><h2>DESCRIPTION</h2>
<p>This is the core module for Module::Starter. If you're not looking to extend or alter the behavior of this module, you probably want to look at module-starter instead.</p>
<p>Module::Starter is used to create a skeletal CPAN distribution, including basic builder scripts, tests, documentation, and module code. This is done through just one method, &quot;create_distro&quot;.</p> <h2>METHODS</h2> <h3>Module::Starter-&gt;create_distro(%args)</h3>
<p>&quot;create_distro&quot; is the only method you should need to use from outside this module; all the other methods are called internally by this one.</p>
<p>This method creates orchestrates all the work; it creates distribution and populates it with the all the requires files.</p>
<p>It takes a hash of params, as follows:</p>

<pre>    distro       =&gt; $distroname,      # distribution name (defaults to first module)
    modules      =&gt; [ module names ], # modules to create in distro
    dir          =&gt; $dirname,         # directory in which to build distro
    builder      =&gt; 'Module::Build',  # defaults to ExtUtils::MakeMaker
                                      # or specify more than one builder in an
                                      # arrayref
    license      =&gt; $license,    # type of license; defaults to 'artistic2'
    author       =&gt; [ authors ], # author(s) name and email address
                                 # (if not provided, name and email are taken from getpwuid and
                                 # EMAIL respectively)
                                 # format: Author Name &lt;author-email@domain.tld&gt;
    github       =&gt; $username,   # author's GitHub user name (for creating links to issue tracker)
    ignores_type =&gt; $type,       # ignores file type ('generic', 'cvs', 'git', 'hg', 'manifest')
    fatalize     =&gt; $fatalize,   # generate code that makes warnings fatal
    verbose      =&gt; $verbose,    # bool: print progress messages; defaults to 0
    force        =&gt; $force       # bool: overwrite existing files; defaults to 0
</pre>
<p>The ignores_type is a new feature that allows one to create SCM-specific ignore files. These are the mappings:</p>

<pre>    ignores_type =&gt; 'generic'  # default, creates 'ignore.txt'
    ignores_type =&gt; 'cvs'      # creates .cvsignore
    ignores_type =&gt; 'git'      # creates .gitignore
    ignores_type =&gt; 'hg'       # creates .hgignore
    ignores_type =&gt; 'manifest' # creates MANIFEST.SKIP
</pre>
<p>It is also possible to provide an array ref with multiple types wanted:</p>

<pre>    ignores_type =&gt; [ 'git', 'manifest' ]
</pre> <h2>PLUGINS</h2>
<p>Module::Starter itself doesn't actually do anything. It must load plugins that implement &quot;create_distro&quot; and other methods. This is done by the class's &quot;import&quot; routine, which accepts a list of plugins to be loaded, in order.</p>
<p>For more information, refer to Module::Starter::Plugin.</p> <h2>AUTHORS</h2>
<p>Dan Book, &quot;&lt;dbook at cpan.org&gt;&quot;</p>
<p>Sawyer X, &quot;&lt;xsawyerx at cpan.org&gt;&quot;</p>
<p>Andy Lester, &quot;&lt;petdance at cpan.org&gt;&quot;</p>
<p>Ricardo Signes, &quot;&lt;rjbs at cpan.org&gt;&quot;</p>
<p>C.J. Adams-Collier, &quot;&lt;cjac at colliertech.org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Module::Starter
</pre>
<p>You can also look for information at:</p>
<ul> <li>Source code at GitHub <p>&lt;https://github.com/xsawyerx/module-starter&gt;</p> </li> <li>GitHub issue tracker <p>&lt;https://github.com/xsawyerx/module-starter/issues&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/Module-Starter&gt;</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the bugtracker for this project on GitHub at: &lt;https://github.com/xsawyerx/module-starter/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2009 Andy Lester, Ricardo Signes and C.J. Adams-Collier, All Rights Reserved.</p>
<p>Copyright 2010 Sawyer X, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>mbtiny</dt> 
<dd>Minimal authoring tool to create and manage distributions using Module::Build::Tiny as an installer.</dd> 
<dt>Dist::Milla</dt> 
<dd>Easy to use and powerful authoring tool using Dist::Zilla to create and manage distributions.</dd> 
<dt>Minilla</dt> 
<dd>Authoring tool similar to Dist::Milla but without using Dist::Zilla.</dd> 
<dt>Dist::Zilla</dt> 
<dd>Very complex, fully pluggable and customizable distribution builder.</dd>
</dl>

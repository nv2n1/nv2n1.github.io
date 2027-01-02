---
title: "Module::Faker(3)"
name: "module-faker"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-faker/"
description: "Module::Faker – build fake dists for testing CPAN tools"
---

<p>Module::Faker – build fake dists for testing CPAN tools</p> <h2>VERSION</h2>
<p>version 0.027</p> <h2>SYNOPSIS</h2>
<pre><code>  Module::Faker-&gt;make_fakes({
    source =&gt; './dir-of-specs', # ...or a single file
    dest   =&gt; './will-contain-tarballs',
  });</code></pre><h3>DESCRIPTION</h3><p>Module::Faker is a tool for building fake CPAN modules and, perhaps more importantly, fake CPAN distributions. These are useful for running tools that operate against CPAN distributions without having to use real CPAN distributions. This is much more useful when testing an entire CPAN instance, rather than a single distribution, for which see CPAN::Faker.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>make_fakes</h3>
<pre>  Module::Faker-&gt;make_fakes(\%arg);
</pre>
<p>This method creates a new Module::Faker and builds archives in its destination directory for every dist-describing file in its source directory. See the &quot;new&quot; method below.</p> <h3>new</h3>
<pre>  my $faker = Module::Faker-&gt;new(\%arg);
</pre>
<p>This create the new Module::Faker. All arguments may be accessed later by methods of the same name. Valid arguments are:</p>

<pre>  source - the directory in which to find source files
  dest   - the directory in which to construct dist archives
  dist_class - the class used to fake dists; default: Module::Faker::Dist
</pre>
<p>The source files are essentially a subset of CPAN::Meta files with some optional extra features. All you really require are the name and abstract. Other bits like requirements can be specified and will be passed through. Out of the box the module will create the main module file based on the module name and a single test file. You can either use the provides section of the CPAN::META file or to specify their contents use the X_Module_Faker append section.</p>
<p>The X_Module_Faker also allows you to alter the cpan_author from the default 'LOCAL &lt;LOCAL@cpan.local&gt;' which overrides whatever is in the usual CPAN::Meta file.</p>
<p>Here is an example yaml specification from the tests,</p>

<pre>    name: Append
    abstract: nothing to see here
    provides:
      Provides::Inner:
        file: lib/Provides/Inner.pm
        version: 0.001
      Provides::Inner::Util:
        file: lib/Provides/Inner.pm
    X_Module_Faker:
      cpan_author: SOMEONE
      append:
        - file: lib/Provides/Inner.pm
          content: &quot;\n=head1 NAME\n\nAppend - here I am&quot;
        - file: t/foo.t
          content: |
            use Test::More;
        - file: t/foo.t
          content: &quot;ok(1);&quot;
</pre>
<p>If you need to sort the packages within a file you can use an X_Module_Faker:order parameter on the provides class.</p>

<pre>    provides:
      Provides::Inner::Sorted::Charlie:
        file: lib/Provides/Inner/Sorted.pm
        version: 0.008
        X_Module_Faker:
          order: 2
      Provides::Inner::Sorted::Alfa:
        file: lib/Provides/Inner/Sorted.pm
        version: 0.001
        X_Module_Faker:
          order: 1
</pre>
<p>The supported keys from CPAN::Meta are,</p>
<ul> <li>abstract</li> <li>license</li> <li>name</li> <li>release_status</li> <li>version</li> <li>provides</li> <li>prereqs</li> <li>x_authority</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Colin Newell &lt;colin.newell@gmail.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li> <li>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Moritz Onken &lt;onken@netcubed.de&gt;</li> <li>Randy Stauner &lt;randy@magnificent-tears.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

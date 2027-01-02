---
title: "Package::Locator::Index(3)"
name: "package-locator-index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-locator-index/"
description: "Package::Locator::Index – The package index of a repository"
---

<p>Package::Locator::Index – The package index of a repository</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use Package::Locator::Index;
  my $index = Package::Locator::Index-&gt;new( repository_url =&gt; 'http://somewhere' );
  my $dist  = $index-&gt;distributions-&gt;{'A/AU/AUTHOR/Foo-Bar-1.0.tar.gz'};
  my $pkg   = $index-&gt;packages-&gt;{'Foo::Bar'};</code></pre><h2>DESCRIPTION</h2>
<p><b>This is a private module and there are no user-serviceable parts</b> <b>here. The API documentation is for my own reference only.</b></p>
<p>Package::Locator::Index is yet-another module for parsing the contents of the <i>02packages.details.txt</i> file from a CPAN-like repository.</p> <h2>CONSTRUCTOR</h2> <h3>new( %attributes )</h3>
<p>All the attributes listed below can be passed to the constructor, and can be retrieved via accessor methods with the same name. All attributes are read-only, and cannot be changed once the object is constructed.</p> <h2>ATTRIBUTES</h2> <h3>repository_url =&gt; 'http://somewhere'</h3>
<p>The base URL of the repository you want to get the index from. This is usually a CPAN mirror, but can be any site or directory that is organized in a CPAN-like structure. This attribute is required.</p> <h3>user_agent =&gt; $user_agent_obj</h3>
<p>The LWP::UserAgent object that will fetch the index file. If you do not provide a user agent, then a default one will be constructed for you.</p> <h3>cache_dir =&gt; '/some/directory/path'</h3>
<p>The path (as a string or Path::Class::Dir object) to a directory where the index file will be cached. If the directory does not exist, it will be created for you. If you do not specify a cache directory, then a temporary directory will be used. The temporary directory will be deleted when your application terminates.</p> <h3>force =&gt; $boolean</h3>
<p>Causes any cached index files to be removed, thus forcing a new one to be downloaded when the object is constructed. This only has effect if you specified the &quot;cache_dir&quot; attribute. The default is false.</p> <h2>METHODS</h2> <h3><b>index_file()</b></h3>
<p>Returns the path to the local copy of the index file (as a Path::Class::File).</p> <h3>distributions</h3>
<p>Returns a hashref representing the contents of the index. The keys are the paths to the distributions (as they appear in the index). The values are data structures that look like this:</p>

<pre>  {
    path     =&gt; 'A/AU/AUTHOR/FooBar-1.0.tar.gz',
    source   =&gt; 'http://some.cpan.mirror'
    packages =&gt; [ ## See package structure below ## ]
  }
</pre> <h3>packages</h3>
<p>Returns a hashref representing the contents of the index. The keys are the names of packages. The values are data structures that look like this:</p>

<pre>  {
    name         =&gt; 'Foo',
    version      =&gt; '1.0',
    distribution =&gt; 'A/AU/AUTHOR/FooBar-1.0.tar.gz'
  }
</pre> <h2>MOTIVATION</h2>
<p>There are numerous existing modules for parsing the <i>02packages.details.txt</i> file, but I wasn't completely happy with any of them. Most of the existing modules transform the data into various flavors of Distribution and Package objects. But I'm not ready to commit to any particular API for Distributions and Packages (not even one of my own). So Package::Locator::Index exposes the index data as simple data structures.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Imaginative Software Systems.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

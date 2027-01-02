---
title: "Package::Locator(3)"
name: "package-locator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-package-locator/"
description: "Package::Locator – Find a package among CPAN-like repositories"
---

<p>Package::Locator – Find a package among CPAN-like repositories</p> <h2>VERSION</h2>
<p>version 0.010</p> <h2>SYNOPSIS</h2>
<pre><code>  use Package::Locator;
  # Basic search...
  my $locator = Package::Locator-&gt;new();
  my $url = locator-&gt;locate( package =&gt; 'Test::More' );
  # Search for first within multiple repositories:
  my $repos = [ qw(http://cpan.pair.com http://my.company.com/DPAN) ];
  my $locator = Package::Locator-&gt;new( repository_urls =&gt; $repos );
  my $url = locator-&gt;locate( package =&gt; 'Test::More' );
  # Search for first where version &gt;= 0.34:
  my $repos = [ qw(http://cpan.pair.com http://my.company.com/DPAN) ];
  my $locator = Package::Locator-&gt;new( repository_urls =&gt; $repos );
  my $url = locator-&gt;locate( package =&gt; 'Test::More' version =&gt; 0.34);
  # Search for latest where version  &gt;= 0.34:
  my $repos = [ qw(http://cpan.pair.com http://my.company.com/DPAN) ];
  my $locator = Package::Locator-&gt;new( repository_urls =&gt; $repos );
  my $url = locator-&gt;locate( package =&gt; 'Test::More' version =&gt; 0.34, latest =&gt; 1);
  # Search for specific dist on multiple repositories...:
  my $repos = [ qw(http://cpan.pair.com http://my.company.com/DPAN) ];
  my $locator = Package::Locator-&gt;new( repository_urls =&gt; $repos );
  my $url = locator-&gt;locate( distribution =&gt; 'A/AU/AUTHOR/Foo-1.0.tar.gz');</code></pre><h2>DESCRIPTION</h2>
<p>Package::Locator attempts to answer the question: &quot;Where can I find a distribution that will provide this package?&quot; The answer is divined by searching the indexes for one or more CPAN-like repositories. If you also provide a specific version number, Package::Locator will attempt to find a distribution with that version of the package, or higher. You can also ask to find the latest version of a package across all the indexes.</p>
<p>Package::Locator only looks at the index files for each repository, and those indexes only contain information about the latest versions of the packages within that repository. So Package::Locator is not BackPAN magic -- you cannot use it to find precisely which distribution a particular package (or file) came from. For that stuff, see &quot;/See Also&quot;.</p> <h2>CONSTRUCTOR</h2> <h3>new( %attributes )</h3>
<p>All the attributes listed below can be passed to the constructor, and retrieved via accessor methods with the same name. All attributes are read-only, and cannot be changed once the object is constructed.</p> <h2>ATTRIBUTES</h2> <h3>repository_urls =&gt; [ qw(http://somewhere http://somewhere.else) ]</h3>
<p>An array reference containing the base URLs of the repositories you want to search. These are usually CPAN mirrors, but can be any website or local directory that is organized in a CPAN-like structure. For each request, repositories are searched in the order you specified them here. This defaults to http://cpan.perl.org.</p> <h3>user_agent =&gt; $user_agent_obj</h3>
<p>The LWP::UserAgent object that will fetch index files. If you do not provide a user agent, then a default one will be constructed for you.</p> <h3>cache_dir =&gt; '/some/directory/path'</h3>
<p>The path (as a string or Path::Class::Dir object) to a directory where the index file will be cached. If the directory does not exist, it will be created for you. If you do not specify a cache directory, then a temporary directory will be used. The temporary directory will be deleted when your application terminates.</p> <h3>force =&gt; $boolean</h3>
<p>Causes any cached index files to be removed, thus forcing a new one to be downloaded when the object is constructed. This only has effect if you specified the &quot;cache_dir&quot; attribute. The default is false.</p> <h2>METHODS</h2> <h3><b>indexes()</b></h3>
<p>Returns a list of Package::Locator::Index objects representing the indexes of each of the repositories. The indexes are only populated on-demand when the &quot;locate&quot; method is called. The order of the indexes is the same as the order of the repositories defined by the &quot;repository_urls&quot; attribute.</p> <h3>locate( package =&gt; 'Foo::Bar' )</h3> <h3>locate( package =&gt; 'Foo::Bar', latest =&gt; 1 )</h3> <h3>locate( package =&gt; 'Foo::Bar', version =&gt; '1.2')</h3> <h3>locate( package =&gt; 'Foo::Bar', version =&gt; '1.2', latest =&gt; 1 )</h3> <h3>locate ( distribution =&gt; 'A/AU/AUTHOR/Foo-Bar-1.0.tar.gz' )</h3>
<p>Given the name of a package, searches all the repository indexes and returns the URL to a distribution containing that requested package, or the distribution you requested.</p>
<p>If you also specify a &quot;version&quot;, then you'll always get a distribution that contains that version of the package or higher. If you also specify &quot;latest&quot; then you'll always get the distribution that contains the latest version of the package that can be found in all the indexes. Otherwise you'll just get the first distribution we can find that satisfies your request.</p>
<p>If you give a distribution path instead, then you'll just get back the URL to the first distribution we find at that path in any of the repository indexes.</p>
<p>If neither the package nor the distribution path can be found in any of the indexes, returns undef.</p> <h3><b>clear_cache()</b></h3>
<p>Deletes the cached index files. Any subsequent calls to the &quot;locate&quot; method will cause the index files to be fetched anew.</p> <h2>MOTIVATION</h2>
<p>The CPAN module also provides a mechanism for locating packages or distributions, much like Package::Locator does. However, CPAN assumes that all repositories are CPAN mirrors, so it only searches the first repository that it can contact.</p>
<p>My secret ambition is to fill the world with lots of DarkPAN repositories -- each with its own set of distributions. For that scenario, I need to search multiple repositories at the same time.</p> <h2>SEE ALSO</h2>
<p>If you need to locate a distribution that contains a precise version of a file rather than just a version that is &quot;new enough&quot;, then look at some of these:</p>
<p>Dist::Surveyor</p>
<p>BackPAN::Index</p>
<p>BackPAN::Version::Discover</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Package::Locator
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>Search CPAN <p>The default CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://search.cpan.org/dist/Package-Locator&gt;</p> </li> <li>CPAN Ratings <p>The CPAN Ratings is a website that allows community ratings and reviews of Perl modules.</p> <p>&lt;http://cpanratings.perl.org/d/Package-Locator&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smokers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/P/Package-Locator&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Package-Locator&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Package::Locator&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>&lt;https://github.com/thaljef/Package-Locator/issues&gt;</p> <h3>Source Code</h3>
<p>&lt;https://github.com/thaljef/Package-Locator&gt;</p>

<pre>  git clone git://github.com/thaljef/Package-Locator.git
</pre> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Imaginative Software Systems.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

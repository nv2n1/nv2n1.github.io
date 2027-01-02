---
title: "MetaCPAN::Client(3)"
name: "metacpan-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client/"
description: "MetaCPAN::Client – A comprehensive, DWIM-featured client to the MetaCPAN API"
---

<p>MetaCPAN::Client – A comprehensive, DWIM-featured client to the MetaCPAN API</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    # simple usage
    my $mcpan  = MetaCPAN::Client-&gt;new();
    my $author = $mcpan-&gt;author('XSAWYERX');
    my $dist   = $mcpan-&gt;distribution('MetaCPAN-Client');
    # advanced usage with cache (contributed by Kent Fredric)
    use CHI;
    use WWW::Mechanize::Cached;
    use HTTP::Tiny::Mech;
    use MetaCPAN::Client;
    my $mcpan = MetaCPAN::Client-&gt;new(
      ua =&gt; HTTP::Tiny::Mech-&gt;new(
        mechua =&gt; WWW::Mechanize::Cached-&gt;new(
          cache =&gt; CHI-&gt;new(
            driver   =&gt; 'File',
            root_dir =&gt; '/tmp/metacpan-cache',
          ),
        ),
      ),
    );
    # now $mcpan caches results</code></pre><h2>DESCRIPTION</h2>
<p>This is a hopefully-complete API-compliant client to MetaCPAN (&lt;https://metacpan.org&gt;) with DWIM capabilities, to make your life easier.</p> <h2>ATTRIBUTES</h2> <h3>request</h3>
<p>Internal attribute representing the request object making the request to MetaCPAN and analyzing the results. You probably don't want to set this, nor should you have any usage of it.</p> <h3>ua</h3>
<p>If provided, MetaCPAN::Client::Request will use the user agent object instead of the default, which is HTTP::Tiny.</p>
<p>Then it can be used to fetch the user agent object used by MetaCPAN::Client::Request.</p> <h3>domain</h3>
<p>If given, will be used to alter the API domain.</p> <h3>debug</h3>
<p>If given, errors will include some low-level detailed message.</p> <h2>METHODS</h2> <h3>author</h3>
<pre>    my $author = $mcpan-&gt;author('XSAWYERX');
    my $author_resultset = $mcpan-&gt;author($search_spec);
</pre>
<p>Finds an author by either its PAUSE ID or by a search spec defined by a hash reference. Since it is common to many other searches, it is explained below under &quot;SEARCH SPEC&quot;.</p>
<p>Returns a MetaCPAN::Client::Author object on a simple search (PAUSE ID), or a MetaCPAN::Client::ResultSet object populated with MetaCPAN::Client::Author objects on a complex (search spec based) search.</p> <h3>cover</h3>
<pre>    my $cover = $mcpan-&gt;cover('Moose-2.2007');
</pre>
<p>Returns a MetaCPAN::Client::Cover object.</p> <h3>cve</h3>
<pre>    my $cve = $mcpan-&gt;cve('CPANSA-DBD-SQLite-2019-5018');
</pre>
<p>Returns a MetaCPAN::Client::Cve object.</p> <h3>distribution</h3>
<pre>    my $dist = $mcpan-&gt;distribution('MetaCPAN-Client');
    my $dist_resultset = $mcpan-&gt;distribution($search_spec);
</pre>
<p>Finds a distribution by either its distribution name or by a search spec defined by a hash reference. Since it is common to many other searches, it is explained below under &quot;SEARCH SPEC&quot;.</p>
<p>Returns a MetaCPAN::Client::Distribution object on a simple search (distribution name), or a MetaCPAN::Client::ResultSet object populated with MetaCPAN::Client::Distribution objects on a complex (search spec based) search.</p> <h3>file</h3>
<p>Returns a MetaCPAN::Client::File object.</p> <h3>favorite</h3>
<pre>    my $favorite_resultset = $mcpan-&gt;favorite({ distribution =&gt; 'Moose' });
</pre>
<p>Returns a MetaCPAN::Client::ResultSet object containing MetaCPAN::Client::Favorite results.</p> <h3>release</h3>
<pre>    my $release = $mcpan-&gt;release('MetaCPAN-Client');
    my $release_resultset = $mcpan-&gt;release($search_spec);
</pre>
<p>Finds a release by either its distribution name or by a search spec defined by a hash reference. Since it is common to many other searches, it is explained below under &quot;SEARCH SPEC&quot;.</p>
<p>Returns a MetaCPAN::Client::Release object on a simple search (release name), or a MetaCPAN::Client::ResultSet object populated with MetaCPAN::Client::Release objects on a complex (search spec based) search.</p> <h3>mirror</h3>
<pre>    my $mirror = $mcpan-&gt;mirror('kr.freebsd.org');
</pre>
<p>Returns a MetaCPAN::Client::Mirror object.</p> <h3>module</h3>
<pre>    my $module = $mcpan-&gt;module('MetaCPAN::Client');
    my $module_resultset = $mcpan-&gt;module($search_spec);
</pre>
<p>Finds a module by either its module name or by a search spec defined by a hash reference. Since it is common to many other searches, it is explained below under &quot;SEARCH SPEC&quot;.</p>
<p>Returns a MetaCPAN::Client::Module object on a simple search (module name), or a MetaCPAN::Client::ResultSet object populated with MetaCPAN::Client::Module objects on a complex (search spec based) search.</p> <h3>package</h3>
<pre>    my $package = $mcpan-&gt;package('MooseX::Types');
</pre>
<p>Returns a MetaCPAN::Client::Package object.</p> <h3>permission</h3>
<pre>    my $permission = $mcpan-&gt;permission('MooseX::Types');
</pre>
<p>Returns a MetaCPAN::Client::Permission object.</p> <h3>reverse_dependencies</h3>
<pre>    my $deps_resultset = $mcpan-&gt;reverse_dependencies('Search::Elasticsearch');
</pre>
<p>all MetaCPAN::Client::Release objects of releases that are directly dependent on a given module, returned as MetaCPAN::Client::ResultSet.</p> <h3>rev_deps</h3>
<p>Alias to &quot;reverse_dependencies&quot; described above.</p> <h3>autocomplete</h3>
<pre>    my $ac = $mcpan-&gt;autocomplete('Danc');
</pre>
<p>Call the search/autocomplete endpoint with a query string.</p>
<p>Returns an array reference.</p> <h3>autocomplete_suggest</h3>
<pre>    my $ac = $mcpan-&gt;autocomplete_suggest('Moo');
</pre>
<p>Call the search/autocomplete/suggest endpoint with a query string.</p>
<p>Returns an array reference.</p> <h3>recent</h3>
<pre>    my $recent_resultset = $mcpan-&gt;recent(10);
    my $recent_resultset = $mcpan-&gt;recent('today');
</pre>
<p>return the latest N releases, or all releases from today.</p>
<p>returns a MetaCPAN::Client::ResultSet of MetaCPAN::Client::Release.</p> <h3>pod</h3>
<p>Get POD for given file/module name. returns a MetaCPAN::Client::Pod object, which supports various output formats (html, plain, x_pod &amp; x_markdown).</p>

<pre>    my $pod = $mcpan-&gt;pod('Moo')-&gt;html;
    my $pod = $mcpan-&gt;pod('Moo', { url_prefix =&gt; $prefix })-&gt;html;
</pre> <h3>download_url</h3>
<p>Retrieve information from the 'download_url' endpoint</p>

<pre>    my $download_url = $mcpan-&gt;download_url($distro, [$version_or_range, $dev]);
    # request the last available version
    my $download_url = $mcpan-&gt;download_url('Moose');
    # request an older version
    my $download_url = $mcpan-&gt;download_url('Moose', '1.01');
    # using a range
    my $download_url = $mcpan-&gt;download_url('Moose', '&lt;=1.01');
    my $download_url = $mcpan-&gt;download_url('Moose', '&gt;1.01,&lt;=2.00');
</pre>
<p>Range operators are '== != &lt;= &gt;= &lt; &gt; !'. You can use a comma ',' to add multiple rules.</p>

<pre>    # requesting dev release
    my $download_url = $mcpan-&gt;download_url('Moose', '&gt;1.01', 1);
</pre>
<p>Returns a MetaCPAN::Client::DownloadURL object</p> <h3>count</h3>
<p>Returns the count of records in a given index.</p>

<pre>    my $count = $mcpan-&gt;count('release');
</pre> <h3>all</h3>
<p>Retrieve all matches for authors/modules/distributions/favorites/files/permissions/packages/covers/cves or releases.</p>

<pre>    my $all_releases = $mcpan-&gt;all('releases')
</pre>
<p>When called with a second parameter containing a hash ref, will support the following keys:</p>
<p><i>fields</i></p>
<p>See SEARCH PARAMS.</p>

<pre>   my $all_releases_resultset = $mcpan-&gt;all('releases', { fields =&gt; [...] })
</pre>
<p><i>_source</i></p>
<p>See SEARCH PARAMS.</p>

<pre>   my $all_releases_resultset = $mcpan-&gt;all('releases', { _source =&gt; [...] })
</pre>
<p><i>es_filter</i></p>
<p>Pass a raw Elasticsearch filter structure to reduce the number of elements returned by the query.</p>

<pre>    my $some_releases_resultset = $mcpan-&gt;all('releases', { es_filter =&gt; {...} })
</pre> <h3>BUILDARGS</h3>
<p>Internal construction wrapper. Do not use.</p> <h2>SEARCH PARAMS</h2>
<p>Most searches take params as an optional hash-ref argument. these params will be passed to the search action.</p>
<p>In non-scrolled searches, 'fields' filter is the only supported parameter ATM.</p> <h3>fields</h3>
<p>Filter the fields to reduce the amount of data pulled from MetaCPAN. can be passed as a csv list or an array ref.</p>

<pre>    my $module = $mcpan-&gt;module('Moose', { fields =&gt; &quot;version,author&quot; });
    my $module = $mcpan-&gt;module('Moose', { fields =&gt; [qw/version author/] });
</pre> <h3>_source</h3>
<p>Note: this param and its description are a bit too Elasticsearch specific. just like 'es_filter' - use only if you know what you're dealing with.</p>
<p>Some fields are not indexed in Elasticsearch but stored as part of the entire document.</p>
<p>These fields can still be read, but without the internal Elasticsearch optimizations and the server will internally read the whole document.</p>
<p>Why do we even need those? because we don't index everything and some things we can't to begin with (like non-leaf fields that hold a structure)</p>

<pre>    my $module_resultset = $mcpan-&gt;all('releases', { _source =&gt; &quot;stat&quot; });
</pre> <h3>scroller_time</h3>
<p>Note: please use with caution.</p>
<p>This parameter will set the maximum lifetime of the Elasticsearch scroller on the server (default = '5m'). Normally you do not need to set this value (as tweaking this value can affect resources on the server). In case you do, you probably need to check the efficiency of your code/queries. (Feel free to reach out to us for assistance).</p>

<pre>    my $module = $mcpan-&gt;all('releases', { scroller_time =&gt; '3m' });
</pre> <h3>scroller_size</h3>
<p>Note: please use with caution.</p>
<p>This parameter will set the buffer size to be pulled from Elasticsearch when scrolling (default = 1000). This will affect query performance and memory usage, but you will still get an iterator back to fetch one object at a time.</p>

<pre>    my $module = $mcpan-&gt;all('releases', { scroller_size =&gt; 500 });
</pre>
<p><i>sort</i></p>
<p>Pass a raw Elasticsearch sort specification for the query.</p>

<pre>    my $some_releases = $mcpan-&gt;all('releases', { sort =&gt; [{ date =&gt; { order =&gt; 'desc' } }] })
</pre>
<p>Note: this param and is a bit too specific to Elasticsearch. Just like &quot;es_filter&quot;, only use this if you know what you're dealing with.</p> <h2>SEARCH SPEC</h2>
<p>The hash-based search spec is common to many searches. It is quite feature-rich and allows you to disambiguate different types of searches.</p>
<p>Basic search specs just contain a hash of keys and values:</p>

<pre>    my $author = $mcpan-&gt;author( { name =&gt; 'Micha Nasriachi' } );
    # the following is the same as -&gt;author('MICKEY')
    my $author = $mcpan-&gt;author( { pauseid =&gt; 'MICKEY' } );
    # find all people named Dave, not covering Davids
    # will return a resultset
    my $daves = $mcpan-&gt;author( { name =&gt; 'Dave *' } );
</pre> <h3>OR</h3>
<p>If you want to do a more complicated query that has an <i>OR</i> condition, such as &quot;this or that&quot;, you can use the following syntax with the &quot;either&quot; key:</p>

<pre>    # any author named &quot;Dave&quot; or &quot;David&quot;
    my $daves = $mcpan-&gt;author( {
        either =&gt; [
            { name =&gt; 'Dave *'  },
            { name =&gt; 'David *' },
        ]
    } );
</pre> <h3>AND</h3>
<p>If you want to do a more complicated query that has an <i>AND</i> condition, such as &quot;this and that&quot;, you can use the following syntax with the &quot;all&quot; key:</p>

<pre>    # any users named 'John' with a Gmail account
    my $johns = $mcpan-&gt;author( {
        all =&gt; [
            { name  =&gt; 'John *'     },
            { email =&gt; '*gmail.com' },
        ]
    } );
</pre>
<p>Or, to get either the given version of a release, or the latest:</p>

<pre>    my $releases = $mcpan-&gt;release( {
        all =&gt; [
          { distribution =&gt; 'GraphViz2' },
          ($version ? { version =&gt; $version } : { status =&gt; 'latest' }),
        ],
    } );
</pre>
<p>If you want to do something even more complicated, You can also nest your queries, e.g.:</p>

<pre>    my $gmail_daves_or_cpan_sams = $mcpan-&gt;author( {
        either =&gt; [
            { all =&gt; [ { name =&gt; 'Dave *'  },
                       { email =&gt; '*gmail.com' } ]
            },
            { all =&gt; [ { name =&gt; 'Sam *' },
                       { email =&gt; '*cpan.org' } ]
            },
        ],
    } );
</pre> <h3>NOT</h3>
<p>If you want to filter out some of the results of an either/all query adding a <i>NOT</i> filter condition, such as &quot;not these&quot;, you can use the following syntax with the &quot;not&quot; key:</p>

<pre>    # any author named &quot;Dave&quot; or &quot;David&quot;
    my $daves = $mcpan-&gt;author( {
        either =&gt; [
            { name =&gt; 'Dave *'  },
            { name =&gt; 'David *' },
        ],
        not =&gt; [
            { email =&gt; '*gmail.com' },
        ],
    } );
</pre> <h2>DESIGN</h2>
<p>This module has three purposes:</p>
<ul> <li>Provide 100% of the MetaCPAN API <p>This module will be updated regularly on every MetaCPAN API change, and intends to provide the user with as much of the API as possible, no shortcuts. If it's documented in the API, you should be able to do it.</p> <p>Because of this design decision, this module has an official MetaCPAN namespace with the blessing of the MetaCPAN developers.</p> <p>Notice this module currently only provides the beta API, not the old soon-to-be-deprecated API.</p> </li> <li>Be lightweight, to allow flexible usage <p>While many modules would help make writing easier, it's important to take into account how they affect your compile-time, run-time, overall memory consumption, and CPU usage.</p> <p>By providing a slim interface implementation, more users are able to use this module, such as long-running processes (like daemons), CLI or GUI applications, cron jobs, and more.</p> </li> <li>DWIM <p>While it's possible to access the methods defined by the API spec, there's still a matter of what you're really trying to achieve. For example, when searching for <i>&quot;Dave&quot;</i>, you want to find both <i>Dave Cross</i> and <i>Dave Rolsky</i> (and any other <i>Dave</i>), but you also want to search for a PAUSE ID of <i>DAVE</i>, if one exists.</p> <p>This is where DWIM comes in. This module provides you with additional generic methods which will try to do what they think you want.</p> <p>Of course, this does not prevent you from manually using the API methods. You still have full control over that, if that's what you wish.</p> <p>You can (and should) read up on the general methods, which will explain how their DWIMish nature works, and what searches they run.</p> </li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

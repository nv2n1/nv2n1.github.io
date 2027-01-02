---
title: "Perldoc::Search(3)"
name: "perldoc-search"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perldoc-search/"
description: "Perldoc::Search – Index and Search local Perl Documentation"
---

<p>Perldoc::Search – Index and Search local Perl Documentation</p> <h2>SYNOPSIS</h2>
<pre><code>    #######################################
    # Command line utility:
    #######################################
        # This is permanent and needs to be performed only once
        # (or if new documentation gets installed).
    $ perldig -u 
        # Then, search:
    $ perldig log AND apache AND connect
     1) CGI/Carp.pm                    2) CGI/Prototype.pm              
     3) DBI/Changes.pm                 4) DBI/Changes.pm                
    Enter number of choice:
      
    #######################################
    # API
    #######################################
    use  Perldoc::Search;
    my $searcher = Perldoc::Search-&gt;new();
        # This is permanent and needs to be performed only once
        # (or if new documentation gets installed).
    $searcher-&gt;update();
        # Then, search:
    for my $hit ($searcher-&gt;search("log AND apache")) {
        print $hit-&gt;path(), "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Perldoc::Search&quot; uses the swish-e engine to index the local Perl documentation. It provides both the command line utility &quot;perldig&quot; and an API to perform searches on the index. It uses &quot;SWISH::API::Common&quot; as the indexing and search engine.</p>
<p>Most likely, you will want the command line utility &quot;perldig&quot;, please check the documentation that comes with it by calling</p>

<pre>    perldoc perldig
</pre>
<p>In case you're interested in the API, read on.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $searcher = Perldoc::Search-$&lt;gt&quot;<b>new()</b>&gt;</dt> 
<dd>Instantiates a searcher object. Usually takes no parameters. <p>If you like to modify the searched directories or want to pass different options to &quot;SWISH::API::Common&quot;, go ahead:</p>  <pre>    use Config;
    my $searcher = Perldoc::Search-&gt;new(
        dirs =&gt; [$Config{installsitearch},
                 $Config{installsitelib},
                 $Config{installarchlib},
                 $Config{installprivlib},
                ],
        swish_options =&gt; {
            swish_adm_dir =&gt; &quot;$ENV{HOME}/.perldig&quot;,
        }
    );
    </pre> </dd> 
<dt>&quot;$searcher-&quot;<b>update()</b>&gt;</dt> 
<dd>Update the index. This operation might take a couple of minutes.</dd> 
<dt>&quot;my @hits = $searcher-&quot;search(&quot;log AND apache&quot;)&gt;</dt> 
<dd>Perform a search on the index with the given query. Returns a list of result objects.  <pre>         # Search documents containing
         # both &quot;foo&quot; and &quot;bar&quot;
     for my $hit ($swish-&gt;search(&quot;foo AND bar&quot;)) {
         print $hit-&gt;path(), &quot;\n&quot;;
     }
    </pre> </dd>
</dl> <h2>LEGALESE</h2>
<p>Copyright 2005 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2005, Mike Schilli &lt;cpan@perlmeister.com&gt;</p>

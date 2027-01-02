---
title: "Pithub::SearchV3(3)"
name: "pithub-searchv3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-searchv3/"
description: "Pithub::SearchV3 – Github v3 Search API"
---

<p>Pithub::SearchV3 – Github v3 Search API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>issues</h3>
<dl> 
<dt>•</dt> 
<dd>Find issues by state and keyword.  <pre>    GET /search/issues
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::Search-&gt;new;
    my $result = $search-&gt;issues(
        q =&gt; 'some keyword',
    );
    </pre> </dd>
</dl> <h3>repos</h3>
<dl> 
<dt>•</dt> 
<dd>Find repositories by keyword.  <pre>    GET /search/repositories
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::SearchV3-&gt;new;
    my $result = $search-&gt;repos(
        q =&gt; 'github language:Perl',
    );
    </pre> </dd>
</dl> <h3>users</h3>
<dl> 
<dt>•</dt> 
<dd>Find users by keyword.  <pre>    GET /search/users
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::SearchV3-&gt;new;
    my $result = $search-&gt;users(
        q =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>code</h3>
<dl> 
<dt>•</dt> 
<dd>Search code by keyword.  <pre>    GET /search/code
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::SearchV3-&gt;new;
    my $result = $search-&gt;code(
        q =&gt; 'addClass repo:jquery/jquery',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Pithub::Search(3)"
name: "pithub-search"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-search/"
description: "Pithub::Search – Github legacy Search API"
---

<p>Pithub::Search – Github legacy Search API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>email</h3>
<dl> 
<dt>•</dt> 
<dd>This API call is added for compatibility reasons only. There's no guarantee that full email searches will always be available.  <pre>    GET /legacy/user/email/:email
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::Search-&gt;new;
    my $result = $search-&gt;email(
        email =&gt; 'plu@pqpq.de',
    );
    </pre> </dd>
</dl> <h3>issues</h3>
<dl> 
<dt>•</dt> 
<dd>Find issues by state and keyword.  <pre>    GET /legacy/issues/search/:owner/:repository/:state/:keyword
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::Search-&gt;new;
    my $result = $search-&gt;issues(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        state   =&gt; 'open',
        keyword =&gt; 'some keyword',
    );
    </pre> </dd>
</dl> <h3>repos</h3>
<dl> 
<dt>•</dt> 
<dd>Find repositories by keyword. Note, this legacy method does not follow the v3 pagination pattern. This method returns up to 100 results per page and pages can be fetched using the start_page parameter.  <pre>    GET /legacy/repos/search/:keyword
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::Search-&gt;new;
    my $result = $search-&gt;repos(
        keyword =&gt; 'github',
        params  =&gt; {
            language   =&gt; 'Perl',
            start_page =&gt; 0,
        }
    );
    </pre> </dd>
</dl> <h3>users</h3>
<dl> 
<dt>•</dt> 
<dd>Find users by keyword.  <pre>    GET /legacy/user/search/:keyword
    </pre> <p>Examples:</p>  <pre>    my $search = Pithub::Search-&gt;new;
    my $result = $search-&gt;users(
        keyword =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

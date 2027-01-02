---
title: "Pithub::Result(3)"
name: "pithub-result"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-result/"
description: "Pithub::Result – Github v3 result object"
---

<p>Pithub::Result – Github v3 result object</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>Every method call which maps directly to a Github API call returns a Pithub::Result object. Once you got the result object, you can set attributes on them or call methods.</p> <h2>ATTRIBUTES</h2> <h3>auto_pagination</h3>
<p>If you set this to true and use the &quot;next&quot; method to iterate over the result rows, it will call automatically &quot;next_page&quot; for you until you got all the results. Be careful using this feature, if there are 100 pages, this will make 100 API calls. By default it's off. Instead of setting it per Pithub::Result you can also set it directly on any of the Pithub API objects.</p>
<p>Examples:</p>

<pre>    my $r = Pithub::Repos-&gt;new;
    my $result = $r-&gt;list( user =&gt; 'rjbs' );
    # This would just show the first 30 by default
    while ( my $row = $result-&gt;next ) {
        printf &quot;%s: %s\n&quot;, $row-&gt;{name}, $row-&gt;{description};
    }
    # Let's do the same thing using auto_pagination to fetch all
    $result = $r-&gt;list( user =&gt; 'rjbs' );
    $result-&gt;auto_pagination(1);
    while ( my $row = $result-&gt;next ) {
        printf &quot;%s: %s\n&quot;, $row-&gt;{name}, $row-&gt;{description};
    }
    # Turn auto_pagination on for all L&lt;Pithub::Result&gt; objects
    my $p = Pithub::Repos-&gt;new( auto_pagination =&gt; 1 );
    my $result = $p-&gt;list( user =&gt; 'rjbs' );
    while ( my $row = $result-&gt;next ) {
        printf &quot;%s: %s\n&quot;, $row-&gt;{name}, $row-&gt;{description};
    }
</pre> <h3>content</h3>
<p>The decoded JSON response. May be an arrayref or hashref, depending on the API call. For some calls there is no content at all.</p> <h3>first_page_uri</h3>
<p>The extracted value from the &quot;Link&quot; header for the first page. This can return undef.</p> <h3>last_page_uri</h3>
<p>The extracted value from the &quot;Link&quot; header for the last page. This can return undef.</p> <h3>next_page_uri</h3>
<p>The extracted value from the &quot;Link&quot; header for the next page. This can return undef.</p> <h3>prev_page_uri</h3>
<p>The extracted value from the &quot;Link&quot; header for the previous page. This can return undef.</p> <h3>response</h3>
<p>The HTTP::Response object.</p> <h3>utf8</h3>
<p>This can set utf8 flag.</p> <h2>METHODS</h2> <h3>raw_content</h3>
<p>Returns the content of the API response as a string, it will probably be JSON.</p> <h3>request</h3>
<p>Returns the HTTP::Request object used to make the API call.</p> <h3>code</h3>
<p>Returns the HTTP code from the API call.</p> <h3>success</h3>
<p>Returns whether the API call was successful.</p> <h3>count</h3>
<p>Returns the count of the elements in &quot;content&quot;. If the result is not an arrayref but a hashref, it will still return 1. Some calls return an empty hashref, for those calls it returns 0.</p> <h3>first</h3>
<p>Return the first element from &quot;content&quot; if &quot;content&quot; is an arrayref. If it's a hashref, it returns just that.</p> <h3>first_page</h3>
<p>Get the Pithub::Result of the first page. Returns undef if there is no first page (if you're on the first page already or if there is no pages at all).</p> <h3>get_page</h3>
<p>Get the Pithub::Result for a specific page. The parameter is not validated, if you hit a page that does not exist, the Github API will tell you so. If there is only one page, this method will return undef, no matter which page you ask for, even for page 1.</p> <h3>last_page</h3>
<p>Get the Pithub::Result of the last page. Returns undef if there is no last page (if you're on the last page already or if there is only one page or no pages at all).</p> <h3>next</h3>
<p>Most of the results returned by the Github API calls are arrayrefs of hashrefs. The data structures can be retrieved directly by calling &quot;content&quot;. Besides that it's possible to iterate over the results using this method.</p>
<p>Examples:</p>

<pre>    my $r = Pithub::Repos-&gt;new;
    my $result = $r-&gt;list( user =&gt; 'rjbs' );
    while ( my $row = $result-&gt;next ) {
        printf &quot;%s: %s\n&quot;, $row-&gt;{name}, $row-&gt;{description};
    }
</pre> <h3>next_page</h3>
<p>Get the Pithub::Result of the next page. Returns undef if there is no next page (there's only one page at all).</p>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>List all followers in order, from the first one on the first page to the last one on the last page. See also &quot;auto_pagination&quot;.  <pre>    my $followers = Pithub-&gt;new-&gt;users-&gt;followers;
    my $result = $followers-&gt;list( user =&gt; 'rjbs' );
    do {
        if ( $result-&gt;success ) {
            while ( my $row = $result-&gt;next ) {
                printf &quot;%s\n&quot;, $row-&gt;{login};
            }
        }
    } while $result = $result-&gt;next_page;
    </pre> <p>The nature of the implementation requires you here to do a &quot;do { ... } while ...&quot; loop. If you're going to fetch all results of all pages, I suggest to use the &quot;auto_pagination&quot; feature, it's much more convenient.</p> </dd>
</dl> <h3>prev_page</h3>
<p>Get the Pithub::Result of the previous page. Returns undef if there is no previous page (you're on the first page).</p>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>List all followers in reverse order, from the last one on the last page to the first one on the first page. See also &quot;auto_pagination&quot;.  <pre>    my $followers = Pithub-&gt;new-&gt;users-&gt;followers;
    my $result = $followers-&gt;list( user =&gt; 'rjbs' )-&gt;last_page;    # this makes two requests!
    do {
        if ( $result-&gt;success ) {
            while ( my $row = $result-&gt;next ) {
                printf &quot;%s\n&quot;, $row-&gt;{login};
            }
        }
    } while $result = $result-&gt;prev_page;
    </pre> </dd>
</dl> <h3>etag</h3>
<p>Returns the value of the &quot;ETag&quot; http header.</p> <h3>ratelimit</h3>
<p>Returns the value of the &quot;X-Ratelimit-Limit&quot; http header.</p> <h3>ratelimit_remaining</h3>
<p>Returns the value of the &quot;X-Ratelimit-Remaining&quot; http header.</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

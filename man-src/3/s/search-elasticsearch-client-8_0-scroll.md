---
title: "Search::Elasticsearch::Client::8_0::Scroll(3)"
name: "search-elasticsearch-client-8_0-scroll"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-scroll/"
description: "Search::Elasticsearch::Client::8_0::Scroll – A helper module for scrolled searches"
---

<p>Search::Elasticsearch::Client::8_0::Scroll – A helper module for scrolled searches</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::Elasticsearch;
    my $es     = Search::Elasticsearch-&gt;new;
    my $scroll = $es-&gt;scroll_helper(
        index       =&gt; 'my_index',
        body =&gt; {
            query   =&gt; {...},
            size    =&gt; 1000,
            sort    =&gt; '_doc'
        }
    );
    say "Total hits: ". $scroll-&gt;total;
    while (my $doc = $scroll-&gt;next) {
        # do something
    }</code></pre><h2>DESCRIPTION</h2>
<p>A <i>scrolled search</i> is a search that allows you to keep pulling results until there are no more matching results, much like a cursor in an SQL database.</p>
<p>Unlike paginating through results (with the &quot;from&quot; parameter in <b>search()</b>), scrolled searches take a snapshot of the current state of the index. Even if you keep adding new documents to the index or updating existing documents, a scrolled search will only see the index as it was when the search began.</p>
<p>This module is a helper utility that wraps the functionality of the <b>search()</b> and <b>scroll()</b> methods to make them easier to use.</p>
<p>This class does Search::Elasticsearch::Client::8_0::Role::Scroll and Search::Elasticsearch::Role::Is_Sync.</p> <h2>USE CASES</h2>
<p>There are two primary use cases:</p> <h3>Pulling enough results</h3>
<p>Perhaps you want to group your results by some field, and you don't know exactly how many results you will need in order to return 10 grouped results. With a scrolled search you can keep pulling more results until you have enough. For instance, you can search emails in a mailing list, and return results grouped by &quot;thread_id&quot;:</p>

<pre>    my (%groups,@results);
    my $scroll = $es-&gt;scroll_helper(
        index =&gt; 'my_emails',
        type  =&gt; 'email',
        body  =&gt; { query =&gt; {... some query ... }}
    );
    my $doc;
    while (@results &lt; 10 and $doc = $scroll-&gt;next) {
        my $thread = $doc-&gt;{_source}{thread_id};
        unless ($groups{$thread}) {
            $groups{$thread} = [];
            push @results, $groups{$thread};
        }
        push @{$groups{$thread}},$doc;
    }
</pre> <h3>Extracting all documents</h3>
<p>Often you will want to extract all (or a subset of) documents in an index. If you want to change your type mappings, you will need to reindex all of your data. Or perhaps you want to move a subset of the data in one index into a new dedicated index. In these cases, you don't care about sort order, you just want to retrieve all documents which match a query, and do something with them. For instance, to retrieve all the docs for a particular &quot;client_id&quot;:</p>

<pre>    my $scroll = $es-&gt;scroll_helper(
        index       =&gt; 'my_index',
        size        =&gt; 1000,
        body        =&gt; {
            query =&gt; {
                match =&gt; {
                    client_id =&gt; 123
                }
            },
            sort =&gt; '_doc'
        }
    );
    while (my $doc = $scroll-&gt;next) {
        # do something
    }
</pre>
<p>Very often the <i>something</i> that you will want to do with these results involves bulk-indexing them into a new index. The easiest way to do this is to use the built-in &quot;<b>reindex()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct functionality provided by Elasticsearch.</p> <h2>METHODS</h2> <h3>new()</h3>
<pre>    use Search::Elasticsearch;
    my $es = Search::Elasticsearch-&gt;new(...);
    my $scroll = $es-&gt;scroll_helper(
        scroll         =&gt; '1m',            # optional
        %search_params
    );
</pre>
<p>The &quot;<b>scroll_helper()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct method loads Search::Elasticsearch::Client::8_0::Scroll class and calls &quot;<b>new()</b>&quot;, passing in any arguments.</p>
<p>You can specify a &quot;scroll&quot; duration (which defaults to &quot;1m&quot;). Any other parameters are passed directly to &quot;<b>search()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct.</p>
<p>The &quot;scroll&quot; duration tells Elasticearch how long it should keep the scroll alive. <b>Note</b>: this duration doesn't need to be long enough to process all results, just long enough to process a single <b>batch</b> of results. The expiry gets renewed for another &quot;scroll&quot; period every time new a new batch of results is retrieved from the cluster.</p>
<p>By default, the &quot;scroll_id&quot; is passed as the &quot;body&quot; to the scroll request.</p>
<p>The &quot;scroll&quot; request uses &quot;GET&quot; by default. To use &quot;POST&quot; instead, set send_get_body_as to &quot;POST&quot;.</p> <h3>next()</h3>
<pre>    $doc  = $scroll-&gt;next;
    @docs = $scroll-&gt;next($num);
</pre>
<p>The next() method returns the next result, or the next $num results (pulling more results if required). If all results have been exhausted, it returns an empty list.</p> <h3>drain_buffer()</h3>
<pre>    @docs = $scroll-&gt;drain_buffer;
</pre>
<p>The drain_buffer() method returns all of the documents currently in the buffer, without fetching any more from the cluster.</p> <h3>refill_buffer()</h3>
<pre>    $total = $scroll-&gt;refill_buffer;
</pre>
<p>The refill_buffer() method fetches the next batch of results from the cluster, stores them in the buffer, and returns the total number of docs currently in the buffer.</p> <h3>buffer_size()</h3>
<pre>    $total = $scroll-&gt;buffer_size;
</pre>
<p>The buffer_size() method returns the total number of docs currently in the buffer.</p> <h3>finish()</h3>
<pre>    $scroll-&gt;finish;
</pre>
<p>The finish() method clears out the buffer, sets &quot;<b>is_finished()</b>&quot; to &quot;true&quot; and tries to clear the &quot;scroll_id&quot; on Elasticsearch. This API is only supported since v0.90.6, but the call to &quot;clear_scroll&quot; is wrapped in an &quot;eval&quot; so the finish() method can be safely called with any version of Elasticsearch.</p>
<p>When the $scroll instance goes out of scope, &quot;<b>finish()</b>&quot; is called automatically if required.</p> <h3>is_finished()</h3>
<pre>    $bool = $scroll-&gt;is_finished;
</pre>
<p>A flag which returns &quot;true&quot; if all results have been processed or &quot;<b>finish()</b>&quot; has been called.</p> <h2>INFO ACCESSORS</h2>
<p>The information from the original search is returned via the following accessors:</p> <h3>&quot;total&quot;</h3>
<p>The total number of documents that matched your query.</p> <h3>&quot;max_score&quot;</h3>
<p>The maximum score of any documents in your query.</p> <h3>&quot;aggregations&quot;</h3>
<p>Any aggregations that were specified, or &quot;undef&quot;</p> <h3>&quot;facets&quot;</h3>
<p>Any facets that were specified, or &quot;undef&quot;</p> <h3>&quot;suggest&quot;</h3>
<p>Any suggestions that were specified, or &quot;undef&quot;</p> <h3>&quot;took&quot;</h3>
<p>How long the original search took, in milliseconds</p> <h3>&quot;took_total&quot;</h3>
<p>How long the original search plus all subsequent batches took, in milliseconds.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;<b>search()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct</li> <li>&quot;<b>scroll()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct</li> <li>&quot;<b>reindex()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct</li>
</ul> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

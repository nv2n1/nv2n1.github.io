---
title: "Search::Elasticsearch::Client::8_0::Direct(3)"
name: "search-elasticsearch-client-8_0-direct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct/"
description: "Search::Elasticsearch::Client::8_0::Direct – Thin client with full support for Elasticsearch 8.x APIs"
---

<p>Search::Elasticsearch::Client::8_0::Direct – Thin client with full support for Elasticsearch 8.x APIs</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<p>Create a client:</p><pre><code>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new(
        client =&gt; '8_0::Direct'
    );</code></pre><p>Index a doc:</p><pre><code>    $e-&gt;index(
        index   =&gt; 'my_index',
        type    =&gt; 'blog_post',
        id      =&gt; 123,
        body    =&gt; {
            title   =&gt; "Elasticsearch clients",
            content =&gt; "Interesting content...",
            date    =&gt; "2013-09-23"
        }
    );</code></pre><p>Get a doc:</p><pre><code>    $e-&gt;get(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type',
        id      =&gt; 123
    );</code></pre><p>Search for docs:</p><pre><code>    $results = $e-&gt;search(
        index   =&gt; 'my_index',
        body    =&gt; {
            query =&gt; {
                match =&gt; {
                    title =&gt; "elasticsearch"
                }
            }
        }
    );</code></pre><p>Index-level requests:</p><pre><code>    $e-&gt;indices-&gt;create( index =&gt; 'my_index' );
    $e-&gt;indices-&gt;delete( index =&gt; 'my_index' )</code></pre><p>Ingest pipeline requests:</p><pre><code>    $e-&gt;ingest-&gt;get_pipeline( id =&gt; 'apache-logs' );</code></pre><p>Cluster-level requests:</p><pre><code>    $health = $e-&gt;cluster-&gt;health;</code></pre><p>Node-level requests:</p><pre><code>    $info  = $e-&gt;nodes-&gt;info;
    $stats = $e-&gt;nodes-&gt;stats;</code></pre><p>Snapshot and restore:</p><pre><code>    $e-&gt;snapshot-&gt;create_repository(
        repository =&gt; 'my_backups',
        type       =&gt; 'fs',
        settings   =&gt; {
            location =&gt; '/mnt/backups'
        }
    );
    $e-&gt;snapshot-&gt;create(
        repository =&gt; 'my_backups',
        snapshot   =&gt; 'backup_2014'
    );</code></pre><p>Task management:</p><pre><code>    $e-&gt;tasks-&gt;list;</code></pre><p>`cat` debugging:</p><pre><code>    say $e-&gt;cat-&gt;allocation;
    say $e-&gt;cat-&gt;health;</code></pre><p>Cross-cluster replication requests:</p><pre><code>    say $e-&gt;ccr-&gt;follow;</code></pre><p>Index lifecycle management requests:</p><pre><code>    say $e-&gt;ilm-&gt;put_lifecycle;</code></pre><h2>DESCRIPTION</h2>
<p>The Search::Elasticsearch::Client::8_0::Direct class provides the Elasticsearch 8.x compatible client returned by:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        client =&gt; &quot;8_0::Direct&quot;  # default
    );
</pre>
<p>It is intended to be as close as possible to the native REST API that Elasticsearch uses, so that it is easy to translate the Elasticsearch reference documentation &lt;http://www.elasticsearch/guide&gt; for an API to the equivalent in this client.</p>
<p>This class provides the methods for document CRUD, bulk document CRUD and search. It also provides access to clients for managing indices and the cluster.</p> <h2>PREVIOUS VERSIONS OF ELASTICSEARCH</h2>
<p>This version of the client supports the Elasticsearch 8.0 branch, which is not backwards compatible with earlier branches.</p>
<p>If you need to talk to a version of Elasticsearch before 8.0.0, please install one of the following modules:</p>
<ul> <li>Search::Elasticsearch::Client::7_0</li> <li>Search::Elasticsearch::Client::6_0</li> <li>Search::Elasticsearch::Client::5_0</li> <li>Search::Elasticsearch::Client::2_0</li> <li>Search::Elasticsearch::Client::1_0</li> <li>Search::Elasticsearch::Client::0_90</li>
</ul> <h2>CONVENTIONS</h2> <h3>Parameter passing</h3>
<p>Parameters can be passed to any request method as a list or as a hash reference. The following two statements are equivalent:</p>

<pre>    $e-&gt;search( size =&gt; 10 );
    $e-&gt;search({size =&gt; 10});
</pre> <h3>Path parameters</h3>
<p>Any values that should be included in the URL path, eg &quot;/{index}/{type}&quot; should be passed as top level parameters:</p>

<pre>    $e-&gt;search( index =&gt; 'my_index', type =&gt; 'my_type' );
</pre>
<p>Alternatively, you can specify a &quot;path&quot; parameter directly:</p>

<pre>    $e-&gt;search( path =&gt; '/my_index/my_type' );
</pre> <h3>Query-string parameters</h3>
<p>Any values that should be included in the query string should be passed as top level parameters:</p>

<pre>    $e-&gt;search( size =&gt; 10 );
</pre>
<p>If you pass in a &quot;\%params&quot; hash, then it will be included in the query string parameters without any error checking. The following:</p>

<pre>    $e-&gt;search( size =&gt; 10, params =&gt; { from =&gt; 6, size =&gt; 6 })
</pre>
<p>would result in this query string:</p>

<pre>    ?from=6&amp;size=10
</pre> <h3>Body parameter</h3>
<p>The request body should be passed in the &quot;body&quot; key:</p>

<pre>    $e-&gt;search(
        body =&gt; {
            query =&gt; {...}
        }
    );
</pre>
<p>The body can also be a UTF8-decoded string, which will be converted into UTF-8 bytes and passed as is:</p>

<pre>    $e-&gt;indices-&gt;analyze( body =&gt; &quot;The quick brown fox&quot;);
</pre> <h3>Boolean parameters</h3>
<p>Elasticsearch 7.0.0 and above no longer accepts truthy and falsey values for booleans. Instead, it will accept only a JSON &quot;true&quot; or &quot;false&quot;, or the string equivalents &quot;true&quot; or &quot;false&quot;.</p>
<p>In the Perl client, you can use the following values:</p>
<ul> <li>True: &quot;true&quot;, &quot;\1&quot;, or a JSON::PP::Boolean object.</li> <li>False: &quot;false&quot;, &quot;\0&quot;, or a JSON::PP::Boolean object.</li>
</ul> <h3>Filter path parameter</h3>
<p>Any API which returns a JSON body accepts a &quot;filter_path&quot; parameter which will filter the JSON down to only the specified paths. For instance, if you are running a search request and only want the &quot;total&quot; hits and the &quot;_source&quot; field for each hit (without the &quot;_id&quot;, &quot;_index&quot; etc), you can do:</p>

<pre>    $e-&gt;search(
        query =&gt; {...},
        filter_paths =&gt; [ 'hits.total', 'hits.hits._source' ]
    );
</pre> <h3>Ignore parameter</h3>
<p>Normally, any HTTP status code outside the 200-299 range will result in an error being thrown. To suppress these errors, you can specify which status codes to ignore in the &quot;ignore&quot; parameter.</p>

<pre>    $e-&gt;indices-&gt;delete(
        index  =&gt; 'my_index',
        ignore =&gt; 404
    );
</pre>
<p>This is most useful for Missing errors, which are triggered by a 404 status code when some requested resource does not exist.</p>
<p>Multiple error codes can be specified with an array:</p>

<pre>    $e-&gt;indices-&gt;delete(
        index  =&gt; 'my_index',
        ignore =&gt; [404,409]
    );
</pre> <h2>CONFIGURATION</h2> <h3>&quot;bulk_helper_class&quot;</h3>
<p>The class to use for the &quot;<b>bulk_helper()</b>&quot; method. Defaults to Search::Elasticsearch::Client::8_0::Bulk.</p> <h3>&quot;scroll_helper_class&quot;</h3>
<p>The class to use for the &quot;<b>scroll_helper()</b>&quot; method. Defaults to Search::Elasticsearch::Client::8_0::Scroll.</p> <h2>GENERAL METHODS</h2> <h3>info()</h3>
<pre>    $info = $e-&gt;info
</pre>
<p>Returns information about the version of Elasticsearch that the responding node is running.</p> <h3>ping()</h3>
<pre>    $e-&gt;ping
</pre>
<p>Pings a node in the cluster and returns 1 if it receives a 200 response, otherwise it throws an error.</p> <h3>indices()</h3>
<pre>    $indices_client = $e-&gt;indices;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Indices object which can be used for managing indices, eg creating, deleting indices, managing mapping, index settings etc.</p> <h3>ingest()</h3>
<pre>    $ingest_client = $e-&gt;ingest;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Ingest object which can be used for managing ingest pipelines.</p> <h3>cluster()</h3>
<pre>    $cluster_client = $e-&gt;cluster;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Cluster object which can be used for managing the cluster, eg cluster-wide settings and cluster health.</p> <h3>nodes()</h3>
<pre>    $node_client = $e-&gt;nodes;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Nodes object which can be used to retrieve node info and stats.</p> <h3>snapshot()</h3>
<pre>    $snapshot_client = $e-&gt;snapshot;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Snapshot object which is used for managing backup repositories and creating and restoring snapshots.</p> <h3>tasks()</h3>
<pre>    $tasks_client = $e-&gt;tasks;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Tasks object which is used for accessing the task management API.</p> <h3>cat()</h3>
<pre>    $cat_client = $e-&gt;cat;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::Cat object which can be used to retrieve simple to read text info for debugging and monitoring an Elasticsearch cluster.</p> <h3>ccr()</h3>
<pre>    $ccr_client = $e-&gt;ccr;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::CCR object which can be used to handle cross-cluster replication requests.</p> <h3>ilm()</h3>
<pre>    $ilm_client = $e-&gt;ilm;
</pre>
<p>Returns a Search::Elasticsearch::Client::8_0::Direct::ILM object which can be used to handle index lifecycle management requests.</p> <h2>DOCUMENT CRUD METHODS</h2>
<p>These methods allow you to perform create, index, update and delete requests for single documents:</p> <h3>index()</h3>
<pre>    $response = $e-&gt;index(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # optional, otherwise auto-generated
        body    =&gt; { document }         # required
    );
</pre>
<p>The index() method is used to index a new document or to reindex an existing document.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;if_primary_term&quot;, <br/> &quot;if_seq_no&quot;, <br/> &quot;op_type&quot;, <br/> &quot;parent&quot;, <br/> &quot;pipeline&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-index_.html&gt; for more information.</p> <h3>create()</h3>
<pre>    $response = $e-&gt;create(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
        body    =&gt; { document }         # required
    );
</pre>
<p>The create() method works exactly like the &quot;<b>index()</b>&quot; method, except that it will throw a &quot;Conflict&quot; error if a document with the same &quot;index&quot;, &quot;type&quot; and &quot;id&quot; already exists.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;op_type&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the create docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-create.html&gt; for more information.</p> <h3>get()</h3>
<pre>    $response = $e-&gt;get(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The get() method will retrieve the document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot;, or will throw a &quot;Missing&quot; error.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;stored_fields&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the get docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>get_source()</h3>
<pre>    $response = $e-&gt;get_source(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The get_source() method works just like the &quot;<b>get()</b>&quot; method except that it returns just the &quot;_source&quot; field (the value of the &quot;body&quot; parameter in the &quot;<b>index()</b>&quot; method) instead of returning the &quot;_source&quot; field plus the document metadata, ie the &quot;_index&quot;, &quot;_type&quot; etc.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the get_source docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>exists()</h3>
<pre>    $response = $e-&gt;exists(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The exists() method returns 1 if a document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot; exists, or an empty string if it doesn't.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the exists docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>delete()</h3>
<pre>    $response = $e-&gt;delete(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The delete() method will delete the document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot;, or will throw a &quot;Missing&quot; error.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;if_primary_term&quot;, <br/> &quot;if_seq_no&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the delete docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-delete.html&gt; for more information.</p> <h3>update()</h3>
<pre>    $response = $e-&gt;update(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
        body    =&gt; { update }           # required
    );
</pre>
<p>The update() method updates a document with the corresponding &quot;index&quot;, &quot;type&quot; and &quot;id&quot; if it exists. Updates can be performed either by:</p>
<ul> <li>providing a partial document to be merged in to the existing document:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            doc =&gt; { new_field =&gt; 'new_value'},
        }
    );
    </pre> </li> <li>with an inline script:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            script =&gt; {
                source =&gt; &quot;ctx._source.counter += incr&quot;,
                params =&gt; { incr =&gt; 6 }
            }
        }
    );
    </pre> </li> <li>with an indexed script:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            script =&gt; {
                id     =&gt; $id,
                lang   =&gt; 'painless',
                params =&gt; { incr =&gt; 6 }
            }
        }
    );
    </pre> <p>See indexed scripts &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more information.</p> </li> <li>with a script stored as a file:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            script =&gt; {
                file   =&gt; 'counter',
                lang   =&gt; 'painless',
                params =&gt; { incr =&gt; 6 }
            }
        }
    );
    </pre> <p>See scripting docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html&gt; for more information.</p> </li>
</ul>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;if_primary_term&quot;, <br/> &quot;if_seq_no&quot;, <br/> &quot;lang&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;retry_on_conflict&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the update docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-update.html&gt; for more information.</p> <h3>termvectors()</h3>
<pre>    $results = $e-&gt;termvectors(
        index   =&gt; $index,          # required
        type    =&gt; $type,           # required
        id      =&gt; $id,             # optional
        body    =&gt; {...}            # optional
    )
</pre>
<p>The termvectors() method retrieves term and field statistics, positions, offsets and payloads for the specified document, assuming that termvectors have been enabled.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;field_statistics&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;offsets&quot;, <br/> &quot;parent&quot;, <br/> &quot;payloads&quot;, <br/> &quot;positions&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;routing&quot;, <br/> &quot;term_statistics&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the termvector docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-termvectors.html&gt; for more information.</p> <h2>BULK DOCUMENT CRUD METHODS</h2>
<p>The bulk document CRUD methods are used for running multiple CRUD actions within a single request. By reducing the number of network requests that need to be made, bulk requests greatly improve performance.</p> <h3>bulk()</h3>
<pre>    $response = $e-&gt;bulk(
        index   =&gt; 'index_name',        # required if type specified
        type    =&gt; 'type_name',         # optional
        body    =&gt; [ actions ]          # required
    );
</pre>
<p>See Search::Elasticsearch::Client::8_0::Bulk and &quot;<b>bulk_helper()</b>&quot; for a helper module that makes bulk indexing simpler to use.</p>
<p>The bulk() method can perform multiple &quot;<b>index()</b>&quot;, &quot;<b>create()</b>&quot;, &quot;<b>delete()</b>&quot; or &quot;<b>update()</b>&quot; actions with a single request. The &quot;body&quot; parameter expects an array containing the list of actions to perform.</p>
<p>An <i>action</i> consists of an initial metadata hash ref containing the action type, plus the associated metadata, eg :</p>

<pre>    { delete =&gt; { _index =&gt; 'index', _type =&gt; 'type', _id =&gt; 123 }}
</pre>
<p>The &quot;index&quot; and &quot;create&quot; actions then expect a hashref containing the document itself:</p>

<pre>    { create =&gt; { _index =&gt; 'index', _type =&gt; 'type', _id =&gt; 123 }},
    { title =&gt; &quot;A newly created document&quot; }
</pre>
<p>And the &quot;update&quot; action expects a hashref containing the update commands, eg:</p>

<pre>    { update =&gt; { _index =&gt; 'index', _type =&gt; 'type', _id =&gt; 123 }},
    { script =&gt; &quot;ctx._source.counter+=1&quot; }
</pre>
<p>Each action can include the same parameters that you would pass to the equivalent &quot;<b>index()</b>&quot;, &quot;<b>create()</b>&quot;, &quot;<b>delete()</b>&quot; or &quot;<b>update()</b>&quot; request, except that &quot;_index&quot;, &quot;_type&quot; and &quot;_id&quot; must be specified with the preceding underscore. All other parameters can be specified with or without the underscore.</p>
<p>For instance:</p>

<pre>    $response = $e-&gt;bulk(
        index   =&gt; 'index_name',        # default index name
        type    =&gt; 'type_name',         # default type name
        body    =&gt; [
            # create action
            { create =&gt; {
                _index =&gt; 'not_the_default_index',
                _type  =&gt; 'not_the_default_type',
                _id    =&gt; 123
            }},
            { title =&gt; 'Foo' },
            # index action
            { index =&gt; { _id =&gt; 124 }},
            { title =&gt; 'Foo' },
            # delete action
            { delete =&gt; { _id =&gt; 126 }},
            # update action
            { update =&gt; { _id =&gt; 126 }},
            { script =&gt; &quot;ctx._source.counter+1&quot; }
        ]
    );
</pre>
<p>Each action is performed separately. One failed action will not cause the others to fail as well.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;pipeline&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the bulk docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-bulk.html&gt; for more information.</p> <h3>bulk_helper()</h3>
<pre>    $bulk_helper = $e-&gt;bulk_helper( @args );
</pre>
<p>Returns a new instance of the class specified in the &quot;bulk_helper_class&quot;, which defaults to Search::Elasticsearch::Client::8_0::Bulk.</p> <h3>mget()</h3>
<pre>    $results = $e-&gt;mget(
        index   =&gt; 'default_index',     # optional, required when type specified
        type    =&gt; 'default_type',      # optional
        body    =&gt; { docs or ids }      # required
    );
</pre>
<p>The mget() method will retrieve multiple documents with a single request. The &quot;body&quot; consists of an array of documents to retrieve:</p>

<pre>    $results = $e-&gt;mget(
        index   =&gt; 'default_index',
        type    =&gt; 'default_type',
        body    =&gt; {
            docs =&gt; [
                { _id =&gt; 1},
                { _id =&gt; 2, _type =&gt; 'not_the_default_type' }
            ]
        }
    );
</pre>
<p>You can also pass any of the other parameters that the &quot;<b>get()</b>&quot; request accepts.</p>
<p>If you have specified an &quot;index&quot; and &quot;type&quot;, you can just include the &quot;ids&quot; of the documents to retrieve:</p>

<pre>    $results = $e-&gt;mget(
        index   =&gt; 'default_index',
        type    =&gt; 'default_type',
        body    =&gt; {
            ids =&gt; [ 1, 2, 3]
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;stored_fields&quot;</p>
<p>See the mget docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-multi-get.html&gt; for more information.</p> <h3>mtermvectors()</h3>
<pre>    $results = $e-&gt;mtermvectors(
        index   =&gt; $index,          # required if type specified
        type    =&gt; $type,           # optional
        body    =&gt; { }              # optional
    )
</pre>
<p>Runs multiple &quot;<b>termvector()</b>&quot; requests in a single request, eg:</p>

<pre>    $results = $e-&gt;mtermvectors(
        index   =&gt; 'test',
        body    =&gt; {
            docs =&gt; [
                { _type =&gt; 'test', _id =&gt; 1, fields =&gt; ['text'] },
                { _type =&gt; 'test', _id =&gt; 2, payloads =&gt; 1 },
            ]
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;field_statistics&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;ids&quot;, <br/> &quot;offsets&quot;, <br/> &quot;parent&quot;, <br/> &quot;payloads&quot;, <br/> &quot;positions&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;routing&quot;, <br/> &quot;term_statistics&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the mtermvectors docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-multi-termvectors.html&gt; for more information.</p> <h2>SEARCH METHODS</h2>
<p>The search methods are used for querying documents in one, more or all indices and of one, more or all types:</p> <h3>search()</h3>
<pre>    $results = $e-&gt;search(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { search params }        # optional
    );
</pre>
<p>The search() method searches for matching documents in one or more indices. It is just as easy to search a single index as it is to search all the indices in your cluster. It can also return aggregations &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-aggregations.html&gt; highlighted snippets &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-highlighting.html&gt; and did-you-mean &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesters-phrase.html&gt; or search-as-you-type &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesters-completion.html&gt; suggestions.</p>
<p>The <i>lite</i> version of search &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-uri-request.html&gt; allows you to specify a query string in the &quot;q&quot; parameter, using the Lucene query string syntax:</p>

<pre>    $results = $e-&gt;search( q =&gt; 'title:(elasticsearch clients)');
</pre>
<p>However, the preferred way to search is by using the Query DSL &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/query-dsl.html&gt; to create a query, and passing that &quot;query&quot; in the request body &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-request-body.html&gt;:</p>

<pre>    $results = $e-&gt;search(
        body =&gt; {
            query =&gt; {
                match =&gt; { title =&gt; 'Elasticsearch clients'}
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;allow_partial_search_results&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;batched_reduce_size&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;docvalue_fields&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;explain&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_throttled&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;max_concurrent_shard_requests&quot;, <br/> &quot;pre_filter_shard_size&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;rest_total_hits_as_int&quot;, <br/> &quot;routing&quot;, <br/> &quot;scroll&quot;, <br/> &quot;search_type&quot;, <br/> &quot;seq_no_primary_term&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;stats&quot;, <br/> &quot;stored_fields&quot;, <br/> &quot;suggest_field&quot;, <br/> &quot;suggest_mode&quot;, <br/> &quot;suggest_size&quot;, <br/> &quot;suggest_text&quot;, <br/> &quot;terminate_after&quot;, <br/> &quot;timeout&quot;, <br/> &quot;track_scores&quot;, <br/> &quot;track_total_hits&quot;, <br/> &quot;typed_keys&quot;, <br/> &quot;version&quot;</p>
<p>See the search reference &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-request-body.html&gt; for more information.</p>
<p>Also see &quot;send_get_body_as&quot; in Search::Elasticsearch::Transport.</p> <h3>count()</h3>
<pre>    $results = $e-&gt;count(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { query }                # optional
    )
</pre>
<p>The count() method returns the total count of all documents matching the query:</p>

<pre>    $results = $e-&gt;count(
        body =&gt; {
            query =&gt; {
                match =&gt; { title =&gt; 'Elasticsearch clients' }
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_throttled&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot; <br/> &quot;min_score&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;, <br/> &quot;terminate_after&quot;</p>
<p>See the count docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-count.html&gt; for more information.</p> <h3>search_template()</h3>
<pre>    $results = $e-&gt;search_template(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { search params }        # required
    );
</pre>
<p>Perform a search by specifying a template (either predefined or defined within the &quot;body&quot;) and parameters to use with the template, eg:</p>

<pre>    $results = $e-&gt;search_template(
        body =&gt; {
            source =&gt; {
                query =&gt; {
                    match =&gt; {
                        &quot;{{my_field}}&quot; =&gt; &quot;{{my_value}}&quot;
                    }
                },
                size =&gt; &quot;{{my_size}}&quot;
            },
            params =&gt; {
                my_field =&gt; 'foo',
                my_value =&gt; 'bar',
                my_size  =&gt; 6
            }
        }
    );
</pre>
<p>See the search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;explain&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_throttled&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;preference&quot;, <br/> &quot;profile&quot;, <br/> &quot;rest_total_hits_as_int&quot;, <br/> &quot;scroll&quot;, <br/> &quot;search_type&quot;, <br/> &quot;typed_keys&quot;</p> <h3>render_search_template()</h3>
<pre>    $response = $e-&gt;render_search_template(
        id   =&gt; 'id',           # optional
        body =&gt; { template }    # optional
    );
</pre>
<p>Renders the template, filling in the passed-in parameters and returns the resulting JSON, eg:</p>

<pre>    $results = $e-&gt;render_search_template(
        body =&gt; {
            source =&gt; {
                query =&gt; {
                    match =&gt; {
                        &quot;{{my_field}}&quot; =&gt; &quot;{{my_value}}&quot;
                    }
                },
                size =&gt; &quot;{{my_size}}&quot;
            },
            params =&gt; {
                my_field =&gt; 'foo',
                my_value =&gt; 'bar',
                my_size  =&gt; 6
            }
        }
    );
</pre>
<p>See the search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html&gt; for more information.</p> <h3>scroll()</h3>
<pre>    $results = $e-&gt;scroll(
        scroll      =&gt; '1m',
        body =&gt; {
            scroll_id   =&gt; $id
        }
    );
</pre>
<p>When a &quot;<b>search()</b>&quot; has been performed with the &quot;scroll&quot; parameter, the scroll() method allows you to keep pulling more results until the results are exhausted.</p>
<p>See &quot;<b>scroll_helper()</b>&quot; and Search::Elasticsearch::Client::8_0::Scroll for a helper utility which makes managing scroll requests much easier.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;rest_total_hits_as_int&quot;, <br/> &quot;scroll&quot;, <br/> &quot;scroll_id&quot;</p>
<p>See the scroll docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-request-scroll.html&gt; and the search_type docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search.html/search-request-search-type.html&gt; for more information.</p> <h3>clear_scroll()</h3>
<pre>    $response = $e-&gt;clear_scroll(
        body =&gt; {
            scroll_id =&gt; $id | \@ids    # required
        }
    );
</pre>
<p>The clear_scroll() method can clear unfinished scroll requests, freeing up resources on the server.</p> <h3>scroll_helper()</h3>
<pre>    $scroll_helper = $e-&gt;scroll_helper( @args );
</pre>
<p>Returns a new instance of the class specified in the &quot;scroll_helper_class&quot;, which defaults to Search::Elasticsearch::Client::8_0::Scroll.</p> <h3>msearch()</h3>
<pre>    $results = $e-&gt;msearch(
        index   =&gt; 'default_index' | \@indices,     # optional
        type    =&gt; 'default_type'  | \@types,       # optional
        body    =&gt; [ searches ]                     # required
    );
</pre>
<p>The msearch() method allows you to perform multiple searches in a single request. Similar to the &quot;<b>bulk()</b>&quot; request, each search request in the &quot;body&quot; consists of two hashes: the metadata hash then the search request hash (the same data that you'd specify in the &quot;body&quot; of a &quot;<b>search()</b>&quot; request). For instance:</p>

<pre>    $results = $e-&gt;msearch(
        index   =&gt; 'default_index',
        type    =&gt; ['default_type_1', 'default_type_2'],
        body =&gt; [
            # uses defaults
            {},
            { query =&gt; { match_all =&gt; {} }},
            # uses a custom index
            { index =&gt; 'not_the_default_index' },
            { query =&gt; { match_all =&gt; {} }}
        ]
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;max_concurrent_searches&quot;, <br/> &quot;max__concurrent_shard_requests&quot;, <br/> &quot;pre_filter_shard_size&quot;, <br/> &quot;rest_total_hits_as_int&quot;, <br/> &quot;search_type&quot;, <br/> &quot;typed_keys&quot;</p>
<p>See the msearch docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-multi-search.html&gt; for more information.</p> <h3>msearch_template()</h3>
<pre>    $results = $e-&gt;msearch_template(
        index   =&gt; 'default_index' | \@indices,     # optional
        type    =&gt; 'default_type'  | \@types,       # optional
        body    =&gt; [ search_templates ]             # required
    );
</pre>
<p>The msearch_template() method allows you to perform multiple searches in a single request using search templates. Similar to the &quot;<b>bulk()</b>&quot; request, each search request in the &quot;body&quot; consists of two hashes: the metadata hash then the search request hash (the same data that you'd specify in the &quot;body&quot; of a &quot;<b>search()</b>&quot; request). For instance:</p>

<pre>    $results = $e-&gt;msearch(
        index   =&gt; 'default_index',
        type    =&gt; ['default_type_1', 'default_type_2'],
        body =&gt; [
            # uses defaults
            {},
            { source =&gt; { query =&gt; { match =&gt; { user =&gt; &quot;{{user}}&quot; }}} params =&gt; { user =&gt; 'joe' }},
            # uses a custom index
            { index =&gt; 'not_the_default_index' },
            { source =&gt; { query =&gt; { match =&gt; { user =&gt; &quot;{{user}}&quot; }}} params =&gt; { user =&gt; 'joe' }},
        ]
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;max_concurrent_searches&quot;, <br/> &quot;rest_total_hits_as_int&quot;, <br/> &quot;search_type&quot;, <br/> &quot;typed_keys&quot;</p>
<p>See the msearch-template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-multi-search.html&gt; for more information.</p> <h3>explain()</h3>
<pre>    $response = $e-&gt;explain(
        index   =&gt; 'my_index',  # required
        type    =&gt; 'my_type',   # required
        id      =&gt; 123,         # required
        body    =&gt; { search }   # required
    );
</pre>
<p>The explain() method explains why the specified document did or did not match a query, and how the relevance score was calculated. For instance:</p>

<pre>    $response = $e-&gt;explain(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type',
        id      =&gt; 123,
        body    =&gt; {
            query =&gt; {
                match =&gt; { title =&gt; 'Elasticsearch clients' }
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;lenient&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;, <br/> &quot;stored_fields&quot;</p>
<p>See the explain docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-explain.html&gt; for more information.</p> <h3>field_caps()</h3>
<pre>    $response = $e-&gt;field_caps(
        index   =&gt; 'index'   | \@indices,   # optional
        body    =&gt; { filters }              # optional
    );
</pre>
<p>The &quot;field-caps&quot; API returns field types and abilities, merged across indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the field-caps docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-field-caps.html&gt; for more information.</p> <h3>search_shards()</h3>
<pre>    $response = $e-&gt;search_shards(
        index   =&gt; 'index' | \@indices,     # optional
    )
</pre>
<p>The search_shards() method returns information about which shards on which nodes will execute a search request.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;, <br/> &quot;preference&quot;, <br/> &quot;routing&quot;</p>
<p>See the search-shards docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-shards.html&gt; for more information.</p> <h3>rank_eval()</h3>
<pre>    $result = $e-&gt;rank_eval(
        index   =&gt; 'index' | \@indices,     # optional
        body    =&gt; {...}                    # required
    );
</pre>
<p>The ranking evaluation API provides a way to execute test cases to determine whether search results are improving or worsening.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the rank-eval docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/search-rank-eval.html&gt; for more information.</p> <h2>CRUD-BY-QUERY METHODS</h2> <h3>delete_by_query()</h3>
<pre>    $response = $e-&gt;delete_by_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional,
        body    =&gt; { delete-by-query }      # required
    );
</pre>
<p>The delete_by_query() method deletes all documents which match the specified query.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;conflicts&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;refresh&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;requests_per_second&quot;, <br/> &quot;routing&quot;, <br/> &quot;scroll&quot;, <br/> &quot;scroll_size&quot;, <br/> &quot;search_timeout&quot;, <br/> &quot;search_type&quot;, <br/> &quot;size&quot;, <br/> &quot;slices&quot;, <br/> &quot;sort&quot;, <br/> &quot;stats&quot;, <br/> &quot;terminate_after&quot;, <br/> &quot;version&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the delete-by-query docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-delete-by-query.html&gt; for more information.</p> <h3>delete_by_query_rethrottle()</h3>
<pre>    $response = $e-&gt;delete_by_query_rethrottle(
        task_id             =&gt; 'id'         # required
        requests_per_second =&gt; num
    );
</pre>
<p>The delete_by_query_rethrottle() API is used to dynamically update the throtting of an existing delete-by-query request, identified by &quot;task_id&quot;.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;requests_per_second&quot;</p>
<p>See the delete-by-query-rethrottle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-delete-by-query.html&gt; for more information.</p> <h3>reindex()</h3>
<pre>    $response = $e-&gt;reindex(
        body =&gt; { reindex }     # required
    );
</pre>
<p>The reindex() API is used to index documents from one index or multiple indices to a new index.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;refresh&quot;, <br/> &quot;requests_per_second&quot;, <br/> &quot;slices&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the reindex docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-reindex.html&gt; for more information.</p> <h3>reindex_rethrottle()</h3>
<pre>    $response = $e-&gt;delete_by_query_rethrottle(
        task_id =&gt; 'id',            # required
        requests_per_second =&gt; num
    );
</pre>
<p>The reindex_rethrottle() API is used to dynamically update the throtting of an existing reindex request, identified by &quot;task_id&quot;.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;requests_per_second&quot;</p>
<p>See the reindex-rethrottle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-reindex.html&gt; for more information.</p> <h3>update_by_query()</h3>
<pre>    $response = $e-&gt;update_by_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional,
        body    =&gt; { update-by-query }      # optional
    );
</pre>
<p>The update_by_query() API is used to bulk update documents from one index or multiple indices using a script.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_excludes&quot;, <br/> &quot;_source_includes&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;conflicts&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;from&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;pipeline&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;refresh&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;requests_per_second&quot;, <br/> &quot;routing&quot;, <br/> &quot;scroll&quot;, <br/> &quot;scroll_size&quot;, <br/> &quot;search_timeout&quot;, <br/> &quot;search_type&quot;, <br/> &quot;size&quot;, <br/> &quot;slices&quot;, <br/> &quot;sort&quot;, <br/> &quot;stats&quot;, <br/> &quot;terminate_after&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;, <br/> &quot;wait_for_active_shards&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the update_by_query docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-update-by-query.html&gt; for more information.</p> <h3>update_by_query_rethrottle()</h3>
<pre>    $response = $e-&gt;update_by_query_rethrottle(
        task_id             =&gt; 'id'         # required
        requests_per_second =&gt; num
    );
</pre>
<p>The update_by_query_rethrottle() API is used to dynamically update the throtting of an existing update-by-query request, identified by &quot;task_id&quot;.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;requests_per_second&quot;</p>
<p>See the update-by-query-rethrottle docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-update-by-query.html&gt; for more information.</p> <h2>INDEXED SCRIPT METHODS</h2>
<p>Elasticsearch allows you to store scripts in the cluster state and reference them by id. The methods to manage indexed scripts are as follows:</p> <h3>put_script()</h3>
<pre>    $result  = $e-&gt;put_script(
        id      =&gt; 'id',       # required
        context =&gt; $context,   # optional
        body    =&gt; { script }  # required
    );
</pre>
<p>The put_script() method is used to store a script in the cluster state. For instance:</p>

<pre>    $result  = $e-&gt;put_scripts(
        id   =&gt; 'hello_world',
        body =&gt; {
          script =&gt; {
            lang   =&gt; 'painless',
            source =&gt; q(return &quot;hello world&quot;)
          }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h3>get_script()</h3>
<pre>    $script = $e-&gt;get_script(
        id   =&gt; 'id',       # required
    );
</pre>
<p>Retrieve the indexed script from the cluster state.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h3>delete_script()</h3>
<pre>    $script = $e-&gt;delete_script(
        id   =&gt; 'id',       # required
    );
</pre>
<p>Delete the indexed script from the cluster state.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h3>scripts_painless_execute()</h3>
<pre>    $result = $e-&gt;scripts_painless_execute(
        body =&gt; {...}   # required
    );
</pre>
<p>The Painless execute API allows an arbitrary script to be executed and a result to be returned.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;</p>
<p>See the painless execution docs &lt;https://www.elastic.co/guide/en/elasticsearch/painless/current/painless-execute-api.html&gt; for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

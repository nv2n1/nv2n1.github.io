---
title: "Search::Elasticsearch::Client::2_0::Direct(3)"
name: "search-elasticsearch-client-2_0-direct"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-2_0-direct/"
description: "Search::Elasticsearch::Client::2_0::Direct – Thin client with full support for Elasticsearch 2.x APIs"
---

<p>Search::Elasticsearch::Client::2_0::Direct – Thin client with full support for Elasticsearch 2.x APIs</p> <h2>VERSION</h2>
<p>version 6.81</p> <h2>SYNOPSIS</h2>
<p>Create a client:</p><pre><code>    use Search::Elasticsearch;
    my $e = Search::Elasticsearch-&gt;new(
        client =&gt; '2_0::Direct'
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
    $e-&gt;indices-&gt;delete( index =&gt; 'my_index' )</code></pre><p>Cluster-level requests:</p><pre><code>    $health = $e-&gt;cluster-&gt;health;</code></pre><p>Node-level requests:</p><pre><code>    $info  = $e-&gt;nodes-&gt;info;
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
    say $e-&gt;cat-&gt;health;</code></pre><h2>DESCRIPTION</h2>
<p>The Search::Elasticsearch::Client::2_0::Direct class provides the Elasticsearch 2.x compatible client returned by:</p>

<pre>    $e = Search::Elasticsearch-&gt;new(
        client =&gt; &quot;2_0::Direct&quot;
    );
</pre>
<p>It is intended to be as close as possible to the native REST API that Elasticsearch uses, so that it is easy to translate the Elasticsearch reference documentation &lt;http://www.elasticsearch/guide&gt; for an API to the equivalent in this client.</p>
<p>This class provides the methods for document CRUD, bulk document CRUD and search. It also provides access to clients for managing indices and the cluster.</p> <h2>CONVENTIONS</h2> <h3>Parameter passing</h3>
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

<pre>    $e-&gt;search( size =&gt; 10, params =&gt; { from =&gt; 5, size =&gt; 5 })
</pre>
<p>would result in this query string:</p>

<pre>    ?from=5&amp;size=10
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
</pre> <h3>Filter path parameter</h3>
<p>Any API which returns a JSON body accepts a &quot;filter_path&quot; parameter which will filter the JSON down to only the specified paths. For instance, if you are running a search request and only want the &quot;total&quot; hits and the &quot;_source&quot; field for each hit (without the &quot;_id&quot;, &quot;_index&quot; etc), you can do:</p>

<pre>    $e-&gt;search(
        query =&gt; {...},
        filter_path =&gt; [ 'hits.total', 'hits.hits._source' ]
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
<p>The class to use for the &quot;<b>bulk_helper()</b>&quot; method. Defaults to Search::Elasticsearch::Client::2_0::Bulk.</p> <h3>&quot;scroll_helper_class&quot;</h3>
<p>The class to use for the &quot;<b>scroll_helper()</b>&quot; method. Defaults to Search::Elasticsearch::Client::2_0::Scroll.</p> <h2>GENERAL METHODS</h2> <h3>&quot;info()&quot;</h3>
<pre>    $info = $e-&gt;info
</pre>
<p>Returns information about the version of Elasticsearch that the responding node is running.</p> <h3>&quot;ping()&quot;</h3>
<pre>    $e-&gt;ping
</pre>
<p>Pings a node in the cluster and returns 1 if it receives a 200 response, otherwise it throws an error.</p> <h3>&quot;indices()&quot;</h3>
<pre>    $indices_client = $e-&gt;indices;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Indices object which can be used for managing indices, eg creating, deleting indices, managing mapping, index settings etc.</p> <h3>&quot;cluster()&quot;</h3>
<pre>    $cluster_client = $e-&gt;cluster;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Cluster object which can be used for managing the cluster, eg cluster-wide settings and cluster health.</p> <h3>&quot;nodes()&quot;</h3>
<pre>    $node_client = $e-&gt;nodes;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Nodes object which can be used to retrieve node info and stats.</p> <h3>&quot;snapshot()&quot;</h3>
<pre>    $snapshot_client = $e-&gt;snapshot;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Snapshot object which is used for managing backup repositories and creating and restoring snapshots.</p> <h3>&quot;tasks()&quot;</h3>
<pre>    $tasks_client = $e-&gt;tasks;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Tasks object which is used for accessing the task management API.</p> <h3>&quot;cat()&quot;</h3>
<pre>    $cat_client = $e-&gt;cat;
</pre>
<p>Returns an Search::Elasticsearch::Client::2_0::Direct::Cat object which can be used to retrieve simple to read text info for debugging and monitoring an Elasticsearch cluster.</p> <h2>DOCUMENT CRUD METHODS</h2>
<p>These methods allow you to perform create, index, update and delete requests for single documents:</p> <h3>&quot;index()&quot;</h3>
<pre>    $response = $e-&gt;index(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # optional, otherwise auto-generated
        body    =&gt; { document }         # required
    );
</pre>
<p>The &quot;index()&quot; method is used to index a new document or to reindex an existing document.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;op_type&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;timestamp&quot;, <br/> &quot;ttl&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-index_.html&gt; for more information.</p> <h3>&quot;create()&quot;</h3>
<pre>    $response = $e-&gt;create(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # optional, otherwise auto-generated
        body    =&gt; { document }         # required
    );
</pre>
<p>The &quot;create()&quot; method works exactly like the &quot;<b>index()</b>&quot; method, except that it will throw a &quot;Conflict&quot; error if a document with the same &quot;index&quot;, &quot;type&quot; and &quot;id&quot; already exists.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;op_type&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;timestamp&quot;, <br/> &quot;ttl&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the create docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-create.html&gt; for more information.</p> <h3>&quot;get()&quot;</h3>
<pre>    $response = $e-&gt;get(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The &quot;get()&quot; method will retrieve the document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot;, or will throw a &quot;Missing&quot; error.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;fields&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the get docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>&quot;get_source()&quot;</h3>
<pre>    $response = $e-&gt;get_source(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The &quot;get_source()&quot; method works just like the &quot;<b>get()</b>&quot; method except that it returns just the &quot;_source&quot; field (the value of the &quot;body&quot; parameter in the &quot;<b>index()</b>&quot; method) instead of returning the &quot;_source&quot; field plus the document metadata, ie the &quot;_index&quot;, &quot;_type&quot; etc.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the get_source docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>&quot;exists()&quot;</h3>
<pre>    $response = $e-&gt;exists(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The &quot;exists()&quot; method returns 1 if a document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot; exists, or an empty string if it doesn't.</p>
<p>Query string parameters: <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;</p>
<p>See the exists docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-get.html&gt; for more information.</p> <h3>&quot;delete()&quot;</h3>
<pre>    $response = $e-&gt;delete(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
    );
</pre>
<p>The &quot;delete()&quot; method will delete the document with the specified &quot;index&quot;, &quot;type&quot; and &quot;id&quot;, or will throw a &quot;Missing&quot; error.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;parent&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the delete docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-delete.html&gt; for more information.</p> <h3>&quot;update()&quot;</h3>
<pre>    $response = $e-&gt;update(
        index   =&gt; 'index_name',        # required
        type    =&gt; 'type_name',         # required
        id      =&gt; 'doc_id',            # required
        body    =&gt; { update }           # required
    );
</pre>
<p>The &quot;update()&quot; method updates a document with the corresponding &quot;index&quot;, &quot;type&quot; and &quot;id&quot; if it exists. Updates can be performed either by:</p>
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
                inline =&gt; &quot;ctx._source.counter += incr&quot;,
                params =&gt; { incr =&gt; 5 }
            }
        }
    );
    </pre> <p>Make sure you enable dynamic scripting &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#enable-dynamic-scripting&gt; and know its implications.</p> </li> <li>with an indexed script:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            script =&gt; {
                id     =&gt; $id,
                params =&gt; { incr =&gt; 5 }
            }
        }
    );
    </pre> <p>See indexed scripts &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more information.</p> </li> <li>with a script stored as a file:  <pre>    $response = $e-&gt;update(
        ...,
        body =&gt; {
            script =&gt; {
                file   =&gt; 'counter',
                lang   =&gt; 'groovy',
                params =&gt; { incr =&gt; 5 }
            }
        }
    );
    </pre> <p>See scripting docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html&gt; for more information.</p> </li>
</ul>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;fields&quot;, <br/> &quot;lang&quot;, <br/> &quot;parent&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;, <br/> &quot;retry_on_conflict&quot;, <br/> &quot;routing&quot;, <br/> &quot;script&quot;, <br/> &quot;script_id&quot;, <br/> &quot;scripted_upsert&quot;, <br/> &quot;timeout&quot;, <br/> &quot;timestamp&quot;, <br/> &quot;ttl&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the update docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-update.html&gt; for more information.</p> <h3>&quot;termvectors()&quot;</h3>
<pre>    $results = $e-&gt;termvectors(
        index   =&gt; $index,          # required
        type    =&gt; $type,           # required
        id      =&gt; $id,             # optional
        body    =&gt; {...}            # optional
    )
</pre>
<p>The &quot;termvectors()&quot; method retrieves term and field statistics, positions, offsets and payloads for the specified document, assuming that termvectors have been enabled.</p>
<p>Query string parameters: <br/> &quot;dfs&quot;, <br/> &quot;field_statistics&quot;, <br/> &quot;fields&quot;, <br/> &quot;offsets&quot;, <br/> &quot;parent&quot;, <br/> &quot;payloads&quot;, <br/> &quot;positions&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;routing&quot;, <br/> &quot;term_statistics&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the termvector docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-termvectors.html&gt; for more information.</p> <h2>BULK DOCUMENT CRUD METHODS</h2>
<p>The bulk document CRUD methods are used for running multiple CRUD actions within a single request. By reducing the number of network requests that need to be made, bulk requests greatly improve performance.</p> <h3>&quot;bulk()&quot;</h3>
<pre>    $response = $e-&gt;bulk(
        index   =&gt; 'index_name',        # required if type specified
        type    =&gt; 'type_name',         # optional
        body    =&gt; [ actions ]          # required
    );
</pre>
<p>See Search::Elasticsearch::Client::2_0::Bulk and &quot;<b>bulk_helper()</b>&quot; for a helper module that makes bulk indexing simpler to use.</p>
<p>The &quot;bulk()&quot; method can perform multiple &quot;<b>index()</b>&quot;, &quot;<b>create()</b>&quot;, &quot;<b>delete()</b>&quot; or &quot;<b>update()</b>&quot; actions with a single request. The &quot;body&quot; parameter expects an array containing the list of actions to perform.</p>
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
            { delete =&gt; { _id =&gt; 125 }},
            # update action
            { update =&gt; { _id =&gt; 126 }},
            { script =&gt; &quot;ctx._source.counter+1&quot; }
        ]
    );
</pre>
<p>Each action is performed separately. One failed action will not cause the others to fail as well.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;fields&quot;, <br/> &quot;refresh&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;</p>
<p>See the bulk docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-bulk.html&gt; for more information.</p> <h3>&quot;bulk_helper()&quot;</h3>
<pre>    $bulk_helper = $e-&gt;bulk_helper( @args );
</pre>
<p>Returns a new instance of the class specified in the &quot;bulk_helper_class&quot;, which defaults to Search::Elasticsearch::Client::2_0::Bulk.</p> <h3>&quot;mget()&quot;</h3>
<pre>    $results = $e-&gt;mget(
        index   =&gt; 'default_index',     # optional, required when type specified
        type    =&gt; 'default_type',      # optional
        body    =&gt; { docs or ids }      # required
    );
</pre>
<p>The &quot;mget()&quot; method will retrieve multiple documents with a single request. The &quot;body&quot; consists of an array of documents to retrieve:</p>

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
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;fields&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;refresh&quot;</p>
<p>See the mget docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-multi-get.html&gt; for more information.</p> <h3>&quot;mtermvectors()&quot;</h3>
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
<p>Query string parameters: <br/> &quot;field_statistics&quot;, <br/> &quot;fields&quot;, <br/> &quot;ids&quot;, <br/> &quot;offsets&quot;, <br/> &quot;parent&quot;, <br/> &quot;payloads&quot;, <br/> &quot;positions&quot;, <br/> &quot;preference&quot;, <br/> &quot;realtime&quot;, <br/> &quot;routing&quot;, <br/> &quot;term_statistics&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the mtermvectors docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/docs-multi-termvectors.html&gt; for more information.</p> <h2>SEARCH METHODS</h2>
<p>The search methods are used for querying documents in one, more or all indices and of one, more or all types:</p> <h3>&quot;search()&quot;</h3>
<pre>    $results = $e-&gt;search(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { search params }        # optional
    );
</pre>
<p>The &quot;search()&quot; method searches for matching documents in one or more indices. It is just as easy to search a single index as it is to search all the indices in your cluster. It can also return aggregations &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-aggregations.html&gt; highlighted snippets &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-highlighting.html&gt; and did-you-mean &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesters-phrase.html&gt; or search-as-you-type &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesters-completion.html&gt; suggestions.</p>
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
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;explain&quot;, <br/> &quot;fielddata_fields&quot;, <br/> &quot;fields&quot;, <br/> &quot;from&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;routing&quot;, <br/> &quot;scroll&quot;, <br/> &quot;search_type&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;stats&quot;, <br/> &quot;suggest_field&quot;, <br/> &quot;suggest_mode&quot;, <br/> &quot;suggest_size&quot;, <br/> &quot;suggest_text&quot;, <br/> &quot;terminate_after&quot;, <br/> &quot;timeout&quot;, <br/> &quot;track_scores&quot;, <br/> &quot;version&quot;</p>
<p>See the search reference &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-request-body.html&gt; for more information.</p>
<p>Also see &quot;send_get_body_as&quot; in Search::Elasticsearch::Transport.</p> <h3>&quot;search_exists()&quot;</h3>
<p>The &quot;search_exists()&quot; method is a quick version of search which can be used to find out whether there are matching search results or not. It doesn't return any results itself.</p>

<pre>    $results = $e-&gt;search_exists(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { search params }        # optional
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot; <br/> &quot;min_score&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;</p>
<p>See the search exists reference &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-exists.html&gt; for more information.</p> <h3>&quot;count()&quot;</h3>
<pre>    $results = $e-&gt;count(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { query }                # optional
    )
</pre>
<p>The &quot;count()&quot; method returns the total count of all documents matching the query:</p>

<pre>    $results = $e-&gt;count(
        body =&gt; {
            query =&gt; {
                match =&gt; { title =&gt; 'Elasticsearch clients' }
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot; <br/> &quot;min_score&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;</p>
<p>See the count docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-count.html&gt; for more information.</p> <h3>&quot;search_template()&quot;</h3>
<pre>    $results = $e-&gt;search_template(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { search params }        # optional
    );
</pre>
<p>Perform a search by specifying a template (either predefined or defined within the &quot;body&quot;) and parameters to use with the template, eg:</p>

<pre>    $results = $e-&gt;search_template(
        body =&gt; {
            inline =&gt; {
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
                my_size  =&gt; 5
            }
        }
    );
</pre>
<p>See the search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;preference&quot;, <br/> &quot;scroll&quot;, <br/> &quot;search_type&quot;</p> <h3>&quot;render_search_template()&quot;</h3>
<pre>    $response = $e-&gt;render_search_template(
        id   =&gt; 'id',           # optional
        body =&gt; { template }    # optional
    );
</pre>
<p>Renders the template, filling in the passed-in parameters and returns the resulting JSON, eg:</p>

<pre>    $results = $e-&gt;render_search_template(
        body =&gt; {
            inline =&gt; {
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
                my_size  =&gt; 5
            }
        }
    );
</pre>
<p>See the search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html&gt; for more information.</p> <h3>&quot;scroll()&quot;</h3>
<pre>    $results = $e-&gt;scroll(
        scroll      =&gt; '1m',
        scroll_id   =&gt; $id
    );
</pre>
<p>When a &quot;<b>search()</b>&quot; has been performed with the &quot;scroll&quot; parameter, the &quot;scroll()&quot; method allows you to keep pulling more results until the results are exhausted.</p>
<p><b>NOTE:</b> you will almost always want to set the &quot;search_type&quot; to &quot;scan&quot; in your original &quot;search()&quot; request.</p>
<p>See &quot;<b>scroll_helper()</b>&quot; and Search::Elasticsearch::Client::2_0::Scroll for a helper utility which makes managing scroll requests much easier.</p>
<p>Query string parameters: <br/> &quot;scroll&quot;, <br/> &quot;scroll_id&quot;</p>
<p>See the scroll docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-request-scroll.html&gt; and the search_type docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search.html/search-request-search-type.html&gt; for more information.</p> <h3>&quot;clear_scroll()&quot;</h3>
<pre>    $response = $e-&gt;clear_scroll(
        scroll_id =&gt; $id | \@ids    # required
    );
</pre>
<p>Or</p>

<pre>    $response = $e-&gt;clear_scroll(
        body =&gt; $id
    );
</pre>
<p>The &quot;clear_scroll()&quot; method can clear unfinished scroll requests, freeing up resources on the server.</p> <h3>&quot;scroll_helper()&quot;</h3>
<pre>    $scroll_helper = $e-&gt;scroll_helper( @args );
</pre>
<p>Returns a new instance of the class specified in the &quot;scroll_helper_class&quot;, which defaults to Search::Elasticsearch::Client::2_0::Scroll.</p> <h3>&quot;msearch()&quot;</h3>
<pre>    $results = $e-&gt;msearch(
        index   =&gt; 'default_index' | \@indices,     # optional
        type    =&gt; 'default_type'  | \@types,       # optional
        body    =&gt; [ searches ]                     # required
    );
</pre>
<p>The &quot;msearch()&quot; method allows you to perform multiple searches in a single request. Similar to the &quot;<b>bulk()</b>&quot; request, each search request in the &quot;body&quot; consists of two hashes: the metadata hash then the search request hash (the same data that you'd specify in the &quot;body&quot; of a &quot;<b>search()</b>&quot; request). For instance:</p>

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
<p>Query string parameters: <br/> &quot;search_type&quot;</p>
<p>See the msearch docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-multi-search.html&gt; for more information.</p> <h3>&quot;explain()&quot;</h3>
<pre>    $response = $e-&gt;explain(
        index   =&gt; 'my_index',  # required
        type    =&gt; 'my_type',   # required
        id      =&gt; 123,         # required
        body    =&gt; { search }   # required
    );
</pre>
<p>The &quot;explain()&quot; method explains why the specified document did or did not match a query, and how the relevance score was calculated. For instance:</p>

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
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;fields&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot;, <br/> &quot;parent&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;</p>
<p>See the explain docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-explain.html&gt; for more information.</p> <h3>&quot;field_stats()&quot;</h3>
<pre>    $response = $e-&gt;field_stats(
        index   =&gt; 'index'   | \@indices,   # optional
        fields  =&gt; 'field'   | \@fields,    # optional
        level   =&gt; 'cluster' | 'indices',   # optional
        body    =&gt; { filters }              # optional
    );
</pre>
<p>The &quot;field-stats&quot; API returns statistical properties of a field (such as min and max values) without executing a search.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;fields&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;level&quot;</p>
<p>See the field-stats docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-field-stats.html&gt; for more information.</p> <h3>&quot;search_shards()&quot;</h3>
<pre>    $response = $e-&gt;search_shards(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
    )
</pre>
<p>The &quot;search_shards()&quot; method returns information about which shards on which nodes will execute a search request.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;, <br/> &quot;preference&quot;, <br/> &quot;routing&quot;</p>
<p>See the search-shards docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-shards.html&gt; for more information.</p> <h2>CRUD-BY-QUERY METHODS</h2> <h3>&quot;delete_by_query()&quot;</h3>
<pre>    $response = $e-&gt;delete_by_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional,
        body    =&gt; { delete-by-query }      # optional
    );
</pre>
<p>The &quot;delete_by_query()&quot; method (available with the delete-by-query plugin &lt;https://www.elastic.co/guide/en/elasticsearch/plugins/current/plugins-delete-by-query.html&gt;) deletes all documents which match the specified query.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;q&quot;, <br/> &quot;routing&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete-by-query docs &lt;https://www.elastic.co/guide/en/elasticsearch/plugins/current/plugins-delete-by-query.html&gt; for more information.</p> <h3>&quot;reindex()&quot;</h3>
<pre>    $response = $e-&gt;reindex(
        body =&gt; { reindex }     # required
    );
</pre>
<p>The &quot;reindex()&quot; API is used to index documents from one index or multiple indices to a new index.</p>
<p>Query string parameters: <br/> &quot;consistency&quot;, <br/> &quot;refresh&quot;, <br/> &quot;requests_per_second&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the reindex docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-reindex.html&gt; for more information.</p> <h3>&quot;update_by_query()&quot;</h3>
<pre>    $response = $e-&gt;update_by_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional,
        body    =&gt; { update-by-query }      # optional
    );
</pre>
<p>The &quot;update_by_query()&quot; API is used to bulk update documents from one index or multiple indices using a script.</p>
<p>Query string parameters: <br/> &quot;_source&quot;, <br/> &quot;_source_exclude&quot;, <br/> &quot;_source_include&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;conflicts&quot;, <br/> &quot;consistency&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;explain&quot;, <br/> &quot;fielddata_fields&quot;, <br/> &quot;fields&quot;, <br/> &quot;from&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot;, <br/> &quot;preference&quot;, <br/> &quot;q&quot;, <br/> &quot;refresh&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;requests_per_second&quot;, <br/> &quot;routing&quot;, <br/> &quot;scroll&quot;, <br/> &quot;scroll_size&quot;, <br/> &quot;search_timeout&quot;, <br/> &quot;search_type&quot;, <br/> &quot;size&quot;, <br/> &quot;sort&quot;, <br/> &quot;stats&quot;, <br/> &quot;suggest_field&quot;, <br/> &quot;suggest_mode&quot;, <br/> &quot;suggest_size&quot;, <br/> &quot;suggest_text&quot;, <br/> &quot;terminate_after&quot;, <br/> &quot;timeout&quot;, <br/> &quot;track_scores&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the update_by_query docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-update-by-query.html&gt; for more information.</p> <h3>&quot;reindex_rethrottle&quot;</h3>
<pre>    $response = $e-&gt;reindex_rethrottle(
        task_id             =&gt; 'task_id',       # required
        requests_per_second =&gt; $req_per_second
    );
</pre>
<p>The &quot;reindex_rethrottle()&quot; API is used to dynamically update the throtting of an existing reindex request, identified by &quot;task_id&quot;.</p>
<p>Query string parameters: <br/> &quot;requests_per_second&quot;</p>
<p>See the reindex docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/docs-reindex.html&gt; for more information.</p> <h2>PERCOLATION METHODS</h2> <h3>&quot;percolate()&quot;</h3>
<pre>    $results = $e-&gt;percolate(
        index   =&gt; 'my_index',      # required
        type    =&gt; 'my_type',       # required
        body    =&gt; { percolation }  # required
    );
</pre>
<p>Percolation is search inverted: instead of finding docs which match a particular query, it finds queries which match a particular document, eg for <i>alert-me-when</i> functionality.</p>
<p>The &quot;percolate()&quot; method runs a percolation request to find the queries matching a particular document. In the &quot;body&quot; you should pass the &quot;_source&quot; field of the document under the &quot;doc&quot; key:</p>

<pre>    $results = $e-&gt;percolate(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type',
        body    =&gt; {
            doc =&gt; {
                title =&gt; 'Elasticsearch rocks'
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;percolate_format&quot;, <br/> &quot;percolate_index&quot;, <br/> &quot;percolate_preference&quot;, <br/> &quot;percolate_routing&quot;, <br/> &quot;percolate_type&quot;, <br/> &quot;preference&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the percolate docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-percolate.html&gt; for more information.</p> <h3>&quot;count_percolate()&quot;</h3>
<pre>    $results = $e-&gt;count_percolate(
        index   =&gt; 'my_index',      # required
        type    =&gt; 'my_type',       # required
        body    =&gt; { percolation }  # required
    );
</pre>
<p>The &quot;<b>count_percolate()</b>&quot; request works just like the &quot;<b>percolate()</b>&quot; request except that it returns a count of all matching queries, instead of the queries themselves.</p>

<pre>    $results = $e-&gt;count_percolate(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type',
        body    =&gt; {
            doc =&gt; {
                title =&gt; 'Elasticsearch rocks'
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;percolate_index&quot;, <br/> &quot;percolate_type&quot;, <br/> &quot;preference&quot;, <br/> &quot;routing&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the percolate docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-percolate.html&gt; for more information.</p> <h3>&quot;mpercolate()&quot;</h3>
<pre>    $results = $e-&gt;mpercolate(
        index   =&gt; 'my_index',               # required if type
        type    =&gt; 'my_type',                # optional
        body    =&gt; [ percolation requests ]  # required
    );
</pre>
<p>Multi-percolation allows multiple &quot;<b>percolate()</b>&quot; requests to be run in a single request.</p>

<pre>    $results = $e-&gt;mpercolate(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type',
        body    =&gt; [
            # first request
            { percolate =&gt; {
                index =&gt; 'twitter',
                type  =&gt; 'tweet'
            }},
            { doc =&gt; {message =&gt; 'some_text' }},
            # second request
            { percolate =&gt; {
                index =&gt; 'twitter',
                type  =&gt; 'tweet',
                id    =&gt; 1
            }},
            {},
        ]
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the mpercolate docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-percolate.html&gt; for more information.</p> <h3>&quot;suggest()&quot;</h3>
<pre>    $results = $e-&gt;suggest(
        index   =&gt; 'index' | \@indices,     # optional
        body    =&gt; { suggest request }      # required
    );
</pre>
<p>The &quot;suggest()&quot; method is used to run did-you-mean &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesteres-phrase.html&gt; or search-as-you-type &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-suggesters-completion.html&gt; suggestion requests, which can also be run as part of a &quot;<b>search()</b>&quot; request.</p>

<pre>    $results = $e-&gt;suggest(
        index   =&gt; 'my_index',
        body    =&gt; {
            my_suggestions =&gt; {
                phrase  =&gt; {
                    text    =&gt; 'johnny walker',
                    field   =&gt; 'title'
                }
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;preference&quot;, <br/> &quot;routing&quot;</p> <h2>INDEXED SCRIPT METHODS</h2>
<p>If dynamic scripting is enabled, Elasticsearch allows you to store scripts in an internal index known as &quot;.scripts&quot; and reference them by id. The methods to manage indexed scripts are as follows:</p> <h3>&quot;put_script()&quot;</h3>
<pre>    $result  = $e-&gt;put_script(
        lang =&gt; 'lang',     # required
        id   =&gt; 'id',       # required
        body =&gt; { script }  # required
    );
</pre>
<p>The &quot;put_script()&quot; method is used to store a script in the &quot;.scripts&quot; index. For instance:</p>

<pre>    $result  = $e-&gt;put_scripts(
        lang =&gt; 'groovy',
        id   =&gt; 'hello_world',
        body =&gt; {
          script =&gt; q(return &quot;hello world&quot;);
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;op_type&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h3>&quot;get_script()&quot;</h3>
<pre>    $script = $e-&gt;get_script(
        lang =&gt; 'lang',     # required
        id   =&gt; 'id',       # required
    );
</pre>
<p>Retrieve the indexed script from the &quot;.scripts&quot; index.</p>
<p>Query string parameters: <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h3>&quot;delete_script()&quot;</h3>
<pre>    $script = $e-&gt;delete_script(
        lang =&gt; 'lang',     # required
        id   =&gt; 'id',       # required
    );
</pre>
<p>Delete the indexed script from the &quot;.scripts&quot; index.</p>
<p>Query string parameters: <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the indexed scripts docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/modules-scripting.html#_indexed_scripts&gt; for more.</p> <h2>INDEXED SEARCH TEMPLATE METHODS</h2>
<p>Mustache templates can be used to create search requests. These templates can be stored in the &quot;.scripts&quot; index and retrieved by ID. The methods to manage indexed scripts are as follows:</p> <h3>&quot;put_template()&quot;</h3>
<pre>    $result  = $e-&gt;put_template(
        id   =&gt; 'id',                       # required
        body =&gt; { template } || &quot;template&quot;  # required
    );
</pre>
<p>The &quot;put_template()&quot; method is used to store a template in the &quot;.scripts&quot; index. For instance:</p>

<pre>    $result  = $e-&gt;put_template(
        id   =&gt; 'hello_world',
        body =&gt; {
          template =&gt; {
            query =&gt; {
              match =&gt; {
                title =&gt; &quot;hello world&quot;
              }
            }
          }
      }
    );
</pre>
<p>Query string parameters: None</p>
<p>See the indexed search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html#_pre_registered_template&gt; for more.</p> <h3>&quot;get_template()&quot;</h3>
<pre>    $script = $e-&gt;get_template(
        id   =&gt; 'id',       # required
    );
</pre>
<p>Retrieve the indexed template from the &quot;.scripts&quot; index.</p>
<p>Query string parameters: <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the indexed search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html#_pre_registered_template&gt; for more.</p> <h3>&quot;delete_template()&quot;</h3>
<pre>    $script = $e-&gt;delete_template(
        id   =&gt; 'id',       # required
    );
</pre>
<p>Delete the indexed template from the &quot;.scripts&quot; index.</p>
<p>Query string parameters: None</p>
<p>See the indexed search template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/search-template.html#_pre_registered_template&gt; for more.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

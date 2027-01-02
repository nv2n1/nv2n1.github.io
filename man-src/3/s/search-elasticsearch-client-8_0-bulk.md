---
title: "Search::Elasticsearch::Client::8_0::Bulk(3)"
name: "search-elasticsearch-client-8_0-bulk"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-bulk/"
description: "Search::Elasticsearch::Client::8_0::Bulk – A helper module for the Bulk API"
---

<p>Search::Elasticsearch::Client::8_0::Bulk – A helper module for the Bulk API</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::Elasticsearch;
    my $es   = Search::Elasticsearch-&gt;new;
    my $bulk = $es-&gt;bulk_helper(
        index   =&gt; 'my_index',
        type    =&gt; 'my_type'
    );
    # Index docs:
    $bulk-&gt;index({ id =&gt; 1, source =&gt; { foo =&gt; 'bar' }});
    $bulk-&gt;add_action( index =&gt; { id =&gt; 1, source =&gt; { foo=&gt; 'bar' }});
    # Create docs:
    $bulk-&gt;create({ id =&gt; 1, source =&gt; { foo =&gt; 'bar' }});
    $bulk-&gt;add_action( create =&gt; { id =&gt; 1, source =&gt; { foo=&gt; 'bar' }});
    $bulk-&gt;create_docs({ foo =&gt; 'bar' })
    # Delete docs:
    $bulk-&gt;delete({ id =&gt; 1});
    $bulk-&gt;add_action( delete =&gt; { id =&gt; 1 });
    $bulk-&gt;delete_ids(1,2,3)
    # Update docs:
    $bulk-&gt;update({ id =&gt; 1, script =&gt; '...' });
    $bulk-&gt;add_action( update =&gt; { id =&gt; 1, script =&gt; '...' });
    # Manual flush
    $bulk-&gt;flush;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a wrapper for the &quot;<b>bulk()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct method which makes it easier to run multiple create, index, update or delete actions in a single request.</p>
<p>The Search::Elasticsearch::Client::8_0::Bulk module acts as a queue, buffering up actions until it reaches a maximum count of actions, or a maximum size of JSON request body, at which point it issues a bulk() request.</p>
<p>Once you have finished adding actions, call &quot;<b>flush()</b>&quot; to force the final bulk() request on the items left in the queue.</p>
<p>This class does Search::Elasticsearch::Client::8_0::Role::Bulk and Search::Elasticsearch::Role::Is_Sync.</p> <h2>CREATING A NEW INSTANCE</h2> <h3>new()</h3>
<pre>    my $bulk = $es-&gt;bulk_helper(
        index       =&gt; 'default_index',     # optional
        type        =&gt; 'default_type',      # optional
        %other_bulk_params                  # optional
        max_count   =&gt; 1_000,               # optional
        max_size    =&gt; 1_000_000,           # optional
        max_time    =&gt; 6,                   # optional
        verbose     =&gt; 0 | 1,               # optional
        on_success  =&gt; sub {...},           # optional
        on_error    =&gt; sub {...},           # optional
        on_conflict =&gt; sub {...},           # optional
    );
</pre>
<p>The new() method returns a new $bulk object. You must pass your Search::Elasticsearch client as the &quot;es&quot; argument.</p>
<p>The &quot;index&quot; and &quot;type&quot; parameters provide default values for &quot;index&quot; and &quot;type&quot;, which can be overridden in each action. You can also pass any other values which are accepted by the <b>bulk()</b> method.</p>
<p>See &quot;<b>flush()</b>&quot; for more information about the other parameters.</p> <h2>FLUSHING THE BUFFER</h2> <h3>flush()</h3>
<pre>    $result = $bulk-&gt;flush;
</pre>
<p>The flush() method sends all buffered actions to Elasticsearch using a <b>bulk()</b> request.</p> <h3>Auto-flushing</h3>
<p>An automatic &quot;<b>flush()</b>&quot; is triggered whenever the &quot;max_count&quot;, &quot;max_size&quot;, or &quot;max_time&quot; threshold is breached. This causes all actions in the buffer to be sent to Elasticsearch.</p>
<ul> <li>&quot;max_count&quot; <p>The maximum number of actions to allow before triggering a &quot;<b>flush()</b>&quot;. This can be disabled by setting &quot;max_count&quot; to 0. Defaults to &quot;1,000&quot;.</p> </li> <li>&quot;max_size&quot; <p>The maximum size of JSON request body to allow before triggering a &quot;<b>flush()</b>&quot;. This can be disabled by setting &quot;max_size&quot; to 0. Defaults to &quot;1_000,000&quot; bytes.</p> </li> <li>&quot;max_time&quot; <p>The maximum number of seconds to wait before triggering a flush. Defaults to 0 seconds, which means that it is disabled. <b>Note:</b> This timeout is only triggered when new items are added to the queue, not in the background.</p> </li>
</ul> <h3>Errors when flushing</h3>
<p>There are two types of error which can be thrown when &quot;<b>flush()</b>&quot; is called, either manually or automatically.</p>
<ul> <li>Temporary Elasticsearch errors <p>A &quot;Cxn&quot; error like a &quot;NoNodes&quot; error which indicates that your cluster is down. These errors do not clear the buffer, as they can be retried later on.</p> </li> <li>Action errors <p>Individual actions may fail. For instance, a &quot;create&quot; action will fail if a document with the same &quot;index&quot;, &quot;type&quot; and &quot;id&quot; already exists. These action errors are reported via callbacks.</p> </li>
</ul> <h3>Using callbacks</h3>
<p>By default, any <i>Action errors</i> (see above) cause warnings to be written to &quot;STDERR&quot;. However, you can use the &quot;on_error&quot;, &quot;on_conflict&quot; and &quot;on_success&quot; callbacks for more fine-grained control.</p>
<p>All callbacks receive the following arguments:</p>
<dl> 
<dt>$action</dt> 
<dd>The name of the action, ie &quot;index&quot;, &quot;create&quot;, &quot;update&quot; or &quot;delete&quot;.</dd> 
<dt>$response</dt> 
<dd>The response that Elasticsearch returned for this action.</dd> 
<dt>$i</dt> 
<dd>The index of the action, ie the first action in the flush request will have $i set to 0, the second will have $i set to 1 etc.</dd>
</dl>
<p><i>&quot;on_success&quot;</i><i></i></p>

<pre>    my $bulk = $es-&gt;bulk_helper(
        on_success  =&gt; sub {
            my ($action,$response,$i) = @_;
            # do something
        },
    );
</pre>
<p>The &quot;on_success&quot; callback is called for every action that has a successful response.</p>
<p><i>&quot;on_conflict&quot;</i><i></i></p>

<pre>    my $bulk = $es-&gt;bulk_helper(
        on_conflict  =&gt; sub {
            my ($action,$response,$i,$version) = @_;
            # do something
        },
    );
</pre>
<p>The &quot;on_conflict&quot; callback is called for actions that have triggered a &quot;Conflict&quot; error, eg trying to &quot;create&quot; a document which already exists. The $version argument will contain the version number of the document currently stored in Elasticsearch (if found).</p>
<p><i>&quot;on_error&quot;</i><i></i></p>

<pre>    my $bulk = $es-&gt;bulk_helper(
        on_error  =&gt; sub {
            my ($action,$response,$i) = @_;
            # do something
        },
    );
</pre>
<p>The &quot;on_error&quot; callback is called for any error (unless the &quot;on_conflict&quot;) callback has already been called).</p> <h3>Disabling callbacks and autoflush</h3>
<p>If you want to be in control of flushing, and you just want to receive the raw response that Elasticsearch sends instead of using callbacks, then you can do so as follows:</p>

<pre>    my $bulk = $es-&gt;bulk_helper(
        max_count   =&gt; 0,
        max_size    =&gt; 0,
        on_error    =&gt; undef
    );
    $bulk-&gt;add_actions(....);
    $response = $bulk-&gt;flush;
</pre> <h2>CREATE, INDEX, UPDATE, DELETE</h2> <h3>add_action()</h3>
<pre>    $bulk-&gt;add_action(
        create =&gt; { ...params... },
        index  =&gt; { ...params... },
        update =&gt; { ...params... },
        delete =&gt; { ...params... }
    );
</pre>
<p>The add_action() method allows you to add multiple &quot;create&quot;, &quot;index&quot;, &quot;update&quot; and &quot;delete&quot; actions to the queue. The first value is the action type, and the second value is the parameters that describe that action. See the individual helper methods below for details.</p>
<p><b>Note:</b> Parameters like &quot;index&quot; or &quot;type&quot; can be specified as &quot;index&quot; or as &quot;_index&quot;, so the following two lines are equivalent:</p>

<pre>    index =&gt; { index  =&gt; 'index', type  =&gt; 'type', id  =&gt; 1, source =&gt; {...}},
    index =&gt; { _index =&gt; 'index', _type =&gt; 'type', _id =&gt; 1, source =&gt; {...}},
</pre>
<p><b>Note:</b> The &quot;index&quot; and &quot;type&quot; parameters can be specified in the params for any action, but if not specified, will default to the &quot;index&quot; and &quot;type&quot; values specified in &quot;<b>new()</b>&quot;. These are required parameters: they must be specified either in &quot;<b>new()</b>&quot; or in every action.</p> <h3>create()</h3>
<pre>    $bulk-&gt;create(
        { index =&gt; 'custom_index',         source =&gt; { doc body }},
        { type  =&gt; 'custom_type', id =&gt; 1, source =&gt; { doc body }},
        ...
    );
</pre>
<p>The create() helper method allows you to add multiple &quot;create&quot; actions. It accepts the same parameters as &quot;<b>create()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct except that the document body should be passed as the &quot;source&quot; or &quot;_source&quot; parameter, instead of as &quot;body&quot;.</p> <h3>create_docs()</h3>
<pre>    $bulk-&gt;create_docs(
        { doc body },
        { doc body },
        ...
    );
</pre>
<p>The create_docs() helper is a shorter form of &quot;<b>create()</b>&quot; which can be used when you are using the default &quot;index&quot; and &quot;type&quot; as set in &quot;<b>new()</b>&quot; and you are not specifying a custom &quot;id&quot; per document. In this case, you can just pass the individual document bodies.</p> <h3>index()</h3>
<pre>    $bulk-&gt;index(
        { index =&gt; 'custom_index',         source =&gt; { doc body }},
        { type  =&gt; 'custom_type', id =&gt; 1, source =&gt; { doc body }},
        ...
    );
</pre>
<p>The index() helper method allows you to add multiple &quot;index&quot; actions. It accepts the same parameters as &quot;<b>index()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct except that the document body should be passed as the &quot;source&quot; or &quot;_source&quot; parameter, instead of as &quot;body&quot;.</p> <h3>delete()</h3>
<pre>    $bulk-&gt;delete(
        { index =&gt; 'custom_index', id =&gt; 1},
        { type  =&gt; 'custom_type',  id =&gt; 2},
        ...
    );
</pre>
<p>The delete() helper method allows you to add multiple &quot;delete&quot; actions. It accepts the same parameters as &quot;<b>delete()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct.</p> <h3>delete_ids()</h3>
<pre>    $bulk-&gt;delete_ids(1,2,3...)
</pre>
<p>The delete_ids() helper method can be used when all of the documents you want to delete have the default &quot;index&quot; and &quot;type&quot; as set in &quot;<b>new()</b>&quot;. In this case, all you have to do is to pass in a list of IDs.</p> <h3>update()</h3>
<pre>    $bulk-&gt;update(
        { id            =&gt; 1,
          doc           =&gt; { partial doc },
          doc_as_upsert =&gt; 1
        },
        { id            =&gt; 2,
          script        =&gt; { script }
          upsert        =&gt; { upsert doc }
        },
        ...
    );
</pre>
<p>The update() helper method allows you to add multiple &quot;update&quot; actions. It accepts the same parameters as &quot;<b>update()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct. An update can either use a <i>partial doc</i> which gets merged with an existing doc (example 1 above), or can use a &quot;script&quot; to update an existing doc (example 2 above). More information on &quot;script&quot; can be found here: &quot;<b>update()</b>&quot; in Search::Elasticsearch::Client::8_0::Direct.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

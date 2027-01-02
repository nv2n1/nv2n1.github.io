---
title: "Search::Elasticsearch::Client::8_0::Direct::Indices(3)"
name: "search-elasticsearch-client-8_0-direct-indices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-8_0-direct-indices/"
description: "Search::Elasticsearch::Client::8_0::Direct::Indices – A client for running index-level requests"
---

<p>Search::Elasticsearch::Client::8_0::Direct::Indices – A client for running index-level requests</p> <h2>VERSION</h2>
<p>version 8.12</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to make index-level requests, such as creating and deleting indices, managing type mappings, index settings, index templates and aliases.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>INDEX METHODS</h2> <h3>create()</h3>
<pre>    $result = $e-&gt;indices-&gt;create(
        index =&gt; 'my_index'             # required
        body  =&gt; {                      # optional
            index settings
            mappings
            aliases
        }
    );
</pre>
<p>The create() method is used to create an index. Optionally, index settings, type mappings, and aliases can be added at the same time.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;update_all_types&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the create index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-create-index.html&gt; for more information.</p> <h3>get()</h3>
<pre>    $response = $e-&gt;indices-&gt;get(
        index   =&gt; 'index'   | \@indices    # required
    );
</pre>
<p>Returns the aliases, settings, and mappings for the specified indices.</p>
<p>See the get index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-index.html&gt;.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p> <h3>exists()</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The exists() method returns 1 or the empty string to indicate whether the specified index or indices exist.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;local&quot;</p>
<p>See the index exists docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-indices-exists.html&gt; for more information.</p> <h3>delete()</h3>
<pre>    $response = $e-&gt;indices-&gt;delete(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The delete() method deletes the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-delete-index.html&gt; for more information.</p> <h3>close()</h3>
<pre>    $response = $e-&gt;indices-&gt;close(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The close() method closes the specified indices, reducing resource usage but allowing them to be reopened later.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot; <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the close index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-open-close.html&gt; for more information.</p> <h3>open()</h3>
<pre>    $response = $e-&gt;indices-&gt;open(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The open() method opens closed indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot; <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the open index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-open-close.html&gt; for more information.</p> <h3>rollover()</h3>
<pre>    $response = $e-&gt;indices-&gt;rollover(
        alias     =&gt; $alias,                    # required
        new_index =&gt; $index,                    # optional
        body      =&gt; { rollover conditions }    # optional
    );
</pre>
<p>Rollover an index pointed to by &quot;alias&quot; if it meets rollover conditions (eg max age, max docs) to a new index name.</p>
<p>Query string parameters: <br/> &quot;dry_run&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the rollover index docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/indices-rollover-index.html&gt; for more information.</p> <h3>shrink()</h3>
<pre>    $response = $e-&gt;shrink(
        index  =&gt; $index,                           # required
        target =&gt; $target,                          # required
        body   =&gt; { mappings, settings aliases }    # optional
    );
</pre>
<p>The shrink API shrinks the shards of an index down to a single shard (or to a factor of the original shards).</p>
<p>Query string parameters: <br/> &quot;copy_settings&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the shrink index docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/indices-shrink-index.html&gt; for more information.</p> <h3>split()</h3>
<pre>    $response = $e-&gt;split(
        index  =&gt; $index,                           # required
        target =&gt; $target,                          # required
    );
</pre>
<p>The split API splits a shard into multiple shards.</p>
<p>Query string parameters: <br/> &quot;copy_settings&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the split index docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/indices-split-index.html&gt; for more information.</p> <h3>freeze()</h3>
<pre>    $response = $e-&gt;indices-&gt;freeze(
        $index =&gt; $index    # required
    );
</pre>
<p>The freeze() API is used to freeze an index, which puts it in a state which has almost no overhead on the cluster.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the freeze index docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/freeze-index-api.html&gt; for more information.</p> <h3>unfreeze()</h3>
<pre>    $response = $e-&gt;indices-&gt;unfreeze(
        $index =&gt; $index    # required
    );
</pre>
<p>The unfreeze() API is used to return a frozen index to its normal state.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;filter_path&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;wait_for_active_shards&quot;</p>
<p>See the unfreeze index docs &lt;https://www.elastic.co/guide/en/elasticsearch/reference/current/freeze-index-api.html&gt; for more information.</p> <h3>clear_cache()</h3>
<pre>    $response = $e-&gt;indices-&gt;clear_cache(
        index =&gt; 'index' | \@indices        # optional
    );
</pre>
<p>The clear_cache() method is used to clear the in-memory filter, fielddata, or id cache for the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;fielddata&quot;, <br/> &quot;fields&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;query&quot;, <br/> &quot;request&quot;</p>
<p>See the clear_cache docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-clearcache.html&gt; for more information.</p> <h3>refresh()</h3>
<pre>    $response = $e-&gt;indices-&gt;refresh(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The refresh() method refreshes the specified indices (or all indices), allowing recent changes to become visible to search. This process normally happens automatically once every second by default.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the refresh index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-refresh.html&gt; for more information.</p> <h3>flush()</h3>
<pre>    $response = $e-&gt;indices-&gt;flush(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The flush() method causes the specified indices (or all indices) to be written to disk with an &quot;fsync&quot;, and clears out the transaction log. This process normally happens automatically.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;force&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;wait_if_ongoing&quot;</p>
<p>See the flush index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-flush.html&gt; for more information.</p> <h3>flush_synced()</h3>
<pre>    $respnse = $e-&gt;indices-&gt;flush_synced(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The flush_synced() method does a synchronised <b>flush()</b> on the primaries and replicas of all the specified indices. In other words, after flushing it tries to write a &quot;sync_id&quot; on the primaries and replicas to mark them as containing the same documents. During recovery, if a replica has the same &quot;sync_id&quot; as the primary, then it doesn't need to check whether the segment files on primary and replica are the same, and it can move on directly to just replaying the translog. This can greatly speed up recovery.</p>
<p>Synced flushes happens automatically in the background on indices that have not received any writes for a while, but the <b>flush_synced()</b> method can be used to trigger this process manually, eg before shutting down. Any new commits immediately break the sync.</p>
<p>See the flush synced docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-synced-flush.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p> <h3>forcemerge()</h3>
<pre>    $response = $e-&gt;indices-&gt;forcemerge(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The forcemerge() method rewrites all the data in an index into at most &quot;max_num_segments&quot;. This is a very heavy operation and should only be run with care, and only on indices that are no longer being updated.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flush&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;max_num_segments&quot;, <br/> &quot;only_expunge_deletes&quot;</p>
<p>See the forcemerge docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-forcemerge.html&gt; for more information.</p> <h3>get_upgrade()</h3>
<pre>    $response = $e-&gt;indices-&gt;get_upgrade(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The get_upgrade() method returns information about which indices need to be upgraded, which can be done with the upgrade() method.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the upgrade docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-upgrade.html&gt; for more information.</p> <h3>upgrade()</h3>
<pre>    $response = $e-&gt;indices-&gt;upgrade(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The upgrade() method upgrades all segments in the specified indices to the latest format.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;only_ancient_segments&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the upgrade docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-upgrade.html&gt; for more information.</p> <h2>MAPPING METHODS</h2> <h3>put_mapping()</h3>
<pre>    $response = $e-&gt;indices-&gt;put_mapping(
        index =&gt; 'index' | \@indices    # optional,
        type  =&gt; 'type',                # optional
        body  =&gt; { mapping }            # required
    )
</pre>
<p>The put_mapping() method is used to create or update a type mapping on an existing index. Mapping updates are allowed to add new fields, but not to overwrite or change existing fields.</p>
<p>For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_mapping(
        index   =&gt; 'users',
        type    =&gt; 'user',
        body    =&gt; {
            user =&gt; {
                properties =&gt; {
                    name =&gt; { type =&gt; 'string'  },
                    age  =&gt; { type =&gt; 'integer' }
                }
            }
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;update_all_types&quot;</p>
<p>See the put_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-put-mapping.html&gt; for more information.</p> <h3>get_mapping()</h3>
<pre>    $result = $e-&gt;indices-&gt;get_mapping(
        index =&gt; 'index' | \@indices    # optional,
        type  =&gt; 'type'  | \@types      # optional
    );
</pre>
<p>The get_mapping() method returns the type definitions for one, more or all types in one, more or all indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-mapping.html&gt; for more information.</p> <h3>get_field_mapping()</h3>
<pre>    $result = $e-&gt;indices-&gt;get_field_mapping(
        index =&gt; 'index'  | \@indices    # optional,
        type  =&gt; 'type'   | \@types      # optional,
        fields =&gt; 'field' | \@fields     # required
        include_defaults =&gt; 0 | 1
    );
</pre>
<p>The get_field_mapping() method returns the field definitions for one, more or all fields in one, more or all types and indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;local&quot;</p>
<p>See the get_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-field-mapping.html&gt; for more information.</p> <h3>exists_type()</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists_type(
        index =&gt; 'index' | \@indices    # required,
        type  =&gt; 'type'  | \@types      # required
    );
</pre>
<p>The exists_type() method checks for the existence of all specified types in all specified indices, and returns 1 or the empty string.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the exists_type docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-types-exists.html&gt; for more information.</p> <h2>ALIAS METHODS</h2> <h3>update_aliases()</h3>
<pre>    $response = $e-&gt;indices-&gt;update_aliases(
        body =&gt; { actions }             # required
    );
</pre>
<p>The update_aliases() method changes (by adding or removing) multiple index aliases atomically. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;update_aliases(
        body =&gt; {
            actions =&gt; [
                { add    =&gt; { alias =&gt; 'current', index =&gt; 'logs_2013_09' }},
                { remove =&gt; { alias =&gt; 'current', index =&gt; 'logs_2013_08' }}
            ]
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the update_aliases docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>put_alias()</h3>
<pre>    $response = $e-&gt;indices-&gt;put_alias(
        index =&gt; 'index' | \@indices,       # required
        name  =&gt; 'alias',                   # required
        body  =&gt; { alias defn }             # optional
    );
</pre>
<p>The put_alias() method creates an index alias. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_alias(
        index =&gt; 'my_index',
        name  =&gt; 'twitter',
        body =&gt; {
            filter =&gt; { term =&gt; { user_id =&gt; 'twitter' }}
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the put_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>get_alias()</h3>
<pre>    $result = $e-&gt;indices-&gt;get_alias(
        index   =&gt; 'index' | \@indices,     # optional
        name    =&gt; 'alias' | \@aliases      # optional
    );
</pre>
<p>The get_alias() method returns the alias definitions for the specified aliases in the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the get_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>exists_alias()</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists_alias(
        index   =&gt; 'index' | \@indices,     # optional
        name    =&gt; 'alias' | \@aliases      # required
    );
</pre>
<p>The exists_alias() method returns 1 or the empty string depending on whether the specified aliases exist in the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the exists_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>delete_alias()</h3>
<pre>    $response = $e-&gt;indices-&gt;delete_alias(
        index   =&gt; 'index' | \@indices        # required,
        name    =&gt; 'alias' | \@aliases        # required
    );
</pre>
<p>The delete_alias() method deletes one or more aliases from one or more indices.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h2>SETTINGS METHODS</h2> <h3>put_settings()</h3>
<pre>    $response = $e-&gt;indices-&gt;put_settings(
        index   =&gt; 'index' | \@indices      # optional
        body    =&gt; { settings }
    );
</pre>
<p>The put_settings() method sets the index settings for the specified indices or all indices. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_settings(
        body =&gt; {
            &quot;index.refresh_interval&quot; =&gt; -1
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;preserve_existing&quot;, <br/> &quot;timeout&quot;</p>
<p>See the put_settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-update-settings.html&gt; for more information.</p> <h3>get_settings()</h3>
<pre>    $result = $e-&gt;indices-&gt;get_settings(
        index   =&gt; 'index' | \@indices      # optional
        name    =&gt; 'name'  | \@names        # optional
    );
</pre>
<p>The get_settings() method retrieves the index settings for the specified indices or all indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-settings.html&gt; for more information.</p> <h2>TEMPLATE METHODS</h2> <h3>put_template()</h3>
<pre>    $response = $e-&gt;indices-&gt;put_template(
        name =&gt; 'template'                  # required
        body =&gt; { template defn }           # required
    );
</pre>
<p>The put_template() method is used to create or update index templates.</p>
<p>Query string parameters: <br/> &quot;create&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;order&quot;, <br/> &quot;timeout&quot;</p>
<p>See the put_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>get_template()</h3>
<pre>    $result = $e-&gt;indices-&gt;get_template(
        name  =&gt; 'template' | \@templates # optional
    );
</pre>
<p>The get_template() method is used to retrieve a named template.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;include_type_name&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>exists_template()</h3>
<pre>    $result = $e-&gt;indices-&gt;exists_template(
        name  =&gt; 'template'                 # optional
    );
</pre>
<p>The exists_template() method is used to check whether the named template exists.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>delete_template()</h3>
<pre>    $response = $e-&gt;indices-&gt;delete_template(
        name  =&gt; 'template'                 # required
    );
</pre>
<p>The delete_template() method is used to delete a named template.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the delete_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h2>STATS METHODS</h2> <h3>stats()</h3>
<pre>    $result = $e-&gt;indices-&gt;stats(
        index   =&gt; 'index'  | \@indices      # optional
        metric  =&gt; 'metric' | \@metrics      # optional
    );
</pre>
<p>The stats() method returns statistical information about one, more or all indices. By default it returns all metrics, but you can limit which metrics are returned by specifying the &quot;metric&quot;.</p>
<p>Allowed metrics are: <br/> &quot;_all&quot;, <br/> &quot;completion&quot; <br/> &quot;docs&quot;, <br/> &quot;fielddata&quot;, <br/> &quot;filter_cache&quot;, <br/> &quot;flush&quot;, <br/> &quot;get&quot;, <br/> &quot;id_cache&quot;, <br/> &quot;indexing&quot;, <br/> &quot;merge&quot;, <br/> &quot;percolate&quot;, <br/> &quot;query_cache&quot;, <br/> &quot;refresh&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;search&quot;, <br/> &quot;segments&quot;, <br/> &quot;store&quot;</p>
<p>Query string parameters: <br/> &quot;completion_fields&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;fielddata_fields&quot;, <br/> &quot;fields&quot;, <br/> &quot;groups&quot;, <br/> &quot;human&quot;, <br/> &quot;include_segment_file_sizes&quot;, <br/> &quot;level&quot;, <br/> &quot;types&quot;</p>
<p>See the stats docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-stats.html&gt; for more information.</p> <h3>recovery()</h3>
<pre>    $result = $e-&gt;indices-&gt;recovery(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>Provides insight into on-going shard recoveries.</p>
<p>Query string parameters: <br/> &quot;active_only&quot;, <br/> &quot;detailed&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the recovery docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-recovery.html&gt; for more information.</p> <h3>segments()</h3>
<pre>    $result = $e-&gt;indices-&gt;segments(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>The segments() method is used to return information about the segments that an index contains.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;verbose&quot;</p>
<p>See the segments docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-segments.html&gt; for more information.</p> <h3>shard_stores()</h3>
<pre>    $result = $e-&gt;indices-&gt;shard_stores(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>The shard_stores() method is used to find out which nodes contain copies of which shards, whether the shards are allocated or not.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;status&quot;</p>
<p>See the shard_stores docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-shards-stores.html&gt; for more information.</p> <h2>QUERY AND ANALYSIS METHODS</h2> <h3>analyze()</h3>
<pre>    $result = $e-&gt;indices-&gt;analyze(
        index   =&gt; 'index'                  # optional,
        body    =&gt; 'text to analyze'
    );
</pre>
<p>The analyze() method passes the text in the &quot;body&quot; through the specified &quot;analyzer&quot;, &quot;tokenizer&quot; or token &quot;filter&quot; - which may be global, or associated with a particular index or field - and returns the tokens. Very useful for debugging analyzer configurations.</p>
<p>Query string parameters: <br/> &quot;error_trace&quot;, <br/> &quot;human&quot;</p>
<p>See the analyze docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-analyze.html&gt; for more information.</p> <h3>validate_query()</h3>
<pre>    $result = $e-&gt;indices-&gt;validate_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { query }
    );
</pre>
<p>The validate_query() method accepts a query in the &quot;body&quot; and checks whether the query is valid or not. Most useful when &quot;explain&quot; is set to &quot;true&quot;, in which case it includes an execution plan in the output.</p>
<p>Query string parameters: <br/> &quot;all_shards&quot;, <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;error_trace&quot;, <br/> &quot;explain&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;q&quot;, <br/> &quot;rewrite&quot;</p>
<p>See the validate_query docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-validate.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2024 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

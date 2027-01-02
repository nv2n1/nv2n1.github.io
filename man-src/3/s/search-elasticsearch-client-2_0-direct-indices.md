---
title: "Search::Elasticsearch::Client::2_0::Direct::Indices(3)"
name: "search-elasticsearch-client-2_0-direct-indices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-elasticsearch-client-2_0-direct-indices/"
description: "Search::Elasticsearch::Client::2_0::Direct::Indices – A client for running index-level requests"
---

<p>Search::Elasticsearch::Client::2_0::Direct::Indices – A client for running index-level requests</p> <h2>VERSION</h2>
<p>version 6.81</p> <h2>DESCRIPTION</h2>
<p>This module provides methods to make index-level requests, such as creating and deleting indices, managing type mappings, index settings, warmers, index templates and aliases.</p>
<p>It does Search::Elasticsearch::Role::Client::Direct.</p> <h2>INDEX METHODS</h2> <h3>&quot;create()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;create(
        index =&gt; 'my_index'             # required
        body  =&gt; {                      # optional
            index settings
            mappings
            warmers
        }
    );
</pre>
<p>The &quot;create()&quot; method is used to create an index. Optionally, index settings, type mappings and index warmers can be added at the same time.</p>
<p>Query string parameters: <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;update_all_types&quot;</p>
<p>See the create index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-create-index.html&gt; for more information.</p> <h3>&quot;get()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;get(
        index   =&gt; 'index'   | \@indices    # optional
        feature =&gt; 'feature' | \@features   # optional
    );
</pre>
<p>Returns the aliases, settings, mappings, and warmers for the specified indices. The &quot;feature&quot; parameter can be set to none or more of: &quot;_settings&quot;, &quot;_mappings&quot;, &quot;_warmers&quot; and &quot;_aliases&quot;.</p>
<p>See the get index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-index.html&gt;.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p> <h3>&quot;exists()&quot;</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The &quot;exists()&quot; method returns 1 or the empty string to indicate whether the specified index or indices exist.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the index exists docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-indices-exists.html&gt; for more information.</p> <h3>&quot;delete()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;delete(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The &quot;delete()&quot; method deletes the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-delete-index.html&gt; for more information.</p> <h3>&quot;close()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;close(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The &quot;close()&quot; method closes the specified indices, reducing resource usage but allowing them to be reopened later.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot; <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the close index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-open-close.html&gt; for more information.</p> <h3>&quot;open()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;open(
        index =&gt; 'index' | \@indices    # required
    );
</pre>
<p>The &quot;open()&quot; method opens closed indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot; <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the open index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-open-close.html&gt; for more information.</p> <h3>&quot;clear_cache()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;clear_cache(
        index =&gt; 'index' | \@indices        # optional
    );
</pre>
<p>The &quot;clear_cache()&quot; method is used to clear the in-memory filter, fielddata, or id cache for the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;fielddata&quot;, <br/> &quot;fields&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;query&quot;, <br/> &quot;recycler&quot;, <br/> &quot;request&quot;</p>
<p>See the clear_cache docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-clearcache.html&gt; for more information.</p> <h3>&quot;refresh()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;refresh(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;refresh()&quot; method refreshes the specified indices (or all indices), allowing recent changes to become visible to search. This process normally happens automatically once every second by default.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;force&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the refresh index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-refresh.html&gt; for more information.</p> <h3>&quot;flush()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;flush(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;flush()&quot; method causes the specified indices (or all indices) to be written to disk with an &quot;fsync&quot;, and clears out the transaction log. This process normally happens automatically.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;force&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;wait_if_ongoing&quot;</p>
<p>See the flush index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-flush.html&gt; for more information.</p> <h3>&quot;flush_synced()&quot;</h3>
<pre>    $respnse = $e-&gt;indices-&gt;flush_synced(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;flush_synced()&quot; method does a synchronised <b>flush()</b> on the primaries and replicas of all the specified indices. In other words, after flushing it tries to write a &quot;sync_id&quot; on the primaries and replicas to mark them as containing the same documents. During recovery, if a replica has the same &quot;sync_id&quot; as the primary, then it doesn't need to check whether the segment files on primary and replica are the same, and it can move on directly to just replaying the translog. This can greatly speed up recovery.</p>
<p>Synced flushes happens automatically in the background on indices that have not received any writes for a while, but the <b>flush_synced()</b> method can be used to trigger this process manually, eg before shutting down. Any new commits immediately break the sync.</p>
<p>See the flush synced docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-synced-flush.html&gt; for more information.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;</p> <h3>&quot;forcemerge()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;forcemerge(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;forcemerge()&quot; method rewrites all the data in an index into at most &quot;max_num_segments&quot;. This is a very heavy operation and should only be run with care, and only on indices that are no longer being updated.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flush&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;max_num_segments&quot;, <br/> &quot;only_expunge_deletes&quot;, <br/> &quot;wait_for_merge&quot;</p>
<p>See the forcemerge docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-forcemerge.html&gt; for more information.</p> <h3>&quot;optimize()&quot;</h3>
<p>The &quot;optimize()&quot; method is deprecated in 2.x and will be replaced by <b>forcemerge()</b>;</p>

<pre>    $response = $e-&gt;indices-&gt;optimize(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;optimize()&quot; method rewrites all the data in an index into at most &quot;max_num_segments&quot;. This is a very heavy operation and should only be run with care, and only on indices that are no longer being updated.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flush&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;max_num_segments&quot;, <br/> &quot;only_expunge_deletes&quot;, <br/> &quot;wait_for_merge&quot;</p>
<p>See the optimize index docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-optimize.html&gt; for more information.</p> <h3>&quot;get_upgrade()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;get_upgrade(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;get_upgrade()&quot; method returns information about which indices need to be upgraded, which can be done with the &quot;upgrade()&quot; method.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;</p>
<p>See the upgrade docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-upgrade.html&gt; for more information.</p> <h3>&quot;upgrade()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;upgrade(
        index =&gt; 'index' | \@indices    # optional
    );
</pre>
<p>The &quot;upgrade()&quot; method upgrades all segments in the specified indices to the latest format.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;only_ancient_segments&quot;, <br/> &quot;wait_for_completion&quot;</p>
<p>See the upgrade docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-upgrade.html&gt; for more information.</p> <h2>MAPPING METHODS</h2> <h3>&quot;put_mapping()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;put_mapping(
        index =&gt; 'index' | \@indices    # optional,
        type  =&gt; 'type',                # required
        body  =&gt; { mapping }            # required
    )
</pre>
<p>The &quot;put_mapping()&quot; method is used to create or update a type mapping on an existing index. Mapping updates are allowed to add new fields, but not to overwrite or change existing fields.</p>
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
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;update_all_types&quot;</p>
<p>See the put_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-put-mapping.html&gt; for more information.</p> <h3>&quot;get_mapping()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_mapping(
        index =&gt; 'index' | \@indices    # optional,
        type  =&gt; 'type'  | \@types      # optional
    );
</pre>
<p>The &quot;get_mapping()&quot; method returns the type definitions for one, more or all types in one, more or all indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the get_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-mapping.html&gt; for more information.</p> <h3>&quot;get_field_mapping()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_field_mapping(
        index =&gt; 'index'  | \@indices    # optional,
        type  =&gt; 'type'   | \@types      # optional,
        fields =&gt; 'field' | \@fields     # required
        include_defaults =&gt; 0 | 1
    );
</pre>
<p>The &quot;get_field_mapping()&quot; method returns the field definitions for one, more or all fields in one, more or all types and indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;include_defaults&quot;, <br/> &quot;local&quot;</p>
<p>See the get_mapping docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-field-mapping.html&gt; for more information.</p> <h3>&quot;exists_type()&quot;</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists_type(
        index =&gt; 'index' | \@indices    # required,
        type  =&gt; 'type'  | \@types      # required
    );
</pre>
<p>The &quot;exists_type()&quot; method checks for the existence of all specified types in all specified indices, and returns 1 or the empty string.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the exists_type docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-types-exists.html&gt; for more information.</p> <h2>ALIAS METHODS</h2> <h3>&quot;update_aliases()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;update_aliases(
        body =&gt; { actions }             # required
    );
</pre>
<p>The &quot;update_aliases()&quot; method changes (by adding or removing) multiple index aliases atomically. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;update_aliases(
        body =&gt; {
            actions =&gt; [
                { add    =&gt; { alias =&gt; 'current', index =&gt; 'logs_2013_09' }},
                { remove =&gt; { alias =&gt; 'current', index =&gt; 'logs_2013_08' }}
            ]
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the update_aliases docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>&quot;get_aliases()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_aliases(
        index   =&gt; 'index' | \@indices,     # optional
        alias   =&gt; 'alias' | \@aliases      # optional
    );
</pre>
<p>The &quot;get_aliases()&quot; method returns a list of aliases per index for all the specified indices.</p>
<p>Query string parameters: <br/> &quot;local&quot;, <br/> &quot;timeout&quot;</p>
<p>See the get_aliases docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>&quot;put_alias()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;put_alias(
        index =&gt; 'index' | \@indices,       # required
        name  =&gt; 'alias',                   # required
        body  =&gt; { alias defn }             # optional
    );
</pre>
<p>The &quot;put_alias()&quot; method creates an index alias. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_alias(
        index =&gt; 'my_index',
        name  =&gt; 'twitter',
        body =&gt; {
            filter =&gt; { term =&gt; { user_id =&gt; 'twitter' }}
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the put_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>&quot;get_alias()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_alias(
        index   =&gt; 'index' | \@indices,     # optional
        name    =&gt; 'alias' | \@aliases      # optional
    );
</pre>
<p>The &quot;get_alias()&quot; method returns the alias definitions for the specified aliases in the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the get_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>&quot;exists_alias()&quot;</h3>
<pre>    $bool = $e-&gt;indices-&gt;exists_alias(
        index   =&gt; 'index' | \@indices,     # optional
        name    =&gt; 'alias' | \@aliases      # optional
    );
</pre>
<p>The &quot;exists_alias()&quot; method returns 1 or the empty string depending on whether the specified aliases exist in the specified indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the exists_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h3>&quot;delete_alias()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;delete_alias(
        index   =&gt; 'index' | \@indices        # required,
        name    =&gt; 'alias' | \@aliases        # required
    );
</pre>
<p>The &quot;delete_alias()&quot; method deletes one or more aliases from one or more indices.</p>
<p>Query string parameters: <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;</p>
<p>See the delete_alias docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html&gt; for more information.</p> <h2>SETTINGS METHODS</h2> <h3>&quot;put_settings()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;put_settings(
        index   =&gt; 'index' | \@indices      # optional
        body    =&gt; { settings }
    );
</pre>
<p>The &quot;put_settings()&quot; method sets the index settings for the specified indices or all indices. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_settings(
        body =&gt; {
            &quot;index.refresh_interval&quot; =&gt; -1
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the put_settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-update-settings.html&gt; for more information.</p> <h3>&quot;get_settings()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_settings(
        index   =&gt; 'index' | \@indices      # optional
        name    =&gt; 'name'  | \@names        # optional
    );
</pre>
<p>The &quot;get_settings()&quot; method retrieves the index settings for the specified indices or all indices.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the get_settings docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-get-settings.html&gt; for more information.</p> <h2>TEMPLATE METHODS</h2> <h3>&quot;put_template()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;put_template(
        name =&gt; 'template'                  # required
        body =&gt; { template defn }           # required
    );
</pre>
<p>The &quot;put_template()&quot; method is used to create or update index templates.</p>
<p>Query string parameters: <br/> &quot;create&quot;, <br/> &quot;flat_settings&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;op_type&quot;, <br/> &quot;order&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the put_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>&quot;get_template()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;get_template(
        name  =&gt; 'template' | \@templates # optional
    );
</pre>
<p>The &quot;get_template()&quot; method is used to retrieve a named template.</p>
<p>Query string parameters: <br/> &quot;flat_settings&quot;, <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>&quot;exists_template()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;exists_template(
        name  =&gt; 'template'                 # required
    );
</pre>
<p>The &quot;exists_template()&quot; method is used to check whether the named template exists.</p>
<p>Query string parameters: <br/> &quot;local&quot;, <br/> &quot;master_timeout&quot;</p>
<p>See the get_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h3>&quot;delete_template()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;delete_template(
        name  =&gt; 'template'                 # required
    );
</pre>
<p>The &quot;delete_template()&quot; method is used to delete a named template.</p>
<p>Query string parameters: <br/> &quot;master_timeout&quot;, <br/> &quot;timeout&quot;, <br/> &quot;version&quot;, <br/> &quot;version_type&quot;</p>
<p>See the delete_template docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-templates.html&gt; for more information.</p> <h2>WARMER METHODS</h2> <h3>&quot;put_warmer()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;put_warmer(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        name    =&gt; 'warmer',                # required
        body    =&gt; { warmer defn }          # required
    );
</pre>
<p>The &quot;put_warmer()&quot; method is used to create or update named warmers which are used to <i>warm up</i> new segments in the index before they are exposed to user searches. For instance:</p>

<pre>    $response = $e-&gt;indices-&gt;put_warmer(
        index   =&gt; 'my_index',
        name    =&gt; 'date_field_warmer',
        body    =&gt; {
            sort =&gt; 'date'
        }
    );
</pre>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;master_timeout&quot;, <br/> &quot;request_cache&quot;</p>
<p>See the put_warmer docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-warmers.html&gt; for more information.</p> <h3>&quot;get_warmer()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;get_warmer(
        index   =&gt; 'index'  | \@indices,    # optional
        type    =&gt; 'type'   | \@types,      # optional
        name    =&gt; 'warmer' | \@warmers,    # optional
    );
</pre>
<p>The &quot;get_warmer()&quot; method is used to retrieve warmers by name.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;local&quot;</p>
<p>See the get_warmer docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-warmers.html&gt; for more information.</p> <h3>&quot;delete_warmer()&quot;</h3>
<pre>    $response = $e-&gt;indices-&gt;get_warmer(
        index   =&gt; 'index'  | \@indices,    # required
        name    =&gt; 'warmer' | \@warmers,    # required
    );
</pre>
<p>The &quot;delete_warmer()&quot; method is used to delete warmers by name.</p>
<p>Query string parameters: <br/> &quot;master_timeout&quot;</p>
<p>See the delete_warmer docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-warmers.html&gt; for more information.</p> <h2>STATS METHODS</h2> <h3>&quot;stats()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;stats(
        index   =&gt; 'index'  | \@indices      # optional
        metric  =&gt; 'metric' | \@metrics      # optional
    );
</pre>
<p>The &quot;stats()&quot; method returns statistical information about one, more or all indices. By default it returns all metrics, but you can limit which metrics are returned by specifying the &quot;metric&quot;.</p>
<p>Allowed metrics are: <br/> &quot;_all&quot;, <br/> &quot;completion&quot; <br/> &quot;docs&quot;, <br/> &quot;fielddata&quot;, <br/> &quot;filter_cache&quot;, <br/> &quot;flush&quot;, <br/> &quot;get&quot;, <br/> &quot;id_cache&quot;, <br/> &quot;indexing&quot;, <br/> &quot;merge&quot;, <br/> &quot;percolate&quot;, <br/> &quot;query_cache&quot;, <br/> &quot;refresh&quot;, <br/> &quot;request_cache&quot;, <br/> &quot;search&quot;, <br/> &quot;segments&quot;, <br/> &quot;store&quot;, <br/> &quot;warmer&quot;</p>
<p>Query string parameters: <br/> &quot;completion_fields&quot;, <br/> &quot;fielddata_fields&quot;, <br/> &quot;fields&quot;, <br/> &quot;groups&quot;, <br/> &quot;human&quot;, <br/> &quot;level&quot;, <br/> &quot;types&quot;</p>
<p>See the stats docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-stats.html&gt; for more information.</p> <h3>&quot;recovery()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;recovery(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>Provides insight into on-going shard recoveries.</p>
<p>Query string parameters: <br/> &quot;active_only&quot;, <br/> &quot;detailed&quot;, <br/> &quot;human&quot;</p>
<p>See the recovery docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-recovery.html&gt; for more information.</p> <h3>&quot;segments()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;segments(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>The &quot;segments()&quot; method is used to return information about the segments that an index contains.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;verbose&quot;</p>
<p>See the segments docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-segments.html&gt; for more information.</p> <h3>&quot;shard_stores()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;shard_stores(
        index   =&gt; 'index' | \@indices      # optional
    );
</pre>
<p>The &quot;shard_stores()&quot; method is used to find out which nodes contain copies of which shards, whether the shards are allocated or not.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;human&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;status&quot;</p>
<p>See the shard_stores docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-shards-stores.html&gt; for more information.</p> <h2>QUERY AND ANALYSIS METHODS</h2> <h3>&quot;analyze()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;analyze(
        index   =&gt; 'index'                  # optional,
        body    =&gt; 'text to analyze'
    );
</pre>
<p>The &quot;analyze()&quot; method passes the text in the &quot;body&quot; through the specified &quot;analyzer&quot;, &quot;tokenizer&quot; or token &quot;filter&quot; - which may be global, or associated with a particular index or field - and returns the tokens. Very useful for debugging analyzer configurations.</p>
<p>Query string parameters: <br/> &quot;analyzer&quot;, <br/> &quot;attributes&quot;, <br/> &quot;char_filter&quot;, <br/> &quot;explain&quot;, <br/> &quot;field&quot;, <br/> &quot;filter&quot;, <br/> &quot;format&quot;, <br/> &quot;prefer_local&quot;, <br/> &quot;text&quot;, <br/> &quot;tokenizer&quot;</p>
<p>See the analyze docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-analyze.html&gt; for more information.</p> <h3>&quot;validate_query()&quot;</h3>
<pre>    $result = $e-&gt;indices-&gt;validate_query(
        index   =&gt; 'index' | \@indices,     # optional
        type    =&gt; 'type'  | \@types,       # optional
        body    =&gt; { query }
    );
</pre>
<p>The &quot;validate_query()&quot; method accepts a query in the &quot;body&quot; and checks whether the query is valid or not. Most useful when &quot;explain&quot; is set to &quot;true&quot;, in which case it includes an execution plan in the output.</p>
<p>Query string parameters: <br/> &quot;allow_no_indices&quot;, <br/> &quot;analyze_wildcard&quot;, <br/> &quot;analyzer&quot;, <br/> &quot;default_operator&quot;, <br/> &quot;df&quot;, <br/> &quot;explain&quot;, <br/> &quot;expand_wildcards&quot;, <br/> &quot;ignore_unavailable&quot;, <br/> &quot;lenient&quot;, <br/> &quot;lowercase_expanded_terms&quot; <br/> &quot;q&quot;, <br/> &quot;rewrite&quot;</p>
<p>See the validate_query docs &lt;http://www.elastic.co/guide/en/elasticsearch/reference/current/indices-validate.html&gt; for more information.</p> <h2>AUTHOR</h2>
<p>Enrico Zimuel &lt;enrico.zimuel@elastic.co&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Elasticsearch BV.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

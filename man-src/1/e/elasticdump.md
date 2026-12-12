---

title: "elasticdump(1)"
name: "elasticdump"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elasticdump/"
description: "elasticdump – Import and export tools for elasticsearch"
---

<p> elasticdump &#8211; Import and export tools for elasticsearch</p>
<h2>SYNOPSIS</h2>
<p> <code>elasticdump</code> <i>&#8211;input SOURCE &#8211;output DESTINATION </i>[<i>OPTIONS</i>]</p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>--input</code></dt>
<dd> Source location (required)</dd>
<dt><code>--output</code></dt>
<dd> Destination location (required)</dd>
<dt><code>--limit</code></dt>
<dd> How many objects to move in bulk per operation (default: 100)</dd>
<dt><code>--debug</code></dt>
<dd> Display the elasticsearch commands being used (default: false)</dd>
<dt><code>--type</code></dt>
<dd> What are we exporting? (default: data, options: [data, mapping])</dd>
<dt><code>--delete</code></dt>
<dd> Delete documents one-by-one from the input as they are moved. Will not delete the source index</dd>
<dd> (default: false)</dd>
<dt><code>--searchBody</code></dt>
<dd> Preform a partial extract based on search results (when ES is the input, default: &#8216;{&quot;query&quot;: { &quot;match_all&quot;: {} } }&#8217;)</dd>
<dt><code>--all</code></dt>
<dd> Load/store documents from ALL indexes (default: false)</dd>
<dt><code>--bulk</code></dt>
<dd> Leverage elasticsearch Bulk API when writing documents (default: false)</dd>
<dt><code>--ignore-errors</code></dt>
<dd> Will continue the read/write loop on write error (default: false)</dd>
<dt><code>--scrollTime</code></dt>
<dd> Time the nodes will hold the requested search in order. (default: 10m)</dd>
<dt><code>--maxSockets</code></dt>
<dd> How many simultaneous HTTP requests can we process make? (default: 5 [node &lt;= v0.10.x] / Infinity [node &gt;= v0.11.x] )</dd>
<dt><code>--bulk-use-output-index-name</code></dt>
<dd> Force use of destination index name (the actual output URL) as destination while bulk writing to ES. Allows leveraging Bulk API copying data inside the same elasticsearch instance. (default: false)</dd>
<dt><code>--timeout</code></dt>
<dd> Integer containing the number of milliseconds to wait for a request to respond before aborting the request. Passed directly to the request library. If used in bulk writing, it will result in the entire batch not being written. Mostly used when you don&#8217;t care too much if you lose some data when importing but rather have speed.</dd>
<dt><code>--skip</code></dt>
<dd> Integer containing the number of rows you wish to skip ahead from the input transport. When importing a large index, things can go wrong, be it connectivity, crashes, someone forgetting to `screen`, etc. This allows you to start the dump again from the last known line written (as logged by the `offset` in the output). Please be advised that since no sorting is specified when the dump is initially created, there&#8217;s no real way to guarantee that the skipped rows have already been written/parsed. This is more of an option for when you want to get most data as possible in the index without concern for losing some rows in the process, gsimilar to the `timeout` option.</dd>
<dt><code>--inputTransport</code></dt>
<dd> Provide a custom js file to us as the input transport</dd>
<dt><code>--outputTransport</code></dt>
<dd> Provide a custom js file to us as the output transport</dd>
<dt><code>--help</code></dt>
<dd> This page</dd></dl>
<h2>EXAMPLES</h2>
<p> Copy an index from production to staging with mappings:</p>
<dl>
<dt>
<pre><code>
elasticdump-- input = http :                               //production.es.com:9200/my_index \
--output=http://staging.es.com:9200/my_index \
--type=mapping
                             elasticdump \--input = http : //production.es.com:9200/my_index \
--output=http://staging.es.com:9200/my_index \
--type=data
                                                           Backup index data to a file :
    elasticdump \--input = http :                               //production.es.com:9200/my_index \
--output=/data/my_index_mapping.json \
--type=mapping
                                  elasticdump \--input = http : //production.es.com:9200/my_index \
--output=/data/my_index.json \
--type=data
                                                                Backup and index to a gzip using stdout :
    elasticdump \--input = http : //production.es.com:9200/my_index \
--output=$ \
| gzip &gt; /data/my_index.json.gz
                                  Backup ALL indices,
              then use Bulk API to populate another ES cluster :
    elasticdump \--all = true --input = http :                                                                                 //production-a.es.com:9200/ \
--output=/data/production.json
                                               elasticdump \--bulk = true --input = / data / production.json-- output = http : // production-b.es.com:9200/
                                                                                                                               Backup the results of a query to a file :
    elasticdump \--input = http: //production.es.com:9200/my_index \
--output=query.json \
--searchBody '{"query":{"term":{"username": "admin"}}}'
</code></pre>
<h2>SEE ALSO</h2>
<p> <a rel="nofollow" href="https://github.com/taskrabbit/elasticsearch-dump">https://github.com/taskrabbit/elasticsearch-dump</a> </p>

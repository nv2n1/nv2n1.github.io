---
title: "hypothesis-client-annotations-search(1)"
name: "hypothesis-client-annotations-search"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis-client-annotations-search/"
description: "hypothesis-client annotations search – Search for annotations with optional filters"
---

<p>hypothesis-client annotations search – Search for annotations with optional filters</p> <h2>SYNOPSIS</h2>
<pre><code>hypothesis-client annotations search [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Search for annotations with optional filters</p> <h2>OPTIONS</h2>
<p><b>--limit</b> &lt;LIMIT&gt;</p>
<dl> 
 
<dd>The maximum number of annotations to return.</dd> 
 
<dd>Default: 20. Range: [ 0 .. 200 ]</dd> 
 
<dd>[default: 20]</dd>
</dl>
<p><b>--sort</b> &lt;SORT&gt;</p>
<dl> 
 
<dd>The field by which annotations should be sorted One of created, updated, id, group, user</dd> 
 
<dd>Default: updated</dd> 
 
<dd>[default: updated] [possible values: created, updated, id, group, user]</dd>
</dl>
<p><b>--search-after</b> &lt;SEARCH_AFTER&gt;</p>
<dl> 
 
<dd>Example: &quot;2019-01-03T19:46:09.334Z&quot;</dd> 
 
<dd>Define a start point for a subset (page) of annotation search results. NOTE: make sure to set sort to `Sort::Asc` if using `search_after`</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--offset</b> &lt;OFFSET&gt;</p>
<dl> 
 
<dd>The number of initial annotations to skip in the result set.</dd> 
 
<dd>Default: 0. Range: &lt;= 9800. search_after is more efficient.</dd> 
 
<dd>[default: 0]</dd>
</dl>
<p><b>--order</b> &lt;ORDER&gt;</p>
<dl> 
 
<dd>The order in which the results should be sorted. One of asc, desc</dd> 
 
<dd>Default: desc</dd> 
 
<dd>[default: desc] [possible values: asc, desc]</dd>
</dl>
<p><b>--uri</b> &lt;URI&gt;</p>
<dl> 
 
<dd>Limit the results to annotations matching the specific URI or equivalent URIs.</dd> 
 
<dd>URI can be a URL (a web page address) or a URN representing another kind of resource such as DOI (Digital Object Identifier) or a PDF fingerprint.</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--uri-parts</b> &lt;URI_PARTS&gt;</p>
<dl> 
 
<dd>Limit the results to annotations containing the given keyword (tokenized chunk) in the URI. The value must exactly match an individual URI keyword</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--wildcard-uri</b> &lt;WILDCARD_URI&gt;</p>
<dl> 
 
<dd>Limit the results to annotations whose URIs match the wildcard pattern</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--user</b> &lt;USER&gt;</p>
<dl> 
 
<dd>Limit the results to annotations made by the specified user. (in the format `acct:&lt;username&gt;@&lt;authority&gt;`)</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--group</b> &lt;GROUP&gt;</p>
<dl> 
 
<dd>Limit the results to annotations made in the specified group (by group ID). This can be specified multiple times to retrieve multiple groups</dd>
</dl>
<p><b>--tag</b> &lt;TAG&gt;</p>
<dl> 
 
<dd>Limit the results to annotations tagged with the specified value</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--tags</b> &lt;TAGS&gt;</p>
<dl> 
 
<dd>Similar to tag but allows a list of multiple tags</dd>
</dl>
<p><b>--any</b> &lt;ANY&gt;</p>
<dl> 
 
<dd>Limit the results to annotations who contain the indicated keyword in any of the following fields: `quote`, `tags`, `text`, `url`</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--quote</b> &lt;QUOTE&gt;</p>
<dl> 
 
<dd>Limit the results to annotations that contain this text inside the text that was annotated</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--references</b> &lt;REFERENCES&gt;</p>
<dl> 
 
<dd>Returns annotations that are replies to this parent annotation ID</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--text</b> &lt;TEXT&gt;</p>
<dl> 
 
<dd>Limit the results to annotations that contain this text in their textual body</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>-o</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>json file to write search results to, writes to stdout if not given</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>

---
title: "Net::GitHub::V3::ResultSet(3)"
name: "net-github-v3-resultset"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-resultset/"
description: "Net::GitHub::V3::ResultSet – GitHub query iteration helper"
---

<p>Net::GitHub::V3::ResultSet – GitHub query iteration helper</p> <h2>SYNOPSIS</h2>
<p>For use by the role Net::GitHub::V3::Query:</p><pre><code>    use Net::GitHub::V3::ResultSet;
    $result_set = Net::GitHub::V3::ResultSet-&gt;new( url =&gt; $url );
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects in this class store the current status of a GitHub query while the user iterates over individual items. This happens behind the scenes, users of Net::GitHub::V3 don't need to know about this class.</p>
<p>Each of the V3 submodules holds one of these objects for every different pageable query which it handles.</p>
<p>The attributes have the following function:</p>
<dl> 
<dt>url</dt> 
<dd>Required for creating the object: This is the URL where a pageable GitHub query starts, and this URL will be used to identify the pagination when retrieving the next object, and also for the first call to the GitHub API.</dd> 
<dt>results</dt> 
<dd>An array reference holding the current page as retrieved by the most recent call to the GitHub API.</dd> 
<dt>cursor</dt> 
<dd>An integer pointing to the &quot;next&quot; position within the current page from which the next method will fetch an item.</dd> 
<dt>done</dt> 
<dd>A boolean indicating that there's no more item to be fetched from the API: The current results are the last.</dd> 
<dt>next_url</dt> 
<dd>The url from which more results can be fetched. Will be empty if there are no more pages.</dd>
</dl>

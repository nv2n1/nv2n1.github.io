---
title: "localsearch-search(1)"
name: "localsearch-search"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-search/"
description: "localsearch-search – Search for content"
---

<p>localsearch-search – Search for content</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch search [options...] [resource-type] &lt;search-terms&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>localsearch search</b> searches all indexed content for the given search terms. Results are returned in ascending order.</p>
<p><i>&lt;search-terms&gt;</i></p>
<p>One or more words to search for. When multiple terms are provided, the default operation is a logical AND. For logical OR operations, see <b>-r</b>.</p><p>If no search terms are supplied, then all items are returned.</p> <p>Only resources which currently exist will be returned by this command (see <b>--all</b> for more information).</p> <h2>RESOURCE TYPES</h2>
<p><b>-f, --files</b></p>
<p>Search for files of any type matching <i>search-terms</i>.</p>
<p><b>-s, --folders</b></p>
<p>Search for folders matching <i>search-terms</i>.</p>
<p><b>-m, --music</b></p>
<p>Search for music files matching <i>search-terms</i>.</p>
<p><b>--music-albums</b></p>
<p>Search for music albums matching <i>search-terms</i>.</p>
<p><b>--music-artists</b></p>
<p>Search for music artists matching <i>search-terms</i>.</p>
<p><b>-i, --images</b></p>
<p>Search for images matching <i>search-terms</i>.</p>
<p><b>-v, --videos</b></p>
<p>Search for videos matching <i>search-terms</i>.</p>
<p><b>-t, --documents</b></p>
<p>Search for documents matching <i>search-terms</i>.</p>
<p><b>--software</b></p>
<p>Search for software files matching <i>search-terms</i>.</p> <h2>OPTIONS</h2>
<p><b>-l, --limit=&lt;</b><b></b><i>limit</i><b>&gt;</b></p>
<p>Limit search to <i>limit</i> results.</p>
<p><b>-o, --offset=&lt;</b><b></b><i>offset</i><b>&gt;</b></p>
<p>Offset the search results by <i>offset</i>. For example, start at item number 10 in the results. The default is 0.</p>
<p><b>-d, --detailed</b></p>
<p>Show the unique URN associated with each search result and a snippet of the matched search terms, if any was provided.</p>
<p><b>-a, --all</b></p>
<p>Show results which might not be available. This might bebecause a removable media is not mounted for example. Without this option, resources are only shown if they exist.</p>
<p><b>-m, --mount=&lt;</b><b></b><i>FILE</i><b>&gt;</b></p>
<p>If a removable device mount path is specified, the information will be retrieved from the specific database for this mount point. If it is not specified, the data will be obtained from the main instance.</p> <h2>SEE ALSO</h2>
<p><b>localsearch status</b>(1), <b>localsearch tag</b>(1), <b>localsearch info</b>(1).</p>

---
title: "WWW::SearchResult(3)"
name: "www-searchresult"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-searchresult/"
description: "WWW::SearchResult – class for results returned from WWW::Search"
---

<p>WWW::SearchResult – class for results returned from WWW::Search</p> <h2>SYNOPSIS</h2>
<pre><code>    require WWW::Search;
    require WWW::SearchResult;
    $search = new WWW::Search;
    $search-&gt;native_query(WWW::Search::escape_query($query));
    # Get first result:
    $result = $search-&gt;next_result();</code></pre><h2>DESCRIPTION</h2>
<p>A framework for returning the results of &quot;WWW::Search&quot;.</p> <h2>SEE ALSO</h2>
<p>WWW::Search</p> <h2>REQUIRED RESULTS</h2>
<p>The particular fields returned in a result are backend- (search engine-) dependent. However, all search engines are required to return a url and title. (This list may grow in the future.)</p> <h2>METHODS AND FUNCTIONS</h2> <h3>new</h3>
<p>To create a new WWW::SearchResult, call</p>

<pre>    $result = new WWW::SearchResult();
</pre> <h3>url</h3>
<p>Returns the primary URL. Note that there may be a list of urls, see also methods &quot;urls&quot; and &quot;add_url&quot;. Nothing special is guaranteed about the primary URL other than that it is the first one returned by the back end.</p>
<p>Every result is required to have at least one URL.</p> <h3>add_url</h3>
<p>Add a URL to the list.</p> <h3>urls</h3>
<p>Return a reference to the list of urls. There is also a primary URL (&quot;url&quot;).</p> <h3>add_related_url</h3>
<p>Add a URL to the related_url list.</p> <h3>related_urls</h3>
<p>Return a reference to the list of related urls.</p> <h3>add_related_title</h3>
<p>Add a title to the list or related titles.</p> <h3>related_titles</h3>
<p>Return a reference to the list of related titles.</p> <h3>title, description, score, change_date, index_date, size, raw</h3>
<p>Set or get attributes of the result.</p>
<p>None of these attributes is guaranteed to be provided by a given backend. If an attribute is not provided its method will return &quot;undef&quot;.</p>
<p>Typical contents of these attributes:</p>
<dl> 
<dt>title</dt> 
<dd>The title of the hit result (typically that provided by the 'TITLE' HTML tag).</dd> 
<dt>description</dt> 
<dd>A brief description of the result, as provided (or not) by the search engine. Often the first few sentences of the document.</dd> 
<dt>source</dt> 
<dd>Source is either the base url for this result (as listed on the search engine's results page) or another copy of the full url path of the result. It might also indicate the source site name or address whence the result came, for example, 'CNN' or 'http://www.cnn.com' if the search result page said &quot;found at CNN.com&quot;. <p>This value is backend-specific; in fact very few backends set this value.</p> </dd> 
<dt>add_sources</dt> 
<dd>Same meaning as source above, for adding sources in case there are potentially multiple sources.</dd> 
<dt>sources</dt> 
<dd>Returns a reference to the list of sources.</dd> 
<dt>score</dt> 
<dd>A backend specific, numeric score of the search result. The exact range of scores is search-engine specific. Usually larger scores are better, but this is no longer required. See normalized_score for a backend independent score.</dd> 
<dt>normalized_score</dt> 
<dd>This is intended to be a backend-independent score of the search result. The range of this score is between 0 and 1000. Higher values indicate better quality results. <p>This is not really implemented since no one has created an backend-independent ranking algorithm.</p> </dd> 
<dt>change_date</dt> 
<dd>When the result was last changed. Typically this is the modification time of the destination web page.</dd> 
<dt>index_date</dt> 
<dd>When the search engine indexed the result.</dd> 
<dt>size</dt> 
<dd>The approximate size of the result, in bytes. This is only an approximation because search backends often report the size as &quot;18.4K&quot;; the best we can do with that number is return it as the value of 18.4 * 1024.</dd> 
<dt>raw</dt> 
<dd>The raw HTML for the entire result. Raw should be exactly the raw HTML for one entry. It should not include list or table setup commands (like ul or table tags), but it may include list item or table data commands (like li, tr, or td). Whether raw contains a list entry, table row, br-separated lines, or plain text is search-engine dependent. In fact, many backends do not even return it at all.</dd> 
<dt>as_HTML</dt> 
<dd>Convert the search result to a human-readable form, decorated with HTML for pretty-printing.</dd>
</dl> <h3>Others</h3>
<p>More attributes of the result. Backend-specific. Refer to the documentation of each backend for details.</p>
<dl> 
<dt>bid_amount</dt> 
 
<dt>bid_count</dt> 
 
<dt>bidder</dt> 
 
<dt>category</dt> 
 
<dt>company</dt> 
 
<dt>end_date</dt> 
 
<dt>image_url</dt> 
 
<dt>item_number</dt> 
 
<dt>location</dt> 
 
<dt>question_count</dt> 
 
<dt>seller</dt> 
 
<dt>shipping</dt> 
 
<dt>sold</dt> 
 
<dt>start_date</dt> 
 
<dt>thumb_url</dt> 
 
<dt>watcher_count</dt> 

</dl> <h2>AUTHOR</h2>
<p>WWW::SearchResult was written by John Heidemann. WWW::SearchResult is maintained by Martin Thurn.</p>

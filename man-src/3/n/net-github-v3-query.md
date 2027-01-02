---
title: "Net::GitHub::V3::Query(3)"
name: "net-github-v3-query"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-query/"
description: "Net::GitHub::V3::Query – Base Query role for Net::GitHub::V3"
---

<p>Net::GitHub::V3::Query – Base Query role for Net::GitHub::V3</p> <h2>SYNOPSIS</h2>
<pre><code>    package Net::GitHub::V3::XXX;
    use Moo;
    with 'Net::GitHub::V3::Query';</code></pre><h2>DESCRIPTION</h2>
<p>set Authentication and call API</p> <h3>ATTRIBUTES</h3>
<dl> 
<dt>login</dt> 
 
<dt>pass</dt> 
 
<dt>access_token</dt> 
<dd>Either set access_token from OAuth or login:pass for Basic Authentication <p>&lt;http://developer.github.com/&gt;</p> </dd> 
<dt>raw_string</dt> 
 
<dt>raw_response</dt> 
 
<dt>api_throttle</dt> 
<dd>API throttling is enabled by default, set api_throttle to 0 to disable it.</dd> 
<dt>rate_limit</dt> 
<dd>The maximum number of queries allowed per hour. 60 for anonymous users and 5,000 for authenticated users.</dd> 
<dt>rate_limit_remaining</dt> 
<dd>The number of requests remaining in the current rate limit window.</dd> 
<dt>rate_limit_reset</dt> 
<dd>The time the current rate limit resets in UTC epoch seconds.</dd> 
<dt>update_rate_limit</dt> 
<dd>Query the /rate_limit API (for free) to update the cached values for rate_limit, rate_limit_remaining, rate_limit_reset</dd> 
<dt>last_page</dt> 
<dd>Denotes the index of the last page in the pagination</dd> 
<dt>RaiseError</dt> 

</dl> <h3>METHODS</h3>
<dl> 
<dt>query</dt> 
<dd>Refer Net::GitHub::V3</dd> 
<dt>next_page</dt> 
<dd>Calls &quot;query&quot; with &quot;next_url&quot;. See Net::GitHub::V3</dd> 
<dt>prev_page</dt> 
<dd>Calls &quot;query&quot; with &quot;prev_url&quot;. See Net::GitHub::V3</dd> 
<dt>first_page</dt> 
<dd>Calls &quot;query&quot; with &quot;first_url&quot;. See Net::GitHub::V3</dd> 
<dt>last_page</dt> 
<dd>Calls &quot;query&quot; with &quot;last_url&quot;. See Net::GitHub::V3</dd> 
<dt>set_next_page</dt> 
<dd>Adjusts next_url to be a new url in the pagination space I.E. you are jumping to a new index in the pagination</dd> 
<dt>iterate($method_name, $arguments, $callback)</dt> 
<dd>This provides an helper to iterate over APIs call using pagination, using the combo: has_next_page, next_page... for you. <p>The arguments can be either a scalar if the function is using a single argument, an ArrayRef when the function is using multiple arguments. You can also use one HashRef for functions supporting named parameters.</p> <p>The callback function is called with a single item. The return value of the callback function can be used to stop the iteration when returning a 'false' value.</p> <p>In common cases, you want to return a true value: '1'.</p> <p>Sample usage:</p>  <pre>    $gh-&gt;org-&gt;iterate( 'repos', 'OrganizationName', sub {
        my $item = shift;
        print &quot;Repo Name is $item-&gt;{name}&quot;
        return 1; # if you want to continue iterating
        return;   # use a false value when you want to interrupt the iteration
    } );
    </pre> </dd> 
<dt>result_sets</dt> 
<dd>For internal use by the item-per-item pagination: This is a store of the state(s) for the pagination. Each entry maps the initial URL of a GitHub query to a Net::GitHub::V3::ResultSet object.</dd> 
<dt>next($url)</dt> 
<dd>Returns the next item for the query which started at $url, or undef if there are no more items.</dd> 
<dt>close($url)</dt> 
<dd>Terminates the item-per-item pagination for the query which started at $url.</dd>
</dl>
<p><i>NG_DEBUG</i></p>
<p>export NG_DEBUG=1 to view the request URL</p>
<p>NG_DEBUG &gt; 1 to view request/response string</p> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>

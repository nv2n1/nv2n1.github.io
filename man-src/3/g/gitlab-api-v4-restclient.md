---
title: "GitLab::API::v4::RESTClient(3)"
name: "gitlab-api-v4-restclient"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-restclient/"
description: "GitLab::API::v4::RESTClient – The HTTP client that does the heavy lifting."
---

<p>GitLab::API::v4::RESTClient – The HTTP client that does the heavy lifting.</p> <h2>DESCRIPTION</h2>
<p>Currently this class uses HTTP::Tiny and JSON::MaybeXS to do its job. This may change, and the interface may change, so documentation is lacking in order to not mislead people.</p>
<p>If you do want to customize how this class works then take a look at the source.</p>  <h2>http_tiny_request</h2>
<pre>    my $req = $api-&gt;rest_client-&gt;http_tiny_request();
</pre>
<p>The most recent request arrayref as passed to HTTP::Tiny.</p>
<p>If this is &quot;undef&quot; then no request has been made.</p> <h2>http_tiny_response</h2>
<pre>    my $res = $api-&gt;rest_client-&gt;http_tiny_response();
</pre>
<p>The most recent response hashref as passed back from HTTP::Tiny.</p>
<p>If this is &quot;undef&quot; and &quot;request&quot; is defined then no response was received and you will have encountered an error when making the request</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>

---
title: "Web::MREST::CLI(3)"
name: "web-mrest-cli"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-cli/"
description: "Web::MREST::CLI – CLI components for Web::MEST-based applications"
---

<p>Web::MREST::CLI – CLI components for Web::MEST-based applications</p> <h2>VERSION</h2>
<p>Version 0.284</p> <h2>DESCRIPTION</h2>
<p>Top-level module of the Web::MREST::CLI distribution. Exports some &quot;generalized&quot; functions that are used internally and might also be useful for writing CLI clients in general.</p> <h2>BASIC CLI CLIENT USAGE</h2>
<p>Once you have run the CLI client executable (&quot;mrest-cli&quot;) and assuming it is pointing correctly to a running MREST-compatible server, you can begin to explore the REST API by issuing the command:</p>

<pre>    get /
</pre>
<p>If the server is running at &quot;http://localhost:5000&quot;, the same information can by obtained by pointing a web browser to that URI.</p>
<p>This will produce a list of top-level resources. To view documentation on a resource called &quot;foo&quot;, issue the following command:</p>

<pre>    post docu pod foo
</pre>
<p>The documentation should include information on which HTTP methods can be used to access the resource.</p>
<p>To view documentation on the &quot;docu/pod&quot; resource itself:</p>

<pre>    post docu pod docu/pod
</pre>   <h2>FUNCTIONS</h2> <h3>init_cli_client</h3>
<p>Takes PARAMHASH containing possible parameters &quot;distro&quot;, &quot;sitedir&quot;, and &quot;debug_mode&quot;. Initializes CLI client and returns a status object.</p>
<p>The &quot;distro&quot; string should use hyphens instead of double-colons, i.e. &quot;Foo-Bar&quot; instead of &quot;Foo::Bar&quot;.</p> <h3>normalize_filespec</h3>
<p>Given a filename (path) which might be relative or absolute, return an absolute version. If the path was relative, it will be anchored to the home directory of the user we are running as.</p> <h3>init_ua</h3>
<p>Initialize the LWP::UserAgent singleton object.</p> <h3>cookie_jar</h3>
<p>Return the cookie_jar associated with our user agent.</p> <h3>send_req</h3>
<p>Send a request to the server, get the response, convert it from JSON, and return it to caller. Die on unexpected errors.</p>

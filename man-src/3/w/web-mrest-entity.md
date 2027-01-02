---
title: "Web::MREST::Entity(3)"
name: "web-mrest-entity"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-entity/"
description: "Web::MREST::Entity – Methods for dealing with request, response entities"
---

<p>Web::MREST::Entity – Methods for dealing with request, response entities</p> <h2>SYNOPSIS</h2>
<pre><code>Methods for dealing with request, response entities</code></pre><h2>METHODS</h2> <h3>get_acceptable_content_type_handler</h3>
<p>The method to use to process the request entity (i.e, the &quot;acceptable content type handler&quot;) is set in content_types_accepted. Web::Machine only calls the method on PUT requests and those POST requests for which post_is_create is true. On POST requests where post_is_create is false, we have to call it ourselves, and for that we need a way to get to it.</p> <h3>content_types_provided</h3>
<p>Web::Machine calls this routine to determine how to generate the response body GET requests. (It is not called for PUT, POST, or DELETE requests.)</p>
<p>The return value has the following format:</p>

<pre>    [
        { 'text/html' =&gt; 'method_for_html' },
        { 'application/json' =&gt; 'method_for_json' },
        { 'other/mime' =&gt; 'method_for_other_mime' },
    ]
</pre>
<p>As you can see, this is a list of tuples. The key is a media type and the value is the name of a method. The first tuple is taken as the default.</p> <h3>mrest_generate_response_html</h3>
<p>Normally, clients will communicate with the server via '_render_response_json', but humans need HTML. This method takes the server's JSON response and wraps it up in a nice package. The return value from this method becomes the response entity.</p> <h3>content_types_accepted</h3>
<p>Web::Machine calls this routine to determine how to handle the request body (e.g. in PUT requests).</p> <h3>mrest_process_request_json</h3>
<p>PUT and POST requests may contain a request body. This is the &quot;handler function&quot; where we process those requests.</p>
<p>We associate this function with 'application/json' via &quot;content_types_accepted&quot;.</p> <h3>mrest_process_request</h3>
<p>Used to call the request handler manually in cases when Web::Machine does not call it for us.</p> <h3>mrest_generate_response_json</h3>
<p>First, run pass 2 of the resource handler, which is expected to return an App::CELL::Status object. Second, push that object onto the context. Third, convert that object into JSON and push the JSON onto the context, too. Return the JSON representation of the App::CELL::Status object - this becomes the HTTP response entity.</p> <h3>mrest_generate_response</h3>
<p>This should somehow get the response handler and run it.</p>

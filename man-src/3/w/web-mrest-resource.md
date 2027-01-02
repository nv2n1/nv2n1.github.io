---
title: "Web::MREST::Resource(3)"
name: "web-mrest-resource"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-resource/"
description: "App::MREST::Resource – HTTP request/response cycle"
---

<p>App::MREST::Resource – HTTP request/response cycle</p> <h2>SYNOPSIS</h2>
<p>In "YourApp/Resource.pm":</p><pre><code>    use parent 'Web::MREST::Resource';</code></pre><p>In PSGI file:</p><pre><code>    use Web::Machine;
    Web::Machine-&gt;new(
        resource =&gt; 'App::YourApp::Resource',
    )-&gt;to_app;</code></pre><p>It is important to understand that the Web::Machine object created is actually blessed into "YourApp::Resource". The line of inheritance is:</p><pre><code>    YourApp::Resource 
        -&gt; Web::MREST::Resource 
            -&gt; Web::Machine::Resource
                -&gt; Plack::Component</code></pre><h2>DESCRIPTION</h2>
<p>Your application should not call any of the routines in this module directly. They are called by Web::Machine during the course of request processing. What your application can do is provide its own versions of selected routines.</p> <h2>METHODS</h2> <h3>Context methods</h3>
<p>Methods for manipulating the context, a hash where we accumulate information about the request.</p>
<p><i>context</i></p>
<p>Constructor/accessor</p>
<p><i>push_onto_context</i></p>
<p>Takes a hashref and &quot;pushes&quot; it onto &quot;$self-&gt;{'context'}&quot; for use later on in the course of processing the request.</p> <h3>Status declaration methods</h3>
<p>Although Web::Machine takes care of setting the HTTP response status code, but when we have to override Web::Machine's value we have this &quot;MREST declared status&quot; mechanism, which places a &quot;declared_status&quot; property in the context. During finalization, the HTTP status code placed in this property overrides the one Web::Machine came up with.</p>
<p><i>mrest_declare_status</i></p>
<p>This method takes either a ready-made App::CELL::Status object or, alternatively, a PARAMHASH. In the former case, an HTTP status code can be &quot;forced&quot; on the response by including a &quot;http_code&quot; property in the object. In the latter case, the following keys are recognized (and all of them are optional):</p>
<dl> 
<dt>level</dt> 
<dd>App::CELL::Status level, can be any of the strings accepted by that module. Defaults to 'ERR'.</dd> 
<dt>code</dt> 
<dd>The HTTP status code to be applied to the response. Include this only if you need to override the code set by Web::Machine.</dd> 
<dt>explanation</dt> 
<dd>Text explaining the status - use this to comply with RFC2616. Defaults to '&lt;NONE&gt;'.</dd> 
<dt>permanent</dt> 
<dd>Boolean value for error statuses, specifies whether or not the error is permanent - use this to comply with RFC2616. Defaults to true.</dd>
</dl>
<p><i>mrest_declared_status_code</i></p>
<p>Accessor method, gets just the HTTP status code (might be undef); and allows setting the HTTP status code, as well, by providing an argument.</p>
<p><i>mrest_declared_status_explanation</i></p>
<p>Accessor method, gets just the explanation (might be undef). Does not allow changing the explanation - for this, nullify the declared status and declare a new one.</p> <h3>status_declared</h3>
<p>Boolean method - checks context for presence of 'declared_status' property. If it is present, the value of that property is returned, just as if we had done &quot;$self-&gt;context-&gt;{'declared_status'}&quot;. Otherwise, undef (false) is returned.</p> <h3>declared_status</h3>
<p>Synonym for &quot;status_declared&quot;</p> <h3>nullify_declared_status</h3>
<p>This method nullifies any declared status that might be pending.</p> <h3>FSM Part One</h3>
<p>The following methods override methods defined by Web::Machine::Resource. They correspond to what the Web::MREST calls &quot;Part One&quot; of the FSM. To muffle debug-level log messages from this part of the FSM, set $muffle{1} = 1 (above).</p>
<p><i>service_available (B13)</i></p>
<p>This is the first method called on every incoming request.</p>
<p><i>mrest_service_available</i></p>
<p>Hook. If you overlay this and intend to return false, you should call &quot;$self-&gt;mrest_declare_status&quot; !!</p>
<p><i>known_methods (B12)</i></p>
<p>Returns the value of &quot;MREST_SUPPORTED_HTTP_METHODS&quot; site parameter</p>
<p><i>uri_too_long (B11)</i></p>
<p>Is the URI too long?</p>
<p><i>allowed_methods (B10)</i></p>
<p>Determines which HTTP methods we recognize for this resource. We return these methods in an array. If the requested method is not included in the array, Web::Machine will return the appropriate HTTP error code.</p>
<p>RFC2616 on 405: &quot;The response MUST include an Allow header containing a list of valid methods for the requested resource.&quot; -&gt; this is handled by Web::Machine, but be aware that if the methods arrayref returned by allowed_methods does not include the current request method, allow_methods gets called again.</p>
<p><i>malformed_request (B9)</i></p>
<p>A true return value from this method aborts the FSM and triggers a &quot;400 Bad Request&quot; response status.</p>
<p><i>mrest_malformed_request</i></p>
<p>Hook</p>
<p><i>is_authorized (B8)</i></p>
<p>Authentication method - should be implemented in the application.</p>
<p><i>forbidden (B7)</i></p>
<p>Authorization method - should be implemented in the application.</p>
<p><i>valid_content_headers (B6)</i></p>
<p>Receives a Hash::MultiValue object containing all the &quot;Content-*&quot; headers in the request. Checks these against &lt;&lt; $site-&gt;MREST_VALID_CONTENT_HEADERS &gt;&gt;, returns false if the check fails, true if it passes.</p>
<p><i>known_content_type (B5)</i></p>
<p>The assumption for &quot;PUT&quot; and &quot;POST&quot; requests is that they might have an accompanying request entity, the type of which should be declared via a &quot;Content-Type&quot; header. If the content type is not recognized by the application, return false from this method to trigger a &quot;415 Unsupported Media Type&quot; response.</p>
<p>The basic content-types (major portions only) accepted by the application should be listed in &quot;$site-&gt;MREST_SUPPORTED_CONTENT_TYPES&quot;. Override this method if that's not good by you.</p>
<p><i>valid_entity_length (B4)</i></p>
<p>Called by Web::Machine with one argument: the length of the request body. Return true or false.</p>
<p><i>charsets_provided</i></p>
<p>This method causes Web::Machine to encode the response body (if any) in UTF-8.</p> <h3>FSM Part Two (Content Negotiation)</h3>
<p>See Web::MREST::Entity.</p> <h3>FSM Part Three (Resource Existence)</h3> <h3>resource_exists (G7)</h3>
<p>The initial check for resource existence is the URI-to-resource mapping, which has already taken place in &quot;allowed_methods&quot;. Having made it to here, we know that was successful.</p>
<p>So, what we do here is call the handler function, which is expected to return an App::CELL::Status object. How this status is interpreted is left up to the application: we pass the status object to the &quot;mrest_resource_exists&quot; method, which should return either true or false.</p>
<p>For GET and POST, failure means 404 by default, but can be overrided by calling &quot;mrest_declare_status&quot; from within &quot;mrest_resource_exists&quot;.</p>
<p>For PUT, success means this is an update operation and failure means insert.</p>
<p>For DELETE, failure means &quot;202 Accepted&quot; - i.e. a request to delete a resource that doesn't exist is accepted, but nothing actually happens.</p> <h3>allow_missing_post</h3>
<p>If the application wishes to allow POST to a non-existent resource, this method will need to be overrided.</p> <h3>post_is_create</h3> <h3>mrest_post_is_create</h3>
<p>Looks for a 'post_is_create' property in the context and returns 1 or 0, as appropriate.</p> <h3>create_path</h3> <h3>mrest_create_path</h3>
<p>This should always return _something_ (never undef)</p> <h3>create_path_after_handler</h3>
<p>This is set to true so we can set &quot;$self-&gt;context-&gt;{'create_path'}&quot; in the handler.</p> <h3>process_post</h3>
<p>This is where we construct responses to POST requests that do not create a new resource. Since we expect our resource handlers to &quot;do the needful&quot;, all we need to do is call the resource handler for pass two.</p>
<p>The return value should be a Web::Machine/HTTP status code like, e.g., \200 - this ensures that Web::Machine does not attempt to encode the response body, as in our case this would introduce a double- encoding bug.</p> <h3>delete_resource</h3>
<p>This method is called on DELETE requests and is supposed to tell Web::Machine whether or not the DELETE operation was enacted. In our case, we call the resource handler (pass two).</p> <h3>finish_request</h3>
<p>This overrides the Web::Machine method of the same name, and is called just before the final response is constructed and sent. We use it for adding certain headers in every response.</p>

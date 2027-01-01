---
title: "Perlbal::Manual::Hooks(3)"
name: "perlbal-manual-hooks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-hooks/"
description: "Perlbal::Manual::Hooks – How Perlbal's hooks work"
---

<p>Perlbal::Manual::Hooks – How Perlbal's hooks work</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>Basically, a hook is a bit of code that is run at certain stages in the requests that Perlbal handles.There are all kinds of hooks available and they all do different things. Some are only applicable to some of the roles and others are applicable only to certain classes. Each hook is described in detail below, but first a description of the basics of a hook.</p>
<p>In general, you define a hook by calling the &quot;register_hook&quot; method on a Perlbal::Service object. You specify what hook you are interested in and provide a reference to a subroutine that will be called with the parameters particular to that hook.</p>
<p>There are three types of hooks:</p> <h3>Global hooks</h3>
<p>These are hooks that are defined on a global scale. They are set like so:</p>

<pre>    Perlbal::register_global_hook('foo', sub { return 0; });
</pre>
<p>That would define a global hook named foo that would return 0 when it's called. (Return codes from hooks will be explained below)</p>
<p>Global hooks are useful to define management commands. See &quot;manage_command&quot; under Perlbal::Manual::Plugins for more information.</p> <h3>Service handler hooks</h3>
<p>A handler hook is attached to a particular service. These hooks are called one at a time until one hook returns 1. At that point, no further hooks are called. For example:</p>

<pre>    $service-&gt;register_hook('bar', sub {
        # do something
        return 1;
    });
</pre>
<p>When this hook runs, it would return 1, signalling to Perlbal that it had done what it needed to do and that Perlbal shouldn't call any further hooks. You can use this type of hook to create sets of plugins that all handle different types of requests, and when one hook had handled a request it wouldn't continue telling other hooks about the request.</p>
<p><i>backend_client_assigned</i></p>
<p>Happens right after a backend is assigned to a client, but before we've talked to the backend and asked it to do something. If you return a true value, the process is stopped and you will manually have to send the client's request to the backend, etc.</p>
<p>Called in Perlbal::BackendHTTP.</p>
<p>Available in role &quot;reverse_proxy&quot;.</p>
<p><i>backend_readable_verify</i></p>
<p>When the backend is about to start sending the response.</p>
<p>Called in Perlbal::BackendHTTP.</p>
<p>Available in all roles.</p>
<p><i>backend_response_received</i></p>
<p>Called as soon as response headers are read from the backend. If you return a true value, will stop all handling at that point.</p>
<p>Called in Perlbal::BackendHTTP.</p>
<p>Available in all roles.</p>
<p><i>backend_write_verify</i></p>
<p>When the backend is ready to receive the request.</p>
<p>Called in Perlbal::BackendHTTP.</p>
<p>Available in all roles.</p>
<p><i>concat_get_poststat_file_missing</i></p>
<p>Called when a missing file was requested in a request for multiple files concatenated, right before sending the 404 response. Return a true value to overtake the connection.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p>See also &quot;concat_get_poststat_pre_send&quot;, &quot;static_get_poststat_file_missing&quot; and &quot;static_get_poststat_pre_send&quot;.</p>
<p><i>concat_get_poststat_pre_send</i></p>
<p>Called when the resulting file of a request for multiple files concatenated is about to be sent, right before the 200 response code is added as a header. Return a true value to overtake the connection.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p>See also &quot;concat_get_poststat_file_missing&quot;, &quot;static_get_poststat_file_missing&quot; and &quot;static_get_poststat_pre_send&quot;.</p>
<p><i>handle_put</i></p>
<p>Called when handling a PUT request.</p>
<p>Called in Perlbal::ClientHTTP.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>make_high_priority</i></p>
<p>Called when a request is received and right before we're about to determine if this request is high priority or not. Return a true value to make the request high priority; false to leave it alone. Note that this is only called when the request isn't already high priority due to cookie priority scheduling, which is done inside Perlbal::Service.</p>
<p>Called in Perlbal::ClientProxy.</p>
<p>Available in all roles.</p>
<p><i>make_low_priority</i></p>
<p>Called when a request is received and right before we're about to determine if this request is high priority or not. Return a true value to make the request low priority; false to leave it alone.</p>
<p>Called in Perlbal::ClientProxy.</p>
<p>Available in all roles.</p>
<p><i>modify_response_headers</i></p>
<p>Called when we've set all the headers, and are about to serve a file. You can change or add response headers at this point, or cancel the process by returning a true value. You will have to send the response to the client yourself if you do this.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>proxy_read_request</i></p>
<p>Called on the request before we send the request to a backend.</p>
<p>Called in Perlbal::ClientProxy.</p>
<p>Available in all roles.</p>
<p><i>put_writeout</i></p>
<p>Called when there is some put data to write out.</p>
<p>Called in Perlbal::ClientHTTP.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>reproxy_fh_finished</i></p>
<p>Called when a reproxy file has completed and is about to close the file handle. You can cancel the process by returning a true value (in which case you will have to close the reproxy_fh yourself).</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>reproxy_response_received</i></p>
<p>Called as soon as response headers are read from a reproxied backend. If you return a true value, will stop all handling at that point.</p>
<p>Called in Perlbal::ClientProxy.</p>
<p>Available in role &quot;reverse_proxy&quot;.</p>
<p><i>return_to_base</i></p>
<p>Called when a request has been finished, and control of the Client* object is about to be transferred back to ownership by a service selector. Return a true value if the perlbal core action in this situation should be bypassed.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in all roles.</p>
<p><i>start_file_reproxy</i></p>
<p>Called when we've been told to reproxy a file. If you return a true value, Perlbal will not perform any operations on the file and will simply return. You can also change the file in the scalar ref passed as the second parameter.</p>
<p>Called in Perlbal::ClientProxy; receives $filename_ref, a reference to the filename.</p>
<p>Available in role &quot;reverse_proxy&quot;.</p>
<p><i>start_http_request</i></p>
<p>A generic hook that works for both webserver and proxy modes, run after either the specific &quot;start_proxy_request&quot; or &quot;start_web_request&quot; hooks below. Like those, you return true from this hook to takeover the connection.</p>
<p>Called in Perlbal::ClientProxy and Perlbal::ClientHTTP.</p>
<p>Available in roles &quot;reverse_proxy&quot; and &quot;web_server&quot;.</p>
<p><i>start_proxy_request</i></p>
<p>Called as soon as we've read in headers from a user but right before we've requested a backend connection. If a true value is returned, Perlbal will not request a backend.</p>
<p>Called in Perlbal::ClientProxy.</p>
<p>Available in role &quot;reverse_proxy&quot;.</p>
<p><i>start_send_file</i></p>
<p>Called when we've opened a file and are about to start sending it to the user using sendfile. Return a true value to cancel the default sending.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>start_serve_request</i></p>
<p>Called when we're about to serve a local file, before we've done any work. You can change the file served by modifying $uri_ref, or cancel the process by returning a true value.</p>
<p>Called in Perlbal::ClientHTTPBase; receives $uri_ref, a reference to the URI.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>start_web_request</i></p>
<p>When a service has gotten headers and is about to serve it. Return a true value to cancel the default handling of web requests.</p>
<p>Called in Perlbal::ClientHTTP.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p><i>static_get_poststat_file_missing</i></p>
<p>Called when a missing static single file was requested, right before sending the 404 response. Return a true value to overtake the connection.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p>See also &quot;concat_get_poststat_file_missing&quot;, &quot;concat_get_poststat_pre_send&quot; and &quot;static_get_poststat_pre_send&quot;.</p>
<p><i>static_get_poststat_pre_send</i></p>
<p>Called when a static single file is about to be sent, right before the 200 response code is added as a header. Return a true value to overtake the connection.</p>
<p>Called in Perlbal::ClientHTTPBase.</p>
<p>Available in role &quot;web_server&quot;.</p>
<p>See also &quot;concat_get_poststat_file_missing&quot;, &quot;concat_get_poststat_pre_send&quot; and &quot;static_get_poststat_file_missing&quot;.</p> <h3>Service general hooks</h3>
<p>These hooks are defined the same way as above, but general hooks are all run. The return code is ignored. This can be useful for putting in code that records statistics about an action or something to that effect.</p>
<p><i>end_proxy_request</i></p>
<p>This hook is called when the Perlbal::ClientProxy object is being closed.</p>
<p>Available in role &quot;reverse_proxy&quot;.</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Internals, Perlbal::Manual::Plugins.</p>

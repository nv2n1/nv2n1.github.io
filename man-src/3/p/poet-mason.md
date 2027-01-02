---
title: "Poet::Mason(3)"
name: "poet-mason"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-mason/"
description: "Poet::Mason – Mason settings and enhancements for Poet"
---

<p>Poet::Mason -- Mason settings and enhancements for Poet</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a conf file...
    mason:
      plugins:
        - Cache
        - TidyObjectFiles
        - +My::Mason::Plugin
      static_source: 1
      static_source_touch_file: ${root}/data/purge.dat
    # Get the main Mason instance
    my $mason = Poet::Mason-&gt;instance();
    # Create a new Mason object
    my $mason = Poet::Mason-&gt;new(...);</code></pre><h2>DESCRIPTION</h2>
<p>This is a Poet-specific Mason subclass. It sets up sane default settings, maintains a main Mason instance for handling web requests, and adds Poet-specific methods to $m (the Mason request object).</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>get_options</dt> 
<dd>Returns a hash of Mason options by combining default settings and configuration.</dd> 
<dt>instance</dt> 
<dd>Returns the main Mason instance used for web requests, which is created with options from get_options.</dd> 
<dt>new</dt> 
<dd>Returns a new main Mason object, using options from get_options. Unless you specifically need a new object, you probably want to call instance.</dd>
</dl> <h2>DEFAULT SETTINGS</h2>
<ul> <li>&quot;comp_root&quot; is set to $poet-&gt;comps_dir, by default the &quot;comps&quot; subdirectory under the environment root.</li> <li>&quot;data_dir&quot; is set to $poet-&gt;data_dir, by default the &quot;data&quot; subdirectory under the environment root.</li> <li>&quot;plugins&quot; is set to include Cache, HTMLFilters and RouterSimple.</li> <li>&quot;cache_root_class&quot; (a parameter of the &quot;Cache&quot; plugin) is set to &quot;MyApp::Cache&quot; if it exists (replacing &quot;MyApp&quot; with your app name), otherwise &quot;Poet::Cache&quot;.</li>
</ul> <h2>CONFIGURATION</h2>
<p>The Poet configuration entry 'mason', if any, will be treated as a hash of options that supplements and/or overrides the defaults above. If the hash contains 'extra_plugins', these will be added to the default plugins. e.g.</p>

<pre>    mason:
      static_source: 1
      static_source_touch_file: ${root}/data/purge.dat
      extra_plugins:
         - AnotherFavoritePlugin
</pre> <h2>QUICK VARS AND UTILITIES</h2>
<p>Poet inserts the following line at the top of of every compiled Mason component:</p>

<pre>    use Poet qw($conf $poet :web);
</pre>
<p>which means that $conf, $poet, and web utilities are available from every component.</p> <h2>NEW REQUEST METHODS</h2>
<p>Under Poet these additional web-related methods are available in the Mason request object, accessible in components via $m or elsewhere via &quot;Mason::Request-&gt;current_request&quot;.</p>
<dl> 
<dt>req ()</dt> 
<dd>A reference to the Plack::Request object. e.g.  <pre>    my $user_agent = $m-&gt;req-&gt;headers-&gt;header('User-Agent');
    </pre> </dd> 
<dt>res ()</dt> 
<dd>A reference to the Plack::Response object. e.g.  <pre>    $m-&gt;res-&gt;content_type('text/plain');
    </pre> </dd> 
<dt>abort (status)</dt> 
 
<dt>clear_and_abort (status)</dt> 
<dd>These methods are overridden to set the response status before aborting, if <i>status</i> is provided. e.g. to send back a FORBIDDEN result:  <pre>    $m-&gt;clear_and_abort(403);
    </pre> <p>This is equivalent to</p>  <pre>    $m-&gt;res-&gt;status(403);
    $m-&gt;clear_and_abort();
    </pre> <p>If a status is not provided, the methods work just as before.</p> </dd> 
<dt>redirect (url[, status])</dt> 
<dd>Sets headers and status for redirect, then clears the Mason buffer and aborts the request. e.g.  <pre>    $m-&gt;redirect(&quot;http://somesite.com&quot;, 302);
    </pre> <p>is equivalent to</p>  <pre>    $m-&gt;res-&gt;redirect(&quot;http://somesite.com&quot;, 302);
    $m-&gt;clear_and_abort();
    </pre> </dd> 
<dt>not_found ()</dt> 
<dd>Sets the status to 404, then clears the Mason buffer and aborts the request. e.g.  <pre>    $m-&gt;not_found();
    </pre> <p>is equivalent to</p>  <pre>    $m-&gt;clear_and_abort(404);
    </pre> </dd> 
<dt>session</dt> 
<dd>A shortcut for &quot;$m-&gt;req-&gt;session&quot;, the Plack session. This is simply a persistent hash that you can read from and write to. It is tied to the user's browser session via cookies and stored in a file cache in the data directory (by default).  <pre>    my $value = $m-&gt;session-&gt;{key};
    $m-&gt;session-&gt;{key} = { some_complex =&gt; ['value'] };
    </pre> </dd> 
<dt>send_json ($data)</dt> 
<dd>Output the JSON-encoded <i></i><i>$data</i><i></i>, set the content type to &quot;application/json&quot;, and abort. e.g.  <pre>    method handle {
        my $data;
        # compute data somehow
        $m-&gt;send_json($data);
    }
    </pre> <p>&quot;send_json&quot; is a shortcut for</p>  <pre>    $m-&gt;clear_buffer;
    $m-&gt;print(JSON::XS::encode_json($data));
    $m-&gt;res-&gt;content_type(&quot;application/json&quot;);
    $m-&gt;abort();
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

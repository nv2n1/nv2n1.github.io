---
title: "Dancer::Response(3)"
name: "dancer-response"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-response/"
description: "Dancer::Response – Response object for Dancer"
---

<p>Dancer::Response – Response object for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    # create a new response object
    Dancer::Response-&gt;new(
        status =&gt; 200,
        content =&gt; 'this is my content'
    );
    Dancer::SharedData-&gt;response-&gt;status; # 200
    # fetch current response object
    my $response = Dancer::SharedData-&gt;response;
    # fetch the current status
    $response-&gt;status; # 200
    # change the status
    $response-&gt;status(500);</code></pre><h2>PUBLIC API</h2> <h3>new</h3>
<pre>    Dancer::Response-&gt;new(
        status  =&gt; 200,
        content =&gt; 'my content',
        headers =&gt; ['X-Foo' =&gt; 'foo-value', 'X-Bar' =&gt; 'bar-value'],
    );
</pre>
<p>create and return a new Dancer::Response object</p> <h3>current</h3>
<pre>    my $response = Dancer::SharedData-&gt;response-&gt;current();
</pre>
<p>return the current Dancer::Response object, and reset the object</p> <h3>exists</h3>
<pre>    if ($response-&gt;exists) {
        ...
    }
</pre>
<p>test if the Dancer::Response object exists</p> <h3>content</h3>
<pre>    # get the content
    my $content = $response-&gt;content;
    my $content = Dancer::SharedData-&gt;response-&gt;content;
    # set the content
    $response-&gt;content('my new content');
    Dancer::SharedData-&gt;response-&gt;content('my new content');
</pre>
<p>set or get the content of the current response object</p> <h3>status</h3>
<pre>    # get the status
    my $status = $response-&gt;status;
    my $status = Dancer::SharedData-&gt;response-&gt;status;
    # set the status
    $response-&gt;status(201);
    Dancer::SharedData-&gt;response-&gt;status(201);
</pre>
<p>Set or get the status of the current response object. The default status is 200.</p> <h3>content_type</h3>
<pre>    # get the status
    my $ct = $response-&gt;content_type;
    my $ct = Dancer::SharedData-&gt;response-&gt;content_type;
    # set the status
    $response-&gt;content_type('application/json');
    Dancer::SharedData-&gt;response-&gt;content_type('application/json');
</pre>
<p>Set or get the status of the current response object.</p> <h3>pass</h3>
<pre>    $response-&gt;pass;
    Dancer::SharedData-&gt;response-&gt;pass;
</pre>
<p>Set the pass value to one for this response.</p> <h3>has_passed</h3>
<pre>    if ($response-&gt;has_passed) {
        ...
    }
    if (Dancer::SharedData-&gt;response-&gt;has_passed) {
        ...
    }
</pre>
<p>Test if the pass value is set to true.</p> <h3>halt($content)</h3>
<pre>    Dancer::SharedData-&gt;response-&gt;halt();
    $response-&gt;halt;
</pre>
<p>Stops the processing of the current request. See &quot;halt&quot; in Dancer.</p> <h3>halted</h3>
<pre>    if (Dancer::SharedData-&gt;response-&gt;halted) {
       ...
    }
    if ($response-&gt;halted) {
        ...
    }
</pre>
<p>This flag will be true if the current response has been halted.</p> <h3>header</h3>
<pre>    # set the header
    $response-&gt;header('X-Foo' =&gt; 'bar');
    Dancer::SharedData-&gt;response-&gt;header('X-Foo' =&gt; 'bar');
    # get the header
    my $header = $response-&gt;header('X-Foo');
    my $header = Dancer::SharedData-&gt;response-&gt;header('X-Foo');
</pre>
<p>Get or set the value of a header.</p> <h3>headers</h3>
<pre>    $response-&gt;headers('X-Foo' =&gt; 'fff', 'X-Bar' =&gt; 'bbb');
    Dancer::SharedData-&gt;response-&gt;headers('X-Foo' =&gt; 'fff', 'X-Bar' =&gt; 'bbb');
</pre>
<p>Return the list of headers for the current response.</p> <h3>headers_to_array</h3>
<pre>    my $headers_psgi = $response-&gt;headers_to_array();
    my $headers_psgi = Dancer::SharedData-&gt;response-&gt;headers_to_array();
</pre>
<p>This method is called before returning a PSGI response. It transforms the list of headers to an array reference.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

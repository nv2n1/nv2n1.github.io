---
title: "Dancer2::Core::Response::Delayed(3)"
name: "dancer2-core-response-delayed"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-response-delayed/"
description: "Dancer2::Core::Response::Delayed – Delayed responses"
---

<p>Dancer2::Core::Response::Delayed – Delayed responses</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    my $response = Dancer2::Core::Response::Delayed-&gt;new(
        request   =&gt; Dancer2::Core::Request-&gt;new(...),
        response  =&gt; Dancer2::Core::Response-&gt;new(...),
        cb        =&gt; sub {...},
        # optional error handling
        error_cb  =&gt; sub {
            my ($error) = @_;
            ...
        },
    );
    # or in an app
    get '/' =&gt; sub {
        # delayed response:
        delayed {
            # streaming content
            content "data";
            content "more data";
            # close user connection
            done;
        } on_error =&gt; sub {
            my ($error) = @_;
            warning 'Failed to stream to user: ' . request-&gt;remote_address;
        };
    };</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a delayed (asynchronous) response for Dancer2. It can be used via the &quot;delayed&quot; keyword.</p>
<p>It keeps references to a request and a response in order to avoid keeping a reference to the application.</p> <h2>ATTRIBUTES</h2> <h3>request</h3>
<p>Contains a request the delayed response uses.</p>
<p>In the context of a web request, this will be the request that existed when the delayed response has been created.</p> <h3>response</h3>
<p>Contains a response the delayed response uses.</p>
<p>In the context of a web request, this will be the response that existed when the delayed response has been created.</p> <h3>cb</h3>
<p>The code that will be run asynchronously.</p> <h3>error_cb</h3>
<p>A callback for handling errors. This callback receives the error as its first (and currently only) parameter.</p> <h2>METHODS</h2> <h3>is_halted</h3>
<p>A method indicating whether the response has halted.</p>
<p>This is useless in the context of an asynchronous request so it simply returns no.</p>
<p>This method is likely going away.</p> <h3>has_passed</h3>
<p>A method indicating whether the response asked to skip the current response.</p>
<p>This is useless in the context of an asynchronous request so it simply returns no.</p>
<p>This method is likely going away.</p> <h3>to_psgi</h3>
<p>Create a PSGI response. The way it works is by returning a proper PSGI response subroutine which localizes the request and response (in case the callback wants to edit them without a reference to them), and then calls the callback.</p>
<p>Finally, when the callback is done, it asks the response (whether it was changed or not) to create its own PSGI response (calling &quot;to_psgi&quot;) and sends that to the callback it receives as a delayed response.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

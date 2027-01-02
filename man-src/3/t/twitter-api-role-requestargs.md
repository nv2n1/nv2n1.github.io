---
title: "Twitter::API::Role::RequestArgs(3)"
name: "twitter-api-role-requestargs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-twitter-api-role-requestargs/"
description: "Twitter::API::Role::RequestArgs – API request method helpers"
---

<p>Twitter::API::Role::RequestArgs – API request method helpers</p> <h2>VERSION</h2>
<p>version 1.0006</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApiMethods;
    use Moo::Role;
    sub timeline {
        shift-&gt;request_with_id(get =&gt; 'statuses/user_timeline, @_);
    }</code></pre><p>Then, in your application code:</p><pre><code>    use Twitter::API;
    my $client = Twitter::API-&gt;new_with_traits(
        traits =&gt; '+MyApiMethods',
        %othe_new_options,
    );
    my $statuses = $client-&gt;timeline('semifor');
    # equivalent to:
    my $statuses = $client-&gt;get('statuses/user_timeline', {
        screen_name =&gt; 'semifor',
    });</code></pre><h2>DESCRIPTION</h2>
<p>Helper methods for implementers of custom traits for creating concise Twitter API methods. Used in Twitter::API::Trait::ApiMethods.</p> <h2>METHODS</h2> <h3>request_with_id</h3>
<p>Transforms an argument list with a required &quot;screen_name&quot; or &quot;user_id&quot;, optionally passed as a leading, positional argument, a hashref argument.</p>
<p>If a hashref follows the optional plain scalar, the user_id or screen_name is added to it. Otherwise a new hashref is created and inserted into @_.</p>
<p>If the optional plain scalar argument is missing, and there is hashref of arguments, or if the hashref does not contain the key &quot;screen_name&quot; or &quot;user_id&quot;, request_with_id croaks.</p>
<p>Examples:</p>

<pre>    $self-&gt;request_with_id(get =&gt; 'some/endpoint', 'foo');
    # is transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', { screen_name =&gt; 'foo' });
    $self-&gt;request_with_id(get =&gt; 'some/endpoint', 8575429);
    # is transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', { user_id =&gt; 8675429 });
    $self-&gt;request_with_id(get =&gt; 'some/endpoint', {
        screen_name =&gt; 'semifor',
    });
    # is transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', { screen_name =&gt; 'semifor' });
    $self-&gt;request_with_id(get =&gt; 'some/endpoint', {
        foo =&gt; 'bar',
    }); ### croaks ###
</pre> <h3>request_with_pos_args</h3>
<p>Transforms a list of required arguments, optionally provided positionally in a determined order, into a hashref of named arguments. If a hashref follows the positional arguments, the named arguments are added to it. Otherwise, a new hashref in inserted into @_.</p>
<p>Zero or more of the required arguments may be provided positionally, as long as the appear in the specified order. I any of the required arguments are not provided positionally, they must be provided in the hashref or request_with_pos_args croaks.</p>
<p>The positional name &quot;:ID&quot; is treated specially. It is transformed to &quot;user_id&quot; if the value it represents contains only digits. Otherwise, it is transformed to &quot;screen_name&quot;.</p>
<p>Examples:</p>

<pre>    $self-&gt;request_with_pos_args(
        [ 'id', 'name' ], get =&gt; 'some/endpoint',
        '007', 'Bond'
    );
    # is transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', {
        id   =&gt; '007',
        name =&gt; 'Bond',
    });
    $self-&gt;request_with_pos_args(
        [ 'id', 'name' ], get =&gt; 'some/endpoint',
        '007', { name =&gt; 'Bond' }
    );
    # is also transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', {
        id   =&gt; '007',
        name =&gt; 'Bond',
    });
    $self-&gt;request_with_pos_args(
        [ ':ID', 'status' ], get =&gt; 'some/endpoint',
        'alice', 'down the rabbit hole'
    );
    # is transformed to:
    $self-&gt;request(get =&gt; 'some/endpoint', {
        sreen_name =&gt; 'alice',
        status     =&gt; 'down the rabbit hole',
    });
</pre> <h3>normalize_pos_args</h3>
<p>Helper method for &quot;request_with_pos_args&quot;. Takes the same arguments described in &quot;request_with_pos_args&quot; above, and returns a list of arguments ready for a call to &quot;request&quot;.</p>
<p>Individual methods in Twitter::API::Trait::ApiMethods use &quot;normalize_pos_args&quot; if they need to do further processing on the args hashref before calling &quot;request&quot;.</p> <h3>flatten_list_args([ $key | \@keys ], \%args)</h3>
<p>Some Twitter API arguments take a list of values as a string of comma separated items. To allow callers to pass an array reference of items instead, this method is used to flatten array references to strings. The key or keys identify which values to flatten in the &quot;\%args&quot; hash reference, if they exist.</p> <h2>AUTHOR</h2>
<p>Marc Mims &lt;marc@questright.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2021 by Marc Mims.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

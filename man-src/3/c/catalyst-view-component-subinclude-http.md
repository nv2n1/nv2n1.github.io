---
title: "Catalyst::View::Component::SubInclude::HTTP(3)"
name: "catalyst-view-component-subinclude-http"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-component-subinclude-http/"
description: "Catalyst::View::Component::SubInclude::HTTP – HTTP plugin for C::V::Component::SubInclude"
---

<p>Catalyst::View::Component::SubInclude::HTTP – HTTP plugin for C::V::Component::SubInclude</p> <h2>SYNOPSIS</h2>
<p>In your view class:</p><pre><code>    package MyApp::View::TT;
    use Moose;
    extends 'Catalyst::View::TT';
    with 'Catalyst::View::Component::SubInclude';
    __PACKAGE__-&gt;config(
        subinclude_plugin =&gt; 'HTTP::GET',
        subinclude =&gt; {
            'HTTP::GET' =&gt; {
                class =&gt; 'HTTP',
                http_method =&gt; 'GET',
                ua_timeout =&gt; '10',
                uri_map =&gt; {
                    '/my/' =&gt; 'http://localhost:5000/',
                },
            },
            'HTTP::POST' =&gt; {
                class =&gt; 'HTTP',
                http_method =&gt; 'POST',
                ua_timeout =&gt; '10',
                uri_map =&gt; {
                    '/foo/' =&gt; 'http://www.foo.com/',
                },
            },
        },
    );</code></pre><p>Then, somewhere in your templates:</p><pre><code>    [% subinclude('/my/widget') %]
    ...
    [% subinclude_using('HTTP::POST', '/foo/path', { foo =&gt; 1 }) %]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::View::Component::SubInclude::HTTP&quot; does HTTP requests (currently using LWP::UserAgent) and uses the responses to render subinclude contents.</p> <h2>CONFIGURATION</h2>
<p>The configuration is passed in the &quot;subinclude&quot; key based on your plugin name which can be arbitrary.</p>
<dl> 
<dt>class</dt> 
<dd>Required just in case your plugin name differs from &quot;HTTP&quot;.</dd> 
<dt>http_method</dt> 
<dd>Accepts &quot;GET&quot; and &quot;POST&quot; as values. The default one is &quot;GET&quot;.</dd> 
<dt>user_agent</dt> 
<dd>This lazily builds a LWP::UserAgent obj, however you can pass a different user agent obj that implements the required API.</dd> 
<dt>ua_timeout</dt> 
<dd>User Agent's timeout config param. Defaults to 10 seconds.</dd> 
<dt>uri_map</dt> 
<dd>This expects a HashRef in order to map paths to different URLs.</dd> 
<dt>base_url</dt> 
<dd>Used only if &quot;uri_map&quot; is &quot;undef&quot; and defaults to &quot;$c-&gt;request-&gt;base&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>&quot;generate_subinclude( $c, $path, $args )&quot;</h3>
<p>Note that $path should be the relative path.</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::Component::SubInclude</p> <h2>AUTHOR</h2>
<p>Wallace Reis &quot;&lt;wreis@cpan.org&gt;&quot;</p> <h2>SPONSORSHIP</h2>
<p>Development sponsored by Ionzero LLC &lt;http://www.ionzero.com/&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2010 Wallace Reis.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

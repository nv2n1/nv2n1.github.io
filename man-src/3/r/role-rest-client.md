---
title: "Role::REST::Client(3)"
name: "role-rest-client"
section: "3"
letter: "r"
url: "/docs/linux/man/3-role-rest-client/"
description: "Role::REST::Client – REST Client Role"
---

<p>Role::REST::Client – REST Client Role</p> <h2>VERSION</h2>
<p>version 0.23</p> <h2>SYNOPSIS</h2>
<pre><code>        {
                package RESTExample;
                use Moose;
                with 'Role::REST::Client';
                sub bar {
                        my ($self) = @_;
                        my $res = $self-&gt;post('/foo/bar/baz', {foo =&gt; 'bar'});
                        my $code = $res-&gt;code;
                        my $data = $res-&gt;data;
                        return $data if $code == 200;
           }
        }
        my $foo = RESTExample-&gt;new(
                server =&gt;      'http://localhost:3000',
                type   =&gt;      'application/json',
                clientattrs =&gt; {timeout =&gt; 5},
        );
        $foo-&gt;bar;
        # controller
        sub foo : Local {
                my ($self, $c) = @_;
                my $res = $c-&gt;model('MyData')-&gt;post('/foo/bar/baz', {foo =&gt; 'bar'});
                my $code = $res-&gt;code;
                my $data = $res-&gt;data;
                ...
        }</code></pre><h2>DESCRIPTION</h2>
<p>This REST Client role makes REST connectivity easy.</p>
<p>Role::REST::Client will handle encoding and decoding when using the HTTP verbs.</p>

<pre>        GET
        HEAD
        PUT
        POST
        DELETE
        OPTIONS
</pre>
<p>Currently Role::REST::Client supports these encodings</p>

<pre>        application/json
        application/x-www-form-urlencoded
        application/xml
        application/yaml
</pre>
<p>x-www-form-urlencoded only works for GET and POST, and only for encoding, not decoding.</p>
<p>Responses which claim to not be serialised data (eg &quot;text/plain&quot;, &quot;application/octet-stream&quot;) will by default not be serialised. When the response is none of these, and it is impossible to determine what encoding is used, the content will be treated as JSON by default.</p> <h2>NAME</h2>
<p>Role::REST::Client - REST Client Role</p> <h2>METHODS</h2> <h3>methods</h3>
<p>Role::REST::Client implements the standard HTTP 1.1 verbs as methods</p>
<p>These methods can NOT have a request body</p>

<pre>        get
        head
</pre>
<p>These methods can take a request body.</p>

<pre>        post
        put
        delete
        options
</pre>
<p>All methods take these parameters</p>

<pre>        url - The REST service
        data - The data structure (hashref, arrayref) to send. The data will be encoded
                according to the value of the I&lt;type&gt; attribute.
        args - hashref with arguments to augment the way the call is handled.
</pre>
<p>args - the optional argument parameter can have these entries</p>

<pre>        deserializer - if you KNOW that the content-type of the response is incorrect,
        you can supply the correct content type, like
        my $res = $self-&gt;post('/foo/bar/baz', {foo =&gt; 'bar'}, {deserializer =&gt; 'application/yaml'});
        Alternatively, if you KNOW that the response is not serial data, you can
        disable deserialization by setting this to undef.
        preserve_headers - set this to true if you want to keep the headers between calls
</pre>
<p>All methods return a response object dictated by _rest_response_class. Set to Role::REST::Client::Response by default.</p> <h2>ATTRIBUTES</h2> <h3>user_agent</h3>
<pre>  sub _build_user_agent { HTTP::Thin-&gt;new }
</pre>
<p>A User Agent object which has a &quot;-&gt;request&quot; method suitably compatible with HTTP::Tiny. It should accept arguments like this: &quot;$ua-&gt;request($method, $uri, $opts)&quot;, and needs to return a hashref as HTTP::Tiny does, or an HTTP::Response object. To set your own default, use a &quot;_build_user_agent&quot; method.</p> <h3>server</h3>
<p>URL of the REST server.</p>
<p>e.g. 'http://localhost:3000'</p> <h3>type</h3>
<p>MIME Content-Type header,</p>
<p>e.g. application/json</p> <h3>persistent_headers</h3>
<pre>  $self-&gt;set_persistent_header('Header' =&gt; 'foo', ... );
  $self-&gt;get_persistent_header('Header-Name');
  $self-&gt;has_no_persistent_headers;
  $self-&gt;clear_persistent_headers;
</pre>
<p>A hashref containing headers you want to use for all requests. Use the methods described above to manipulate it.</p>
<p>To set your own defaults, override the default or call set_persistent_header() in your &quot;BUILD&quot; method.</p>

<pre>  has '+persistent_headers' =&gt; (
    default =&gt; sub { ... },
  );
</pre> <h3>httpheaders</h3>
<pre>  $self-&gt;set_header('Header' =&gt; 'foo', ... );
  $self-&gt;get_header('Header-Name');
  $self-&gt;has_no_headers;
  $self-&gt;clear_headers;
</pre>
<p>You can set any http header you like with set_header, e.g. $self-&gt;set_header($key, $value) but the content-type header will be overridden.</p>
<p>http_headers will be reset after each request, unless there's a reserve_headers argument, but it's a hack. The recommended way to keep headers across requests is to store them in the persistent_headers.</p>
<p>$self-&gt;httpheaders will return the combined hashref of persistent_headers and what's been added with set_header.</p>
<p>For historical reasons, the two methods clear_headers and reset_headers are equal. Both will clear the headers for the current request, but NOT the persistent headers.</p>
<p>To clear ALL headers, use</p>

<pre>  $self-&gt;clear_all_headers;
</pre> <h3>clientattrs</h3>
<p>Attributes to feed the user agent object (which defaults to HTTP::Thin)</p>
<p>e.g. {timeout =&gt; 10}</p> <h3>serializer_class</h3>
<p>You can override the serializer class and use your own. Default is 'Role::REST::Client::Serializer'</p> <h3>serializer_options</h3>
<p>Options for the serializer instantiation.</p> <h2>CONTRIBUTORS</h2>
<p>Breno G. de Oliveira, &lt;garu@cpan.org&gt;</p>
<p>Mark Stosberg, &lt;mark@stosberg.com&gt;</p>
<p>Matt Phillips, (cpan:MATTP) &lt;mattp@cpan.org&gt;</p>
<p>Wallace Reis, &lt;wallace@reis.me&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-role-rest-client at rt.cpan.org, or through the web interface at http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Role-REST-Client.</p> <h2>AUTHOR</h2>
<p>Kaare Rasmussen &lt;kaare at cpan dot org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Kaare Rasmussen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Router::Simple::Cookbook(3)"
name: "router-simple-cookbook"
section: "3"
letter: "r"
url: "/docs/linux/man/3-router-simple-cookbook/"
description: "Router::Simple::Cookbook – The Router::Simple Cookbook"
---

<p>Router::Simple::Cookbook – The Router::Simple Cookbook</p> <h2>FAQ</h2> <h3>How to create Sinatra-ish framework with Router::Simple?</h3>
<p>Please read the following example code.</p>

<pre>    package MySinatraish;
    use Router::Simple;
    use Plack::Request;
    
    sub import {
        my $pkg = caller(0);
        my $router = Router::Simple-&gt;new();
        my $any = sub ($$;$) {
            my ($pattern, $dest, $opt) = do {
                if (@_ == 3) {
                    my ($methods, $pattern, $code) = @_;
                    ($pattern, {code =&gt; $code}, +{method =&gt; [ map { uc $_ } @$methods ]});
                } else {
                    my ($pattern, $code) = @_;
                    ($pattern, {code =&gt; $code}, +{});
                }
            };
            $router-&gt;connect(
                $pattern,
                $dest,
                $opt,
            );
        };
        no strict 'refs';
        # any [qw/get post delete/] =&gt; '/bye' =&gt; sub { ... };
        # any '/bye' =&gt; sub { ... };
        *{&quot;${pkg}::any&quot;} = $any;
        *{&quot;${pkg}::get&quot;} = sub {
            $any-&gt;([qw/GET HEAD/], $_[0], $_[1]);
        };
        *{&quot;${pkg}::post&quot;} = sub {
            $any-&gt;([qw/POST/], $_[0], $_[1]);
        };
        *{&quot;${pkg}::as_psgi_app&quot;} = sub {
            return sub {
                if (my $p = $router-&gt;match($_[0])) {
                    [200, [], [$p-&gt;{code}-&gt;()]];
                } else {
                    [404, [], ['not found']];
                }
            }
        };
    }
    package MyApp;
    use MySinatraish;
    get '/' =&gt; sub {
        'top';
    };
    post '/new' =&gt; sub {
        'posted';
    };
    as_psgi_app;
</pre> <h3>How to switch from HTTPx::Dispatcher?</h3>
<p>HTTPx::Dispatcher is class specific declarative router.</p>

<pre>    package MyApp::Dispatcher;
    use HTTPx::Dispatcher;
    connect '/', {controller =&gt; 'foo', action =&gt; 'bar'};
    1;
</pre>
<p>The following script is same as above.</p>

<pre>    package MyApp::Dispatcher;
    use Router::Simple::Declare;
    my $router = router {
        connect '/', {controller =&gt; 'foo', action =&gt; 'bar'};
    };
    sub match { $router-&gt;match() }
</pre> <h3>How to use Router::Simple with non-strictly-MVC application?</h3>
<pre>    use Router::Simple::Declare;
    my $router = router {
        connect '/foo/bar/' =&gt; { 'target' =&gt; '/foobar.asp' };
        connect '/topics/:topic' =&gt; { target =&gt; '/my-topic.asp' };
        connect '/products/{Category:.*}' =&gt; { target =&gt; '/products.asp', Category =&gt; 'All' };
        connect '/zipcode/{zip:[0-9]{5,5}}' =&gt; {target =&gt; '/zipcode.asp' };
    };
</pre>
<p>You can pass the target path as destination.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF GMAIL COM&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Router::Simple</p>

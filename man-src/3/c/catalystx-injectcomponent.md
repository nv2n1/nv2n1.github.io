---
title: "CatalystX::InjectComponent(3)"
name: "catalystx-injectcomponent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-injectcomponent/"
description: "CatalystX::InjectComponent – Inject components into your Catalyst application"
---

<p>CatalystX::InjectComponent – Inject components into your Catalyst application</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::App;
    use Catalyst::Runtime '5.80';
    use Moose;
    BEGIN { extends qw/Catalyst/ }
    ...
    after 'setup_components' =&gt; sub {
        my $class = shift;
        CatalystX::InjectComponent-&gt;inject( into =&gt; $class, component =&gt; 'MyModel' );
        if ( $class-&gt;config-&gt;{ ... ) {
            CatalystX::InjectComponent-&gt;inject( into =&gt; $class, component =&gt; 'MyRootV2', as =&gt; 'Controller::Root' );
        }
        else {
            CatalystX::InjectComponent-&gt;inject( into =&gt; $class, component =&gt; 'MyRootV1', as =&gt; 'Root' ); # Controller:: will be automatically prefixed
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>CatalystX::InjectComponent will inject Controller, Model, and View components into your Catalyst application at setup (run)time. It does this by creating a new package on-the-fly, having that package extend the given component, and then having Catalyst setup the new component (via &quot;-&gt;setup_component&quot;)</p> <h2>So, how do I use this thing?</h2>
<p>You should inject your components when appropriate, typically after &quot;setup_compenents&quot; runs</p>
<p>If you're using the Moose version of Catalyst, then you can use the following technique:</p>

<pre>    use Moose;
    BEGIN { extends qw/Catalyst/ }
    after 'setup_components' =&gt; sub {
        my $class = shift;
        CatalystX::InjectComponent-&gt;inject( into =&gt; $class, ... )
    };
</pre> <h2>METHODS</h2> <h3>CatalystX::InjectComponent-&gt;inject( ... )</h3>
<pre>    into        The Catalyst package to inject into (e.g. My::App)
    component   The component package to inject
    as          An optional moniker to use as the package name for the derived component
</pre>
<p>For example:</p>

<pre>    -&gt;inject( into =&gt; My::App, component =&gt; Other::App::Controller::Apple )
        
        The above will create 'My::App::Controller::Other::App::Controller::Apple'
    -&gt;inject( into =&gt; My::App, component =&gt; Other::App::Controller::Apple, as =&gt; Apple )
        The above will create 'My::App::Controller::Apple'
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Inspired by Catalyst::Plugin::AutoCRUD</p> <h2>AUTHOR</h2>
<p>Robert Krimen &lt;robertkrimen@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Robert Krimen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

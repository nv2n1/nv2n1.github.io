---
title: "CatalystX::Component::Traits(3)"
name: "catalystx-component-traits"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalystx-component-traits/"
description: "CatalystX::Component::Traits – Automatic Trait Loading and Resolution for Catalyst Components"
---

<p>CatalystX::Component::Traits – Automatic Trait Loading and Resolution for Catalyst Components</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catalyst::Model::SomeModel;
    with 'CatalystX::Component::Traits';
    package MyApp::Model::MyModel;
    use parent 'Catalyst::Model::SomeModel';
    package MyApp;
    __PACKAGE__-&gt;config('Model::MyModel' =&gt; {
        traits =&gt; ['SearchedForTrait', '+Fully::Qualified::Trait']
    });</code></pre><h2>DESCRIPTION</h2>
<p>Adds a &quot;COMPONENT&quot; in Catalyst::Component method to your Catalyst component base class that reads the optional &quot;traits&quot; parameter from app and component config and instantiates the component subclass with those traits using &quot;new_with_traits&quot; in MooseX::Traits from MooseX::Traits::Pluggable.</p> <h2>TRAIT SEARCH</h2>
<p>Trait names qualified with a &quot;+&quot; are taken to be full package names.</p>
<p>Unqualified names are searched for, using the algorithm described below.</p> <h3>EXAMPLE</h3>
<p>Suppose your inheritance hierarchy is:</p>

<pre>    MyApp::Model::MyModel
    Catalyst::Model::CatModel
    Catalyst::Model
    Catalyst::Component
    Moose::Object
</pre>
<p>The configuration is:</p>

<pre>    traits =&gt; ['Foo']
</pre>
<p>The package search order for &quot;Foo&quot; will be:</p>

<pre>    MyApp::TraitFor::Model::CatModel::Foo
    Catalyst::TraitFor::Model::CatModel::Foo
</pre> <h3>A MORE PATHOLOGICAL EXAMPLE</h3>
<p>For:</p>

<pre>    My::App::Controller::AController
    CatalystX::Something::ControllerBase::SomeController
    Catalyst::Controller
    Catalyst::Model
    Catalyst::Component
    Moose::Object
</pre>
<p>With:</p>

<pre>    traits =&gt; ['Foo']
</pre>
<p>Search order for &quot;Foo&quot; will be:</p>

<pre>    My::App::TraitFor::Controller::SomeController::Foo
    CatalystX::Something::TraitFor::Controller::SomeController::Foo
</pre>
<p>The &quot;Base&quot; after (M|V|C) is automatically removed.</p> <h2>TRAIT MERGING</h2>
<p>Traits from component class config and app config are automatically merged if you set the &quot;_trait_merge&quot; attribute default, e.g.:</p>

<pre>    has '+_trait_merge' =&gt; (default =&gt; 1);
</pre>
<p>You can remove component class config traits by prefixing their names with a &quot;-&quot; in the app config traits.</p>
<p>For example:</p>

<pre>    package Catalyst::Model::Foo;
    has '+_trait_merge' =&gt; (default =&gt; 1);
    __PACKAGE__-&gt;config-&gt;{traits} = [qw/Foo Bar/];
    package MyApp;
    __PACKAGE__-&gt;config-&gt;{'Model::Foo'}{traits} = [qw/-Foo Baz/];
</pre>
<p>Will load the traits:</p>

<pre>    Bar Baz
</pre> <h2>AUTHOR</h2>
<p>Rafael Kitover, &quot;&lt;rkitover@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Tomas Doran, &quot;&lt;bobtfish@bobtfish.net&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-catalystx-component-traits at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=CatalystX-Component-Traits&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Matt S. Trout and Tomas Doran helped me with the current design.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2014, Rafael Kitover</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

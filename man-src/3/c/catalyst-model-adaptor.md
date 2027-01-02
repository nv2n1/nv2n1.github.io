---
title: "Catalyst::Model::Adaptor(3)"
name: "catalyst-model-adaptor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-model-adaptor/"
description: "Catalyst::Model::Adaptor – use a plain class as a Catalyst model"
---

<p>Catalyst::Model::Adaptor – use a plain class as a Catalyst model</p> <h2>SYNOPSIS</h2>
<p>Given a good old perl class like:</p><pre><code>    package NotMyApp::SomeClass;
    use Moose; # to provide "new"
    sub method { 'yay' }</code></pre><p>Wrap it with a Catalyst model:</p><pre><code>    package MyApp::Model::SomeClass;
    use base 'Catalyst::Model::Adaptor';
    __PACKAGE__-&gt;config( class =&gt; 'NotMyApp::SomeClass' );</code></pre><p>Then you can use "NotMyApp::SomeClass" from your Catalyst app:</p><pre><code>    sub action :Whatever {
        my ($self, $c) = @_;
        my $someclass = $c-&gt;model('SomeClass');
        $someclass-&gt;method; # yay
    }</code></pre><p>Note that "NotMyApp::SomeClass" is instantiated at application startup time. If you want the adapted class to be created for call to "$c-&gt;model", see Catalyst::Model::Factory instead. If you want the adapted class to be created once per request, see Catalyst::Model::Factory::PerRequest.</p><h2>DESCRIPTION</h2>
<p>The idea is that you don't want your Catalyst model to be anything other than a line or two of glue. Using this module ensures that your Model classes are separate from your application and therefore are well-abstracted, reusable, and easily testable.</p>
<p>Right now there are too many modules on CPAN that are Catalyst-specific. Most of the models would be better written as a class that handles most of the functionality with just a bit of glue to make it work nicely with Catalyst. This module aims to make integrating your class with Catalyst trivial, so you won't have to do any extra work to make your model generic.</p>
<p>For a good example of a Model that takes the right design approach, take a look at Catalyst::Model::DBIC::Schema. All it does is glues an existing DBIx::Class::Schema to Catalyst. It provides a bit of sugar, but no actual functionality. Everything important happens in the &quot;DBIx::Class::Schema&quot; object.</p>
<p>The end result of that is that you can use your app's DBIC schema without ever thinking about Catalyst. This is a Good Thing.</p>
<p>Catalyst is glue, not a way of life!</p> <h2>CONFIGURATION</h2>
<p>Subclasses of this model accept the following configuration keys, which can be hard-coded like:</p>

<pre>   package MyApp::Model::SomeClass;
   use base 'Catalyst::Model::Adaptor';
   __PACKAGE__-&gt;config( class =&gt; 'NotMyApp::SomeClass' );
</pre>
<p>Or be specified as application config:</p>

<pre>   package MyApp;
   MyApp-&gt;config-&gt;{'Model::SomeClass'} = { class =&gt; 'NotMyApp::SomeClass' };
</pre>
<p>Or in your ConfigLoader-loaded config file:</p>

<pre>   ---
   Model::SomeClass:
     class: NotMyApp::SomeClass
     args:
       foo: ...
       bar: ...
</pre>
<p>This is exactly like every other Catalyst component, so you should already know this.</p>
<p>Anyway, here are the options:</p> <h3>class</h3>
<p>This is the name of the class you're adapting to Catalyst. It MUST be specified.</p>
<p>Your application will die horribly if it can't require this package.</p> <h3>constructor</h3>
<p>This is the name of the class method in &quot;class&quot; that will create an instance of the class. It defaults to &quot;new&quot;.</p>
<p>Your application will die horribly if it can't call this method.</p> <h3>args</h3>
<p>This is a hashref of arguments to pass to the constructor of &quot;class&quot;. It is optional, of course. If you omit it, nothing is passed to the constructor (as opposed to &quot;{}&quot;, an empty hashref).</p> <h2>METHODS</h2>
<p>There are no methods that you call directly. When you call &quot;$c-&gt;model&quot; on a model that subclasses this, you'll get back an instance of the class being adapted, not this model.</p>
<p>These methods are called by Catalyst:</p> <h3>COMPONENT</h3>
<p>Setup this component.</p> <h2>CUSTOMIZING THE PROCESS</h2>
<p>By default, the instance of your adapted class is instantiated like this:</p>

<pre>    my $args = $self-&gt;prepare_arguments($app); # $app sometimes called $c
    $adapted_class-&gt;$constructor($self-&gt;mangle_arguments($args));
</pre>
<p>Since a static hashref of arguments may not be what $class needs, you can override the following methods to change what $args is.</p>
<p>NOTE: If you need to pass some args at instance time, you can do something like:</p>

<pre>    my $model = $c-&gt;model('MyFoo', { foo =&gt; 'myfoo' });
</pre>
<p>or</p>

<pre>    my $model = $c-&gt;model('MyFoo', foo =&gt; 'myfoo');
</pre> <h3>prepare_arguments</h3>
<p>This method is passed the entire configuration for the class and the Catalyst application, and returns the hashref of arguments to be passed to the constructor. If you need to get dynamic data out of your application to pass to the consturctor, do it here.</p>
<p>By default, this method returns the &quot;args&quot; configuration key.</p>
<p>Example:</p>

<pre>    sub prepare_arguments {
        my ($self, $app) = @_; # $app sometimes written as $c
        return { foobar =&gt; $app-&gt;config-&gt;{foobar}, baz =&gt; $self-&gt;{baz} };
    }
</pre> <h3>mangle_arguments</h3>
<p>This method is passed the hashref from &quot;prepare_arguments&quot;, mangles them into a form that your constructor will like, and returns the mangled form. If your constuctor wants a list instead of a hashref, this is your opportunity to do the conversion.</p>
<p>Example:</p>

<pre>    sub mangle_arguments {
        my ($self, $args) = @_;
        return %$args; # now the args are a plain list
    }
</pre>
<p>If you need to do more than this, you might as well just write the whole class yourself. This module is designed to make the common case work with 1 line of code. For special needs, it's easier to just write the model yourself.</p> <h2>SEE ALSO</h2>
<p>If you need a new instance returned each time &quot;$c-&gt;model&quot; is called, use Catalyst::Model::Factory instead.</p>
<p>If you need to have exactly one instance created per request, use Catalyst::Model::Factory::PerRequest instead.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &quot;&lt;jrockway@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Wallace Reis &quot;&lt;wreis@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is Copyright (c) 2007 Jonathan Rockway. You may use, modify, and redistribute it under the same terms as Perl itself.</p>

---
title: "Catalyst::Component(3)"
name: "catalyst-component"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-component/"
description: "Catalyst::Component – Catalyst Component Base Class"
---

<p>Catalyst::Component – Catalyst Component Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>    # lib/MyApp/Model/Something.pm
    package MyApp::Model::Something;
    use base 'Catalyst::Component';
    __PACKAGE__-&gt;config( foo =&gt; 'bar' );
    has foo =&gt; (
        is =&gt; 'ro',
    );
    sub test {
        my $self = shift;
        return $self-&gt;foo;
    }
    sub forward_to_me {
        my ( $self, $c ) = @_;
        $c-&gt;response-&gt;output( $self-&gt;foo );
    }
    1;
    # Methods can be a request step
    $c-&gt;forward(qw/MyApp::Model::Something forward_to_me/);
    # Or just methods
    print $c-&gt;comp('MyApp::Model::Something')-&gt;test;
    print $c-&gt;comp('MyApp::Model::Something')-&gt;foo;</code></pre><h2>DESCRIPTION</h2>
<p>This is the universal base class for Catalyst components (Model/View/Controller).</p>
<p>It provides you with a generic <b>new()</b> for component construction through Catalyst's component loader with <b>config()</b> support and a <b>process()</b> method placeholder.</p>
<p><b>Note</b> that calling &quot;$self-&gt;config&quot; inside a component is strongly not recommended - the correctly merged config should have already been passed to the constructor and stored in attributes - accessing the config accessor directly from an instance is likely to get the wrong values (as it only holds the class wide config, not things loaded from the config file!)</p> <h2>METHODS</h2> <h3>new($app, $arguments)</h3>
<p>Called by COMPONENT to instantiate the component; should return an object to be stored in the application's component hash.</p> <h3>COMPONENT</h3>
<p>&quot;my $component_instance = $component-&gt;COMPONENT($app, $arguments);&quot;</p>
<p>If this method is present (as it is on all Catalyst::Component subclasses), it is called by Catalyst during setup_components with the application class as $app and any config entry on the application for this component (for example, in the case of MyApp::Controller::Foo this would be &quot;MyApp-&gt;config('Controller::Foo' =&gt; \%conf&quot;).</p>
<p>The arguments are expected to be a hashref and are merged with the &quot;__PACKAGE__-&gt;config&quot; hashref before calling &quot;-&gt;new&quot; to instantiate the component.</p>
<p>You can override it in your components to do custom construction, using something like this:</p>

<pre>  sub COMPONENT {
      my ($class, $app, $args) = @_;
      $args = $class-&gt;merge_config_hashes($class-&gt;config, $args);
      return $class-&gt;new($app, $args);
  }
</pre>
<p><b>NOTE:</b> Generally when Catalyst starts, it initializes all the components and passes the hashref present in any configuration information to the COMPONENT method. For example</p>

<pre>    MyApp-&gt;config(
      'Model::Foo' =&gt; {
        bar =&gt; 'baz',
      });
</pre>
<p>You would expect COMPONENT to be called like this -&gt;COMPONENT( 'MyApp', +{ bar=&gt;'baz'});</p>
<p>This would happen ONCE during setup.</p> <h3>$c-&gt;config</h3> <h3>$c-&gt;config($hashref)</h3> <h3>$c-&gt;config($key, $value, ...)</h3>
<p>Accessor for this component's config hash. Config values can be set as key value pair, or you can specify a hashref. In either case the keys will be merged with any existing config settings. Each component in a Catalyst application has its own config hash.</p>
<p>The component's config hash is merged with any config entry on the application for this component and passed to new() (as mentioned above at &quot;COMPONENT&quot;). The recommended practice to access the merged config is to use a Moose attribute for each config entry on the receiving component.</p> <h3>$c-&gt;<b>process()</b></h3>
<p>This is the default method called on a Catalyst component in the dispatcher. For instance, Views implement this action to render the response body when you forward to them. The default is an abstract method.</p> <h3>$c-&gt;merge_config_hashes( $hashref, $hashref )</h3>
<p>Merges two hashes together recursively, giving right-hand precedence. Alias for the method in Catalyst::Utils.</p> <h3>$c-&gt;expand_modules( $setup_component_config )</h3>
<p>Return a list of extra components that this component has created. By default, it just looks for a list of inner packages of this component</p> <h2>OPTIONAL METHODS</h2> <h3>ACCEPT_CONTEXT($c, @args)</h3>
<p>Catalyst components are normally initialized during server startup, either as a Class or a Instance. However, some components require information about the current request. To do so, they can implement an ACCEPT_CONTEXT method.</p>
<p>If this method is present, it is called during $c-&gt;comp/controller/model/view with the current $c and any additional args (e.g. $c-&gt;model('Foo', qw/bar baz/) would cause your MyApp::Model::Foo instance's ACCEPT_CONTEXT to be called with ($c, 'bar', 'baz')) and the return value of this method is returned to the calling code in the application rather than the component itself.</p>
<p><b>NOTE:</b> All classes that are Catalyst::Components will have a COMPONENT method, but classes that are intended to be factories or generators will have ACCEPT_CONTEXT. If you have initialization arguments (such as from configuration) that you wish to expose to the ACCEPT_CONTEXT you should proxy them in the factory instance. For example:</p>

<pre>    MyApp::Model::FooFactory;
    use Moose;
    extends 'Catalyst::Model';
    has type =&gt; (is=&gt;'ro', required=&gt;1);
    sub ACCEPT_CONTEXT {
      my ($self, $c, @args) = @_;
      return bless { args=&gt;\@args }, $self-&gt;type;
    }
    MyApp::Model::Foo-&gt;meta-&gt;make_immutable;
    MyApp::Model::Foo-&gt;config( type =&gt; 'Type1' );
</pre>
<p>And in a controller:</p>

<pre>    my $type = $c-&gt;model('FooFactory', 1,2,3,4): # $type-&gt;isa('Type1')
</pre>
<p><b>NOTE:</b> If you define a ACCEPT_CONTEXT method it MUST check to see if the second argument is blessed (is a context) or not (is an application class name) and it MUST return something valid for the case when the scope is application. This is required because a component maybe be called from the application scope even if it requires a context and you must prevent errors from being issued if this happens. Remember not all components that ACCEPT_CONTEXT actually need or use context information (and there is a school of thought that suggestions doing so is a design error anyway...)</p> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Model, Catalyst::View, Catalyst::Controller.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

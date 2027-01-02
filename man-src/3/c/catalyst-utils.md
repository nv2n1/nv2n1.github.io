---
title: "Catalyst::Utils(3)"
name: "catalyst-utils"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-utils/"
description: "Catalyst::Utils – The Catalyst Utils"
---

<p>Catalyst::Utils – The Catalyst Utils</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst.</code></pre><h2>DESCRIPTION</h2>
<p>Catalyst Utilities.</p> <h2>METHODS</h2> <h3>appprefix($class)</h3>
<pre>    MyApp::Foo becomes myapp_foo
</pre> <h3>class2appclass($class);</h3>
<pre>    MyApp::Controller::Foo::Bar becomes MyApp
    My::App::Controller::Foo::Bar becomes My::App
</pre> <h3>class2classprefix($class);</h3>
<pre>    MyApp::Controller::Foo::Bar becomes MyApp::Controller
    My::App::Controller::Foo::Bar becomes My::App::Controller
</pre> <h3>class2classsuffix($class);</h3>
<pre>    MyApp::Controller::Foo::Bar becomes Controller::Foo::Bar
</pre> <h3>class2env($class);</h3>
<p>Returns the environment name for class.</p>

<pre>    MyApp becomes MYAPP
    My::App becomes MY_APP
</pre> <h3>class2prefix( $class, $case );</h3>
<p>Returns the uri prefix for a class. If case is false the prefix is converted to lowercase.</p>

<pre>    My::App::Controller::Foo::Bar becomes foo/bar
</pre> <h3>class2tempdir( $class [, $create ] );</h3>
<p>Returns a tempdir for a class. If create is true it will try to create the path.</p>

<pre>    My::App becomes /tmp/my/app
    My::App::Controller::Foo::Bar becomes /tmp/my/app/c/foo/bar
</pre> <h3>home($class)</h3>
<p>Returns home directory for given class.</p> <h3>dist_indicator_file_list</h3>
<p>Returns a list of files which can be tested to check if you're inside a CPAN distribution which is not yet installed.</p>
<p>These are:</p>
<dl> 
<dt>Makefile.PL</dt> 
 
<dt>Build.PL</dt> 
 
<dt>dist.ini</dt> 
 
<dt>cpanfile</dt> 

</dl> <h3>prefix($class, $name);</h3>
<p>Returns a prefixed action.</p>

<pre>    MyApp::Controller::Foo::Bar, yada becomes foo/bar/yada
</pre> <h3>request($uri)</h3>
<p>Returns an HTTP::Request object for a uri.</p> <h3>ensure_class_loaded($class_name, \%opts)</h3>
<p>Loads the class unless it already has been loaded.</p>
<p>If $opts{ignore_loaded} is true always tries the require whether the package already exists or not. Only pass this if you're either (a) sure you know the file exists on disk or (b) have code to catch the file not found exception that will result if it doesn't.</p> <h3>merge_hashes($hashref, $hashref)</h3>
<p>Base code to recursively merge two hashes together with right-hand precedence.</p> <h3>env_value($class, $key)</h3>
<p>Checks for and returns an environment value. For instance, if $key is 'home', then this method will check for and return the first value it finds, looking at $ENV{MYAPP_HOME} and $ENV{CATALYST_HOME}.</p> <h3>term_width</h3>
<p>Try to guess terminal width to use with formatting of debug output</p>
<p>All you need to get this work, is:</p>
<p>1) Install Term::Size::Any, or</p>
<p>2) Export $COLUMNS from your shell.</p>
<p>(Warning to bash users: 'echo $COLUMNS' may be showing you the bash variable, not $ENV{COLUMNS}. 'export COLUMNS=$COLUMNS' and you should see that 'env' now lists COLUMNS.)</p>
<p>As last resort, default value of 80 chars will be used.</p>
<p>Calling &quot;term_width&quot; with a true value will cause it to be recalculated; you can use this to cause it to get recalculated when your terminal is resized like this</p>

<pre> $SIG{WINCH} = sub { Catalyst::Utils::term_width(1) };
</pre> <h3>resolve_namespace</h3>
<p>Method which adds the namespace for plugins and actions.</p>

<pre>  __PACKAGE__-&gt;setup(qw(MyPlugin));
  # will load Catalyst::Plugin::MyPlugin
</pre> <h3>build_middleware (@args)</h3>
<p>Internal application that converts a single middleware definition (see &quot;psgi_middleware&quot; in Catalyst) into an actual instance of middleware.</p> <h3>apply_registered_middleware ($psgi)</h3>
<p>Given a $psgi reference, wrap all the &quot;registered_middlewares&quot; in Catalyst around it and return the wrapped version.</p>
<p>This exists to deal with the fact Catalyst registered middleware can be either an object with a wrap method or a coderef.</p> <h3>inject_component</h3>
<p>Used to add components at runtime:</p>

<pre>    into        The Catalyst package to inject into (e.g. My::App)
    component   The component package to inject
    traits      (Optional) ArrayRef of L&lt;Moose::Role&gt;s that the component should consume.
    as          An optional moniker to use as the package name for the derived component
</pre>
<p>For example:</p>

<pre>    Catalyst::Utils::inject_component( into =&gt; My::App, component =&gt; Other::App::Controller::Apple )
        The above will create 'My::App::Controller::Other::App::Controller::Apple'
    Catalyst::Utils::inject_component( into =&gt; My::App, component =&gt; Other::App::Controller::Apple, as =&gt; Apple )
        The above will create 'My::App::Controller::Apple'
    Catalyst::Utils::inject_component( into =&gt; $myapp, component =&gt; 'MyRootV', as =&gt; 'Controller::Root' );
</pre>
<p>Will inject Controller, Model, and View components into your Catalyst application at setup (run)time. It does this by creating a new package on-the-fly, having that package extend the given component, and then having Catalyst setup the new component (via $app-&gt;setup_component).</p>
<p><b>NOTE:</b> This is basically a core version of CatalystX::InjectComponent. If you were using that you can now use this safely instead. Going forward changes required to make this work will be synchronized with the core method.</p>
<p><b>NOTE:</b> The 'traits' option is unique to the Catalyst::Utils version of this feature.</p>
<p><b>NOTE:</b> These injected components really need to be a Catalyst::Component and a Moose based class.</p> <h2>PSGI Helpers</h2>
<p>Utility functions to make it easier to work with PSGI applications under Catalyst</p> <h3>env_at_path_prefix</h3>
<p>Localize $env under the current controller path prefix:</p>

<pre>    package MyApp::Controller::User;
    use Catalyst::Utils;
    use base 'Catalyst::Controller';
    sub name :Local {
      my ($self, $c) = @_;
      my $env = $c-&gt;Catalyst::Utils::env_at_path_prefix;
    }
</pre>
<p>Assuming you have a request like GET /user/name:</p>
<p>In the example case $env will have PATH_INFO of '/name' instead of '/user/name' and SCRIPT_NAME will now be '/user'.</p> <h3>env_at_action</h3>
<p>Localize $env under the current action namespace.</p>

<pre>    package MyApp::Controller::User;
    use Catalyst::Utils;
    use base 'Catalyst::Controller';
    sub name :Local {
      my ($self, $c) = @_;
      my $env = $c-&gt;Catalyst::Utils::env_at_action;
    }
</pre>
<p>Assuming you have a request like GET /user/name:</p>
<p>In the example case $env will have PATH_INFO of '/' instead of '/user/name' and SCRIPT_NAME will now be '/user/name'.</p>
<p>Alternatively, assuming you have a request like GET /user/name/foo:</p>
<p>In this example case $env will have PATH_INFO of '/foo' instead of '/user/name/foo' and SCRIPT_NAME will now be '/user/name'.</p>
<p>This is probably a common case where you want to mount a PSGI application under an action but let the Args fall through to the PSGI app.</p> <h3>env_at_request_uri</h3>
<p>Localize $env under the current request URI:</p>

<pre>    package MyApp::Controller::User;
    use Catalyst::Utils;
    use base 'Catalyst::Controller';
    sub name :Local Args(1) {
      my ($self, $c, $id) = @_;
      my $env = $c-&gt;Catalyst::Utils::env_at_request_uri
    }
</pre>
<p>Assuming you have a request like GET /user/name/hello:</p>
<p>In the example case $env will have PATH_INFO of '/' instead of '/user/name' and SCRIPT_NAME will now be '/user/name/hello'.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

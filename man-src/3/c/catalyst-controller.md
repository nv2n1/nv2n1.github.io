---
title: "Catalyst::Controller(3)"
name: "catalyst-controller"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-controller/"
description: "Catalyst::Controller – Catalyst Controller base class"
---

<p>Catalyst::Controller – Catalyst Controller base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Controller::Search
  use base qw/Catalyst::Controller/;
  sub foo : Local {
    my ($self,$c,@args) = @_;
    ...
  } # Dispatches to /search/foo</code></pre><h2>DESCRIPTION</h2>
<p>Controllers are where the actions in the Catalyst framework reside. Each action is represented by a function with an attribute to identify what kind of action it is. See the Catalyst::Dispatcher for more info about how Catalyst dispatches to actions.</p> <h2>CONFIGURATION</h2>
<p>Like any other Catalyst::Component, controllers have a config hash, accessible through $self-&gt;config from the controller actions. Some settings are in use by the Catalyst framework:</p> <h3>namespace</h3>
<p>This specifies the internal namespace the controller should be bound to. By default the controller is bound to the URI version of the controller name. For instance controller 'MyApp::Controller::Foo::Bar' will be bound to 'foo/bar'. The default Root controller is an example of setting namespace to '' (the null string).</p> <h3>path</h3>
<p>Sets 'path_prefix', as described below.</p> <h3>action</h3>
<p>Allows you to set the attributes that the dispatcher creates actions out of. This allows you to do 'rails style routes', or override some of the attribute definitions of actions composed from Roles. You can set arguments globally (for all actions of the controller) and specifically (for a single action).</p>

<pre>    __PACKAGE__-&gt;config(
        action =&gt; {
            '*' =&gt; { Chained =&gt; 'base', Args =&gt; 0  },
            base =&gt; { Chained =&gt; '/', PathPart =&gt; '', CaptureArgs =&gt; 0 },
        },
     );
</pre>
<p>In the case above every sub in the package would be made into a Chain endpoint with a URI the same as the sub name for each sub, chained to the sub named &quot;base&quot;. Ergo dispatch to &quot;/example&quot; would call the &quot;base&quot; method, then the &quot;example&quot; method.</p> <h3>action_args</h3>
<p>Allows you to set constructor arguments on your actions. You can set arguments globally and specifically (as above). This is particularly useful when using &quot;ActionRole&quot;s (Catalyst::Controller::ActionRole) and custom &quot;ActionClass&quot;es.</p>

<pre>    __PACKAGE__-&gt;config(
        action_args =&gt; {
            '*' =&gt; { globalarg1 =&gt; 'hello', globalarg2 =&gt; 'goodbye' },
            'specific_action' =&gt; { customarg =&gt; 'arg1' },
        },
     );
</pre>
<p>In the case above the action class associated with &quot;specific_action&quot; would get passed the following arguments, in addition to the normal action constructor arguments, when it is instantiated:</p>

<pre>  (globalarg1 =&gt; 'hello', globalarg2 =&gt; 'goodbye', customarg =&gt; 'arg1')
</pre> <h2>METHODS</h2> <h3>BUILDARGS ($app, @args)</h3>
<p>From Catalyst::Component::ApplicationAttribute, stashes the application instance as $self-&gt;_application.</p> <h3>$self-&gt;action_for($action_name)</h3>
<p>Returns the Catalyst::Action object (if any) for a given action in this controller or relative to it. You may refer to actions in controllers nested under the current controllers namespace, or in controllers 'up' from the current controller namespace. For example:</p>

<pre>    package MyApp::Controller::One::Two;
    use base 'Catalyst::Controller';
    sub foo :Local {
      my ($self, $c) = @_;
      $self-&gt;action_for('foo'); # action 'foo' in Controller 'One::Two'
      $self-&gt;action_for('three/bar'); # action 'bar' in Controller 'One::Two::Three'
      $self-&gt;action_for('../boo'); # action 'boo' in Controller 'One'
    }
</pre>
<p>This returns 'undef' if there is no action matching the requested action name (after any path normalization) so you should check for this as needed.</p> <h3>$self-&gt;action_namespace($c)</h3>
<p>Returns the private namespace for actions in this component. Defaults to a value from the controller name (for e.g. MyApp::Controller::Foo::Bar becomes &quot;foo/bar&quot;) or can be overridden from the &quot;namespace&quot; config key.</p> <h3>$self-&gt;path_prefix($c)</h3>
<p>Returns the default path prefix for :PathPrefix, :Local and relative :Path actions in this component. Defaults to the action_namespace or can be overridden from the &quot;path&quot; config key.</p> <h3>$self-&gt;register_actions($c)</h3>
<p>Finds all applicable actions for this component, creates Catalyst::Action objects (using $self-&gt;create_action) for them and registers them with $c-&gt;dispatcher.</p> <h3>$self-&gt;<b>get_action_methods()</b></h3>
<p>Returns a list of Moose::Meta::Method objects, doing the MooseX::MethodAttributes::Role::Meta::Method role, which are the set of action methods for this package.</p> <h3>$self-&gt;register_action_methods($c, @methods)</h3>
<p>Creates action objects for a set of action methods using &quot; create_action &quot;, and registers them with the dispatcher.</p> <h3>$self-&gt;action_class(%args)</h3>
<p>Used when a controller is creating an action to determine the correct base action class to use.</p> <h3>$self-&gt;create_action(%args)</h3>
<p>Called with a hash of data to be use for construction of a new Catalyst::Action (or appropriate sub/alternative class) object.</p> <h3>$self-&gt;gather_action_roles(\%action_args)</h3>
<p>Gathers the list of roles to apply to an action with the given %action_args.</p> <h3>$self-&gt;gather_default_action_roles(\%action_args)</h3>
<p>returns a list of action roles to be applied based on core, builtin rules. Currently only the Catalyst::ActionRole::HTTPMethods role is applied this way.</p> <h3>$self-&gt;_application</h3> <h3>$self-&gt;_app</h3>
<p>Returns the application instance stored by new()</p> <h2>ACTION SUBROUTINE ATTRIBUTES</h2>
<p>Please see Catalyst::Manual::Intro for more details</p>
<p>Think of action attributes as a sort of way to record metadata about an action, similar to how annotations work in other languages you might have heard of. Generally Catalyst uses these to influence how the dispatcher sees your action and when it will run it in response to an incoming request. They can also be used for other things. Here's a summary, but you should refer to the linked manual page for additional help.</p> <h3>Global</h3>
<pre>  sub homepage :Global { ... }
</pre>
<p>A global action defined in any controller always runs relative to your root. So the above is the same as:</p>

<pre>  sub myaction :Path(&quot;/homepage&quot;) { ... }
</pre> <h3>Absolute</h3>
<p>Status: Deprecated alias to &quot;Global&quot;.</p> <h3>Local</h3>
<p>Alias to &quot;Path(&quot;$action_name&quot;). The following two actions are the same:</p>

<pre>  sub myaction :Local { ... }
  sub myaction :Path('myaction') { ... }
</pre> <h3>Relative</h3>
<p>Status: Deprecated alias to &quot;Local&quot;</p> <h3>Path</h3>
<p>Handle various types of paths:</p>

<pre>  package MyApp::Controller::Baz {
    ...
    sub myaction1 :Path { ... }  # -&gt; /baz
    sub myaction2 :Path('foo') { ... } # -&gt; /baz/foo
    sub myaction2 :Path('/bar') { ... } # -&gt; /bar
  }
</pre>
<p>This is a general toolbox for attaching your action to a given path.</p> <h3>Regex</h3> <h3>Regexp</h3>
<p><b>Status: Deprecated.</b> Use Chained methods or other techniques. If you really depend on this, install the standalone Catalyst::DispatchType::Regex distribution.</p>
<p>A global way to match a give regular expression in the incoming request path.</p> <h3>LocalRegex</h3> <h3>LocalRegexp</h3>
<p><b>Status: Deprecated.</b> Use Chained methods or other techniques. If you really depend on this, install the standalone Catalyst::DispatchType::Regex distribution.</p>
<p>Like &quot;Regex&quot; but scoped under the namespace of the containing controller</p> <h3>Chained</h3> <h3>ChainedParent</h3> <h3>PathPrefix</h3> <h3>PathPart</h3> <h3>CaptureArgs</h3>
<p>Allowed values for CaptureArgs is a single integer (<b>CaptureArgs</b>(2), meaning two allowed) or you can declare a Moose, MooseX::Types or Type::Tiny named constraint such as CaptureArgs(Int,Str) would require two args with the first being a Integer and the second a string. You may declare your own custom type constraints and import them into the controller namespace:</p>

<pre>    package MyApp::Controller::Root;
    use Moose;
    use MooseX::MethodAttributes;
    use MyApp::Types qw/Int/;
    extends 'Catalyst::Controller';
    sub chain_base :Chained(/) CaptureArgs(1) { }
      sub any_priority_chain :Chained(chain_base) PathPart('') Args(1) { }
      sub int_priority_chain :Chained(chain_base) PathPart('') Args(Int) { }
</pre>
<p>See Catalyst::RouteMatching for more.</p>
<p>Please see Catalyst::DispatchType::Chained for more.</p> <h3>ActionClass</h3>
<p>Set the base class for the action, defaults to &quot;Catalyst::Action&quot;. It is now preferred to use &quot;Does&quot;.</p> <h3>MyAction</h3>
<p>Set the ActionClass using a custom Action in your project namespace.</p>
<p>The following is exactly the same:</p>

<pre>    sub foo_action1 : Local ActionClass('+MyApp::Action::Bar') { ... }
    sub foo_action2 : Local MyAction('Bar') { ... }
</pre> <h3>Does</h3>
<pre>    package MyApp::Controller::Zoo;
    sub foo  : Local Does('Buzz')  { ... } # Catalyst::ActionRole::
    sub bar  : Local Does('~Buzz') { ... } # MyApp::ActionRole::Buzz
    sub baz  : Local Does('+MyApp::ActionRole::Buzz') { ... }
</pre> <h3>GET</h3> <h3>POST</h3> <h3>PUT</h3> <h3>DELETE</h3> <h3>OPTION</h3> <h3>HEAD</h3> <h3>PATCH</h3> <h3>Method('...')</h3>
<p>Sets the give action path to match the specified HTTP method, or via one of the broadly accepted methods of overriding the 'true' method (see Catalyst::ActionRole::HTTPMethods).</p> <h3>Args</h3>
<p>When used with &quot;Path&quot; indicates the number of arguments expected in the path. However if no Args value is set, assumed to 'slurp' all remaining path pars under this namespace.</p>
<p>Allowed values for Args is a single integer (<b>Args</b>(2), meaning two allowed) or you can declare a Moose, MooseX::Types or Type::Tiny named constraint such as Args(Int,Str) would require two args with the first being a Integer and the second a string. You may declare your own custom type constraints and import them into the controller namespace:</p>

<pre>    package MyApp::Controller::Root;
    use Moose;
    use MooseX::MethodAttributes;
    use MyApp::Types qw/Tuple Int Str StrMatch UserId/;
    extends 'Catalyst::Controller';
    sub user :Local Args(UserId) {
      my ($self, $c, $int) = @_;
    }
    sub an_int :Local Args(Int) {
      my ($self, $c, $int) = @_;
    }
    sub many_ints :Local Args(ArrayRef[Int]) {
      my ($self, $c, @ints) = @_;
    }
    sub match :Local Args(StrMatch[qr{\d\d-\d\d-\d\d}]) {
      my ($self, $c, $int) = @_;
    }
</pre>
<p>If you choose not to use imported type constraints (like Type::Tiny, or &lt;MooseX::Types&gt; you may use Moose 'stringy' types however just like when you use these types in your declared attributes you must quote them:</p>

<pre>    sub my_moose_type :Local Args('Int') { ... }
</pre>
<p>If you use 'reference' type constraints (such as ArrayRef[Int]) that have an unknown number of allowed matches, we set this the same way &quot;Args&quot; is. Please keep in mind that actions with an undetermined number of args match at lower precedence than those with a fixed number. You may use reference types such as Tuple from Types::Standard that allows you to fix the number of allowed args. For example Args(Tuple[Int,Int]) would be determined to be two args (or really the same as Args(Int,Int).) You may find this useful for creating custom subtypes with complex matching rules that you wish to reuse over many actions.</p>
<p>See Catalyst::RouteMatching for more.</p>
<p><b>Note</b>: It is highly recommended to use Type::Tiny for your type constraints over other options. Type::Tiny exposed a better meta data interface which allows us to do more and better types of introspection driving tests and debugging.</p> <h3>Consumes('...')</h3>
<p>Matches the current action against the content-type of the request. Typically this is used when the request is a POST or PUT and you want to restrict the submitted content type. For example, you might have an HTML for that either returns classic url encoded form data, or JSON when Javascript is enabled. In this case you may wish to match either incoming type to one of two different actions, for properly processing.</p>
<p>Examples:</p>

<pre>    sub is_json       : Chained('start') Consumes('application/json') { ... }
    sub is_urlencoded : Chained('start') Consumes('application/x-www-form-urlencoded') { ... }
    sub is_multipart  : Chained('start') Consumes('multipart/form-data') { ... }
</pre>
<p>To reduce boilerplate, we include the following content type shortcuts:</p>
<p>Examples</p>

<pre>      sub is_json       : Chained('start') Consume(JSON) { ... }
      sub is_urlencoded : Chained('start') Consumes(UrlEncoded) { ... }
      sub is_multipart  : Chained('start') Consumes(Multipart) { ... }
</pre>
<p>You may specify more than one match:</p>

<pre>      sub is_more_than_one
        : Chained('start')
        : Consumes('application/x-www-form-urlencoded')
        : Consumes('multipart/form-data')
      sub is_more_than_one
        : Chained('start')
        : Consumes(UrlEncoded)
        : Consumes(Multipart)
</pre>
<p>Since it is a common case the shortcut &quot;HTMLForm&quot; matches both 'application/x-www-form-urlencoded' and 'multipart/form-data'. Here's the full list of available shortcuts:</p>

<pre>    JSON =&gt; 'application/json',
    JS =&gt; 'application/javascript',
    PERL =&gt; 'application/perl',
    HTML =&gt; 'text/html',
    XML =&gt; 'text/XML',
    Plain =&gt; 'text/plain',
    UrlEncoded =&gt; 'application/x-www-form-urlencoded',
    Multipart =&gt; 'multipart/form-data',
    HTMLForm =&gt; ['application/x-www-form-urlencoded','multipart/form-data'],
</pre>
<p>Please keep in mind that when dispatching, Catalyst will match the first most relevant case, so if you use the &quot;Consumes&quot; attribute, you should place your most accurate matches early in the Chain, and your 'catchall' actions last.</p>
<p>See Catalyst::ActionRole::ConsumesContent for more.</p> <h3>Scheme(...)</h3>
<p>Allows you to specify a URI scheme for the action or action chain. For example you can required that a given path be &quot;https&quot; or that it is a websocket endpoint &quot;ws&quot; or &quot;wss&quot;. For an action chain you may currently only have one defined Scheme.</p>

<pre>    package MyApp::Controller::Root;
    use base 'Catalyst::Controller';
    sub is_http :Path(scheme) Scheme(http) Args(0) {
      my ($self, $c) = @_;
      $c-&gt;response-&gt;body(&quot;is_http&quot;);
    }
    sub is_https :Path(scheme) Scheme(https) Args(0)  {
      my ($self, $c) = @_;
      $c-&gt;response-&gt;body(&quot;is_https&quot;);
    }
</pre>
<p>In the above example http://localhost/root/scheme would match the first action (is_http) but https://localhost/root/scheme would match the second.</p>
<p>As an added benefit, if an action or action chain defines a Scheme, when using $c-&gt;uri_for the scheme of the generated URL will use what you define in the action or action chain (the current behavior is to set the scheme based on the current incoming request). This makes it easier to use uri_for on websites where some paths are secure and others are not. You may also use this to other schemes like websockets.</p>
<p>See Catalyst::ActionRole::Scheme for more.</p> <h2>OPTIONAL METHODS</h2> <h3>_parse_[$name]_attr</h3>
<p>Allows you to customize parsing of subroutine attributes.</p>

<pre>    sub myaction1 :Path TwoArgs { ... }
    sub _parse_TwoArgs_attr {
      my ( $self, $c, $name, $value ) = @_;
      # $self -&gt; controller instance
      #
      return(Args =&gt; 2);
    }
</pre>
<p>Please note that this feature does not let you actually assign new functions to actions via subroutine attributes, but is really more for creating useful aliases to existing core and extended attributes, and transforms based on existing information (like from configuration). Code for actually doing something meaningful with the subroutine attributes will be located in the Catalyst::Action classes (or your subclasses), Catalyst::Dispatcher and in subclasses of Catalyst::DispatchType. Remember these methods only get called basically once when the application is starting, not per request!</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

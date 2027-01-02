---
title: "Catalyst::DispatchType::Chained(3)"
name: "catalyst-dispatchtype-chained"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-chained/"
description: "Catalyst::DispatchType::Chained – Path Part DispatchType"
---

<p>Catalyst::DispatchType::Chained – Path Part DispatchType</p> <h2>SYNOPSIS</h2>
<p>Path part matching, allowing several actions to sequentially take care of processing a request:</p><pre><code>  #   root action - captures one argument after it
  sub foo_setup : Chained('/') PathPart('foo') CaptureArgs(1) {
      my ( $self, $c, $foo_arg ) = @_;
      ...
  }
  #   child action endpoint - takes one argument
  sub bar : Chained('foo_setup') Args(1) {
      my ( $self, $c, $bar_arg ) = @_;
      ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>Dispatch type managing default behaviour. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>METHODS</h2> <h3>$self-&gt;list($c)</h3>
<p>Debug output for Path Part dispatch points</p> <h3>$self-&gt;match( $c, $path )</h3>
<p>Calls &quot;recurse_match&quot; to see if a chain matches the $path.</p> <h3>$self-&gt;recurse_match( $c, $parent, \@path_parts )</h3>
<p>Recursive search for a matching chain.</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>Calls register_path for every Path attribute for the given $action.</p> <h3>$self-&gt;uri_for_action($action, $captures)</h3>
<p>Get the URI part for the action, using $captures to fill the capturing parts.</p> <h3>$c-&gt;expand_action($action)</h3>
<p>Return a list of actions that represents a chained action. See Catalyst::Dispatcher for more info. You probably want to use the expand_action it provides rather than this directly.</p> <h2>USAGE</h2> <h3>Introduction</h3>
<p>The &quot;Chained&quot; attribute allows you to chain public path parts together by their private names. A chain part's path can be specified with &quot;PathPart&quot; and can be declared to expect an arbitrary number of arguments. The endpoint of the chain specifies how many arguments it gets through the &quot;Args&quot; attribute. :Args(0) would be none at all, &quot;:Args&quot; without an integer would be unlimited. The path parts that aren't endpoints are using &quot;CaptureArgs&quot; to specify how many parameters they expect to receive. As an example setup:</p>

<pre>  package MyApp::Controller::Greeting;
  use base qw/ Catalyst::Controller /;
  #   this is the beginning of our chain
  sub hello : PathPart('hello') Chained('/') CaptureArgs(1) {
      my ( $self, $c, $integer ) = @_;
      $c-&gt;stash-&gt;{ message } = &quot;Hello &quot;;
      $c-&gt;stash-&gt;{ arg_sum } = $integer;
  }
  #   this is our endpoint, because it has no :CaptureArgs
  sub world : PathPart('world') Chained('hello') Args(1) {
      my ( $self, $c, $integer ) = @_;
      $c-&gt;stash-&gt;{ message } .= &quot;World!&quot;;
      $c-&gt;stash-&gt;{ arg_sum } += $integer;
      $c-&gt;response-&gt;body( join &quot;&lt;br/&gt;\n&quot; =&gt;
          $c-&gt;stash-&gt;{ message }, $c-&gt;stash-&gt;{ arg_sum } );
  }
</pre>
<p>The debug output provides a separate table for chained actions, showing the whole chain as it would match and the actions it contains. Here's an example of the startup output with our actions above:</p>

<pre>  ...
  [debug] Loaded Path Part actions:
  .-----------------------+------------------------------.
  | Path Spec             | Private                      |
  +-----------------------+------------------------------+
  | /hello/*/world/*      | /greeting/hello (1)          |
  |                       | =&gt; /greeting/world           |
  '-----------------------+------------------------------'
  ...
</pre>
<p>As you can see, Catalyst only deals with chains as whole paths and builds one for each endpoint, which are the actions with &quot;:Chained&quot; but without &quot;:CaptureArgs&quot;.</p>
<p>Let's assume this application gets a request at the path &quot;/hello/23/world/12&quot;. What happens then? First, Catalyst will dispatch to the &quot;hello&quot; action and pass the value 23 as an argument to it after the context. It does so because we have previously used :CaptureArgs(1) to declare that it has one path part after itself as its argument. We told Catalyst that this is the beginning of the chain by specifying :Chained('/'). Also note that instead of saying :PathPart('hello') we could also just have said &quot;:PathPart&quot;, as it defaults to the name of the action.</p>
<p>After &quot;hello&quot; has run, Catalyst goes on to dispatch to the &quot;world&quot; action. This is the last action to be called: Catalyst knows this is an endpoint because we did not specify a &quot;:CaptureArgs&quot; attribute. Nevertheless we specify that this action expects an argument, but at this point we're using :Args(1) to do that. We could also have said &quot;:Args&quot; or left it out altogether, which would mean this action would get all arguments that are there. This action's &quot;:Chained&quot; attribute says &quot;hello&quot; and tells Catalyst that the &quot;hello&quot; action in the current controller is its parent.</p>
<p>With this we have built a chain consisting of two public path parts. &quot;hello&quot; captures one part of the path as its argument, and also specifies the path root as its parent. So this part is &quot;/hello/$arg&quot;. The next part is the endpoint &quot;world&quot;, expecting one argument. It sums up to the path part &quot;world/$arg&quot;. This leads to a complete chain of &quot;/hello/$arg/world/$arg&quot; which is matched against the requested paths.</p>
<p>This example application would, if run and called by e.g. &quot;/hello/23/world/12&quot;, set the stash value &quot;message&quot; to &quot;Hello&quot; and the value &quot;arg_sum&quot; to &quot;23&quot;. The &quot;world&quot; action would then append &quot;World!&quot; to &quot;message&quot; and add 12 to the stash's &quot;arg_sum&quot; value. For the sake of simplicity no view is shown. Instead we just put the values of the stash into our body. So the output would look like:</p>

<pre>  Hello World!
  35
</pre>
<p>And our test server would have given us this debugging output for the request:</p>

<pre>  ...
  [debug] &quot;GET&quot; request for &quot;hello/23/world/12&quot; from &quot;127.0.0.1&quot;
  [debug] Path is &quot;/greeting/world&quot;
  [debug] Arguments are &quot;12&quot;
  [info] Request took 0.164113s (6.093/s)
  .------------------------------------------+-----------.
  | Action                                   | Time      |
  +------------------------------------------+-----------+
  | /greeting/hello                          | 0.000029s |
  | /greeting/world                          | 0.000024s |
  '------------------------------------------+-----------'
  ...
</pre>
<p>What would be common uses of this dispatch technique? It gives the possibility to split up logic that contains steps that each depend on each other. An example would be, for example, a wiki path like &quot;/wiki/FooBarPage/rev/23/view&quot;. This chain can be easily built with these actions:</p>

<pre>  sub wiki : PathPart('wiki') Chained('/') CaptureArgs(1) {
      my ( $self, $c, $page_name ) = @_;
      #  load the page named $page_name and put the object
      #  into the stash
  }
  sub rev : PathPart('rev') Chained('wiki') CaptureArgs(1) {
      my ( $self, $c, $revision_id ) = @_;
      #  use the page object in the stash to get at its
      #  revision with number $revision_id
  }
  sub view : PathPart Chained('rev') Args(0) {
      my ( $self, $c ) = @_;
      #  display the revision in our stash. Another option
      #  would be to forward a compatible object to the action
      #  that displays the default wiki pages, unless we want
      #  a different interface here, for example restore
      #  functionality.
  }
</pre>
<p>It would now be possible to add other endpoints, for example &quot;restore&quot; to restore this specific revision as the current state.</p>
<p>You don't have to put all the chained actions in one controller. The specification of the parent through &quot;:Chained&quot; also takes an absolute action path as its argument. Just specify it with a leading &quot;/&quot;.</p>
<p>If you want, for example, to have actions for the public paths &quot;/foo/12/edit&quot; and &quot;/foo/12&quot;, just specify two actions with :PathPart('foo') and :Chained('/'). The handler for the former path needs a :CaptureArgs(1) attribute and a endpoint with :PathPart('edit') and :Chained('foo'). For the latter path give the action just a :Args(1) to mark it as endpoint. This sums up to this debugging output:</p>

<pre>  ...
  [debug] Loaded Path Part actions:
  .-----------------------+------------------------------.
  | Path Spec             | Private                      |
  +-----------------------+------------------------------+
  | /foo/*                | /controller/foo_view         |
  | /foo/*/edit           | /controller/foo_load (1)     |
  |                       | =&gt; /controller/edit          |
  '-----------------------+------------------------------'
  ...
</pre>
<p>Here's a more detailed specification of the attributes belonging to &quot;:Chained&quot;:</p> <h3>Attributes</h3>
<dl> 
<dt>PathPart</dt> 
<dd>Sets the name of this part of the chain. If it is specified without arguments, it takes the name of the action as default. So basically &quot;sub foo :PathPart&quot; and &quot;sub foo :PathPart('foo')&quot; are identical. This can also contain slashes to bind to a deeper level. An action with &quot;sub bar :PathPart('foo/bar') :Chained('/')&quot; would bind to &quot;/foo/bar/...&quot;. If you don't specify &quot;:PathPart&quot; it has the same effect as using &quot;:PathPart&quot;, it would default to the action name.</dd> 
<dt>PathPrefix</dt> 
<dd>Sets PathPart to the path_prefix of the current controller.</dd> 
<dt>Chained</dt> 
<dd>Has to be specified for every child in the chain. Possible values are absolute and relative private action paths or a single slash &quot;/&quot; to tell Catalyst that this is the root of a chain. The attribute &quot;:Chained&quot; without arguments also defaults to the &quot;/&quot; behavior. Relative action paths may use &quot;../&quot; to refer to actions in parent controllers. <p>Because you can specify an absolute path to the parent action, it doesn't matter to Catalyst where that parent is located. So, if your design requests it, you can redispatch a chain through any controller or namespace you want.</p> <p>Another interesting possibility gives :Chained('.'), which chains itself to an action with the path of the current controller's namespace. For example:</p>  <pre>  #   in MyApp::Controller::Foo
  sub bar : Chained CaptureArgs(1) { ... }
  #   in MyApp::Controller::Foo::Bar
  sub baz : Chained('.') Args(1) { ... }
    </pre> <p>This builds up a chain like &quot;/bar/*/baz/*&quot;. The specification of &quot;.&quot; as the argument to Chained here chains the &quot;baz&quot; action to an action with the path of the current controller namespace, namely &quot;/foo/bar&quot;. That action chains directly to &quot;/&quot;, so the &quot;/bar/*/baz/*&quot; chain comes out as the end product.</p> </dd> 
<dt>ChainedParent</dt> 
<dd>Chains an action to another action with the same name in the parent controller. For Example:  <pre>  # in MyApp::Controller::Foo
  sub bar : Chained CaptureArgs(1) { ... }
  # in MyApp::Controller::Foo::Bar
  sub bar : ChainedParent Args(1) { ... }
    </pre> <p>This builds a chain like &quot;/bar/*/bar/*&quot;.</p> </dd> 
<dt>CaptureArgs</dt> 
<dd>Must be specified for every part of the chain that is not an endpoint. With this attribute Catalyst knows how many of the following parts of the path (separated by &quot;/&quot;) this action wants to capture as its arguments. If it doesn't expect any, just specify :CaptureArgs(0). The captures get passed to the action's @_ right after the context, but you can also find them as array references in &quot;$c-&gt;request-&gt;captures-&gt;[$level]&quot;. The $level is the level of the action in the chain that captured the parts of the path. <p>An action that is part of a chain (that is, one that has a &quot;:Chained&quot; attribute) but has no &quot;:CaptureArgs&quot; attribute is treated by Catalyst as a chain end.</p> <p>Allowed values for CaptureArgs is a single integer (<b>CaptureArgs</b>(2), meaning two allowed) or you can declare a Moose, MooseX::Types or Type::Tiny named constraint such as CaptureArgs(Int,Str) would require two args with the first being a Integer and the second a string. You may declare your own custom type constraints and import them into the controller namespace:</p>  <pre>    package MyApp::Controller::Root;
    use Moose;
    use MooseX::MethodAttributes;
    use MyApp::Types qw/Int/;
    extends 'Catalyst::Controller';
    sub chain_base :Chained(/) CaptureArgs(1) { }
      sub any_priority_chain :Chained(chain_base) PathPart('') Args(1) { }
      sub int_priority_chain :Chained(chain_base) PathPart('') Args(Int) { }
    </pre> <p>If you use a reference type constraint in CaptureArgs, it must be a type like Tuple in Types::Standard that allows us to determine the number of args to match. Otherwise this will raise an error during startup.</p> <p>See Catalyst::RouteMatching for more.</p> </dd> 
<dt>Args</dt> 
<dd>By default, endpoints receive the rest of the arguments in the path. You can tell Catalyst through &quot;:Args&quot; explicitly how many arguments your endpoint expects, just like you can with &quot;:CaptureArgs&quot;. Note that this also affects whether this chain is invoked on a request. A chain with an endpoint specifying one argument will only match if exactly one argument exists in the path. <p>You can specify an exact number of arguments like :Args(3), including 0. If you just say &quot;:Args&quot; without any arguments, it is the same as leaving it out altogether: The chain is matched regardless of the number of path parts after the endpoint.</p> <p>Just as with &quot;:CaptureArgs&quot;, the arguments get passed to the action in @_ after the context object. They can also be reached through &quot;$c-&gt;request-&gt;arguments&quot;.</p> <p>You should see 'Args' in Catalyst::Controller for more details on using type constraints in your Args declarations.</p> </dd>
</dl> <h3>Auto actions, dispatching and forwarding</h3>
<p>Note that the list of &quot;auto&quot; actions called depends on the private path of the endpoint of the chain, not on the chained actions way. The &quot;auto&quot; actions will be run before the chain dispatching begins. In every other aspect, &quot;auto&quot; actions behave as documented.</p>
<p>The &quot;forward&quot;ing to other actions does just what you would expect. i.e. only the target action is run. The actions that that action is chained to are not run. If you &quot;detach&quot; out of a chain, the rest of the chain will not get called after the &quot;detach&quot;.</p> <h3>match_captures</h3>
<p>A method which can optionally be implemented by actions to stop chain matching.</p>
<p>See Catalyst::Action for further details.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

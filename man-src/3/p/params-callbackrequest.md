---
title: "Params::CallbackRequest(3)"
name: "params-callbackrequest"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-callbackrequest/"
description: "Params::CallbackRequest – Functional and object-oriented callback architecture"
---

<p>Params::CallbackRequest – Functional and object-oriented callback architecture</p> <h2>SYNOPSIS</h2>
<p>Functional parameter-triggered callbacks:</p><pre><code>  use strict;
  use Params::CallbackRequest;
  # Create a callback function.
  sub calc_time {
      my $cb = shift;
      my $params = $cb-&gt;params;
      my $val = $cb-&gt;value;
      $params-&gt;{my_time} = localtime($val || time);
  }
  # Set up a callback request object.
  my $cb_request = Params::CallbackRequest-&gt;new(
      callbacks =&gt; [ { cb_key  =&gt; 'calc_time',
                       pkg_key =&gt; 'myCallbacker',
                       cb      =&gt; \&amp;calc_time } ]
  );
  # Request callback execution.
  my %params = ('myCallbacker|calc_time_cb' =&gt; 1);
  $cb_request-&gt;request(\%params);
  # Demonstrate the result.
  print "The time is $params{my_time}\n";</code></pre><p>Or, in a subclass of Params::Callback:</p><pre><code>  package MyApp::Callback;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'myCallbacker' );
  # Set up a callback method.
  sub calc_time : Callback {
      my $self = shift;
      my $params = $self-&gt;request_params;
      my $val = $cb-&gt;value;
      $params-&gt;{my_time} = localtime($val || time);
  }</code></pre><p>And then, in your application:</p><pre><code>  # Load order is important here!
  use MyApp::Callback;
  use Params::CallbackRequest;
  my $cb_request = Params::Callback-&gt;new( cb_classes =&gt; [qw(myCallbacker)] );
  my %params = ('myCallbacker|calc_time_cb' =&gt; 1);
  $cb_request-&gt;request(\%params);
  print "The time is $params{my_time}\n";</code></pre><h2>DESCRIPTION</h2>
<p>Params::CallbackRequest provides functional and object-oriented callbacks to method and function parameters. Callbacks may be either code references provided to the &quot;new()&quot; constructor, or methods defined in subclasses of Params::Callback. Callbacks are triggered either for every call to the Params::CallbackRequest &quot;request()&quot; method, or by specially named keys in the parameters to &quot;request()&quot;.</p>
<p>The idea behind this module is to provide a sort of plugin architecture for Perl templating systems. Callbacks are triggered by the contents of a request to the Perl templating server, before the templating system itself executes. This approach allows you to carry out logical processing of data submitted from a form, to affect the contents of the request parameters before they're passed to the templating system for processing, and even to redirect or abort the request before the templating system handles it.</p> <h2>JUSTIFICATION</h2>
<p>Why would you want to do this? Well, there are a number of reasons. Some I can think of offhand include:</p>
<dl> 
<dt>Stricter separation of logic from presentation</dt> 
<dd>While some Perl templating systems enforce separation of application logic from presentation (e.g., TT, HTML::Template), others do not (e.g., HTML::Mason, Apache::ASP). Even in the former case, application logic is often put into scripts that are executed alongside the presentation templates, and loaded on-demand under mod_perl. By moving the application logic into Perl modules and then directing the templating system to execute that code as callbacks, you obviously benefit from a cleaner separation of application logic and presentation.</dd> 
<dt>Widgitization</dt> 
<dd>Thanks to their ability to preprocess parameters, callbacks enable developers to develop easier-to-use, more dynamic widgets that can then be used in any and all templating systems. For example, a widget that puts many related fields into a form (such as a date selection widget) can have its fields preprocessed by a callback (for example, to properly combine the fields into a unified date parameter) before the template that responds to the form submission gets the data. See Params::Callback for an example solution for this very problem.</dd> 
<dt>Shared Memory</dt> 
<dd>If you run your templating system under mod_perl, callbacks are just Perl subroutines in modules loaded at server startup time. Thus the memory they consume is all in the Apache parent process, and shared by the child processes. For code that executes frequently, this can be much less resource-intensive than code in templates, since templates are loaded separately in each Apache child process on demand.</dd> 
<dt>Performance</dt> 
<dd>Since they're executed before the templating architecture does much processing, callbacks have the opportunity to short-circuit the template processing by doing something else. A good example is redirection. Often the application logic in callbacks does its thing and then redirects the user to a different page. Executing the redirection in a callback eliminates a lot of extraneous processing that would otherwise be executed before the redirection, creating a snappier response for the user.</dd> 
<dt>Testing</dt> 
<dd>Templating system templates are not easy to test via a testing framework such as Test::Harness. Subroutines in modules, on the other hand, are fully testable. This means that you can write tests in your application test suite to test your callback subroutines.</dd>
</dl>
<p>And if those aren't enough reasons, then just consider this: Callbacks are just <i>way cool.</i></p> <h2>USAGE</h2>
<p>Params::CallbackRequest supports two different types of callbacks: those triggered by a specially named parameter keys, and those executed for every request.</p> <h3>Parameter-Triggered Callbacks</h3>
<p>Parameter-triggered callbacks are triggered by specially named parameter keys. These keys are constructed as follows: The package name followed by a pipe character (&quot;|&quot;), the callback key with the string &quot;_cb&quot; appended to it, and finally an optional priority number at the end. For example, if you specified a callback with the callback key &quot;save&quot; and the package key &quot;world&quot;, a callback field might be specified like this:</p>

<pre>  my $params = { &quot;world|save_cb&quot; =&gt; 'Save World' };
</pre>
<p>When the parameters hash $params is passed to Params::CallbackRequest's &quot;request()&quot; method, the &quot;world|save_cb&quot; parameter would trigger the callback associated with the &quot;save&quot; callback key in the &quot;world&quot; package. If such a callback hasn't been configured, then Params::CallbackRequest will throw a Params::CallbackRequest::Exceptions::InvalidKey exception. Here's how to configure a functional callback when constructing your Params::CallbackRequest object so that that doesn't happen:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( callbacks =&gt; [ { pkg_key =&gt; 'world',
                       cb_key  =&gt; 'save',
                       cb      =&gt; \&amp;My::World::save } ] );
</pre>
<p>With this configuration, the &quot;world|save_cb&quot; parameter key will trigger the execution of the &quot;My::World::save()&quot; subroutine during a callback request:</p>

<pre>  # Execute parameter-triggered callback.
  $cb_request-&gt;request($params);
</pre>
<p><i>Functional Callback Subroutines</i></p>
<p>Functional callbacks use a code reference for parameter-triggered callbacks, and Params::CallbackRequest executes them with a single argument, a Params::Callback object. Thus, a callback subroutine will generally look something like this:</p>

<pre>  sub foo {
      my $cb = shift;
      # Do stuff.
  }
</pre>
<p>The Params::Callback object provides accessors to data relevant to the callback, including the callback key, the package key, and the parameter hash. It also includes an &quot;abort()&quot; method. See the Params::Callback documentation for all the goodies.</p>
<p>Note that Params::CallbackRequest installs an exception handler during the execution of callbacks, so if any of your callback subroutines &quot;die&quot;, Params::CallbackRequest will throw an Params::Callback::Exception::Execution exception. If your callback subroutines throw their own exception objects, Params::CallbackRequest will simply rethrow them. If you don't like this configuration, use the &quot;exception_handler&quot; parameter to &quot;new()&quot; to install your own exception handler.</p>
<p><i>Object-Oriented Callback Methods</i></p>
<p>Object-oriented callback methods, which are supported under Perl 5.6 or later, are defined in subclasses of Params::Callback, and identified by attributes in their declarations. Unlike functional callbacks, callback methods are not called with a Params::Callback object, but with an instance of the callback subclass. These classes inherit all the goodies provided by Params::Callback, so you can essentially use their instances exactly as you would use the Params::Callback object in functional callback subroutines. But because they're subclasses, you can add your own methods and attributes. See Params::Callback for all the gory details on subclassing, along with a few examples. Generally, callback methods will look like this:</p>

<pre>  sub foo : Callback {
      my $self = shift;
      # Do stuff.
  }
</pre>
<p>As with functional callback subroutines, method callbacks are executed with a custom exception handler. Again, see the &quot;exception_handler&quot; parameter to install your own exception handler.</p>
<p><b>Note:</b> Under mod_perl, it's important that you &quot;use&quot; any and all Params::Callback subclasses <i>before</i> you &quot;use Params::CallbackRequest&quot;. This is to get around an issue with identifying the names of the callback methods in mod_perl. Read the comments in the Params::Callback source code if you're interested in learning more.</p>
<p><i>The Package Key</i></p>
<p>The use of the package key is a convenience so that a system with many functional callbacks can use callbacks with the same keys but in different packages. The idea is that the package key will uniquely identify the module in which each callback subroutine is found, but it doesn't necessarily have to be so. Use the package key any way you wish, or not at all:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( callbacks =&gt; [ { cb_key  =&gt; 'save',
                       cb      =&gt; \&amp;My::World::save } ] );
</pre>
<p>But note that if you don't specify the package key, you'll still need to provide one in the parameter hash passed to &quot;request()&quot;. By default, that key is &quot;DEFAULT&quot;. Such a callback parameter would then look like this:</p>

<pre>  my $params = { &quot;DEFAULT|save_cb&quot; =&gt; 'Save World' };
</pre>
<p>If you don't like the &quot;DEFAULT&quot; package name, you can set an alternative default using the &quot;default_pkg_name&quot; parameter to &quot;new()&quot;:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( callbacks        =&gt; [ { cb_key  =&gt; 'save',
                              cb      =&gt; \&amp;My::World::save } ],
      default_pkg_name =&gt; 'MyPkg' );
</pre>
<p>Then, of course, any callbacks without a specified package key of their own must then use the custom default:</p>

<pre>  my $params = { &quot;MyPkg|save_cb&quot; =&gt; 'Save World' };
  $cb_request-&gt;request($params);
</pre>
<p><i>The Class Key</i></p>
<p>The class key is essentially a synonym for the package key, but applies more directly to object-oriented callbacks. The difference is mainly that it corresponds to an actual class, and that all Params::Callback subclasses are <i>required</i> to have a class key; it's not optional as it is with functional callbacks. The class key may be declared in your Params::Callback subclass like so:</p>

<pre>  package MyApp::CallbackHandler;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyCBHandler' );
</pre>
<p>The class key can also be declared by implementing a &quot;CLASS_KEY&quot; subroutine, like so:</p>

<pre>  package MyApp::CallbackHandler;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass;
  use constant CLASS_KEY =&gt; 'MyCBHandler';
</pre>
<p>If no class key is explicitly defined, Params::Callback will use the subclass name, instead. In any event, the &quot;register_callback()&quot; method <b>must</b> be called to register the subclass with Params::Callback. See the Params::Callback documentation for complete details.</p>
<p><i>Priority</i></p>
<p>Sometimes one callback is more important than another. For example, you might rely on the execution of one callback to set up variables needed by another. Since you can't rely on the order in which callbacks are executed (the parameters are passed via a hash, and the processing of a hash is, of course, unordered), you need a method of ensuring that the setup callback executes first.</p>
<p>In such a case, you can set a higher priority level for the setup callback than for callbacks that depend on it. For functional callbacks, you can do it like this:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( callbacks        =&gt; [ { cb_key   =&gt; 'setup',
                              priority =&gt; 3,
                              cb       =&gt; \&amp;setup },
                            { cb_key   =&gt; 'save',
                              cb       =&gt; \&amp;save }
                          ] );
</pre>
<p>For object-oriented callbacks, you can define the priority right in the callback method declaration:</p>

<pre>  sub setup : Callback( priority =&gt; 3 ) {
      my $self = shift;
      # ...
  }
  sub save : Callback {
      my $self = shift;
      # ...
  }
</pre>
<p>In these examples, the &quot;setup&quot; callback has been configured with a priority level of &quot;3&quot;. This ensures that it will always execute before the &quot;save&quot; callback, which has the default priority of &quot;5&quot;. Obviously, this is true regardless of the order of the fields in the hash:</p>

<pre>  my $params = { &quot;DEFAULT|save_cb&quot;  =&gt; 'Save World',
                 &quot;DEFAULT|setup_cb&quot; =&gt; 1 };
</pre>
<p>In this configuration, the &quot;setup&quot; callback will always execute first because of its higher priority.</p>
<p>Although the &quot;save&quot; callback got the default priority of &quot;5&quot;, this too can be customized to a different priority level via the &quot;default_priority&quot; parameter to &quot;new()&quot; for functional callbacks and the &quot;default_priority&quot; to the class declaration for object-oriented callbacks. For example, this functional callback configuration:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( callbacks        =&gt; [ { cb_key   =&gt; 'setup',
                              priority =&gt; 3,
                              cb       =&gt; \&amp;setup },
                            { cb_key   =&gt; 'save',
                              cb       =&gt; \&amp;save }
                          ],
      default_priority =&gt; 2 );
</pre>
<p>Or this Params::Callback subclass declaration:</p>

<pre>  package MyApp::CallbackHandler;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass( class_key        =&gt; 'MyCBHandler',
                                  default_priority =&gt; 2 );
</pre>
<p>Will cause the &quot;save&quot; callback to always execute before the &quot;setup&quot; callback, since its priority level will default to &quot;2&quot;.</p>
<p>In addition, the priority level can be overridden via the parameter key itself by appending a priority level to the end of the key name. Hence, this example:</p>

<pre>  my $params = { &quot;DEFAULT|save_cb2&quot; =&gt; 'Save World',
                 &quot;DEFAULT|setup_cb&quot; =&gt; 1 };
</pre>
<p>Causes the &quot;save&quot; callback to execute before the &quot;setup&quot; callback by overriding the &quot;save&quot; callback's priority to level &quot;2&quot;. Of course, any other parameter key that triggers the &quot;save&quot; callback without a priority override will still execute the &quot;save&quot; callback at its configured level.</p> <h3>Request Callbacks</h3>
<p>Request callbacks come in two flavors: those that execute before the parameter-triggered callbacks, and those that execute after the parameter-triggered callbacks. Functional request callbacks may be specified via the &quot;pre_callbacks&quot; and &quot;post_callbacks&quot; parameters to &quot;new()&quot;, respectively:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( pre_callbacks  =&gt; [ \&amp;translate, \&amp;foobarate ],
      post_callbacks =&gt; [ \&amp;escape, \&amp;negate ] );
</pre>
<p>Object-oriented request callbacks may be declared via the &quot;PreCallback&quot; and &quot;PostCallback&quot; method attributes, like so:</p>

<pre>  sub translate : PreCallback { ... }
  sub foobarate : PreCallback { ... }
  sub escape : PostCallback { ... }
  sub negate : PostCallback { ... }
</pre>
<p>In these examples, the &quot;translate()&quot; and &quot;foobarate()&quot; subroutines or methods will execute (in that order) before any parameter-triggered callbacks are executed (none will be in these examples, since none are specified).</p>
<p>Conversely, the &quot;escape()&quot; and &quot;negate()&quot; subroutines or methods will be executed (in that order) after all parameter-triggered callbacks have been executed. And regardless of what parameter-triggered callbacks may be triggered, the request callbacks will always be executed for <i>every</i> request (unless an exception is thrown by an earlier callback).</p>
<p>Although they may be used for different purposes, the &quot;pre_callbacks&quot; and &quot;post_callbacks&quot; functional callback code references expect the same argument as parameter-triggered functional callbacks: a Params::Callback object:</p>

<pre>  sub foo {
      my $cb = shift;
      # Do your business here.
  }
</pre>
<p>Similarly, object-oriented request callback methods will be passed an object of the class defined in the class key portion of the callback trigger -- either an object of the class in which the callback is defined, or an object of a subclass:</p>

<pre>  sub foo : PostCallback {
      my $self = shift;
      # ...
  }
</pre>
<p>Of course, the attributes of the Params::Callback or subclass object will be different than in parameter-triggered callbacks. For example, the &quot;priority&quot;, &quot;pkg_key&quot;, and &quot;cb_key&quot; attributes will naturally be undefined. It will, however, be the same instance of the object passed to all other functional callbacks -- or to all other class callbacks with the same class key -- in a single request.</p>
<p>Like the parameter-triggered callbacks, request callbacks run under the nose of a custom exception handler, so if any of them &quot;die&quot;s, an Params::Callback::Exception::Execution exception will be thrown. Use the &quot;exception_handler&quot; parameter to &quot;new()&quot; if you don't like this.</p> <h2>INTERFACE</h2> <h3>Parameters To The &quot;new()&quot; Constructor</h3>
<p>Params::CallbackRequest supports a number of its own parameters to the &quot;new()&quot; constructor (though none of them, sadly, trigger callbacks). The parameters to &quot;new()&quot; are as follows:</p>
<dl> 
<dt>&quot;callbacks&quot;</dt> 
<dd>Parameter-triggered functional callbacks are configured via the &quot;callbacks&quot; parameter. This parameter is an array reference of hash references, and each hash reference specifies a single callback. The supported keys in the callback specification hashes are:</dd>
</dl> <dl> 
<dt>&quot;cb_key&quot;</dt> 
<dd>Required. A string that, when found in a properly-formatted parameter hash key, will trigger the execution of the callback.</dd> 
<dt>&quot;cb&quot;</dt> 
<dd>Required. A reference to the Perl subroutine that will be executed when the &quot;cb_key&quot; has been found in a parameter hash passed to &quot;request()&quot;. Each code reference should expect a single argument: a Params::Callback object. The same instance of a Params::Callback object will be used for all functional callbacks in a single call to &quot;request()&quot;.</dd> 
<dt>&quot;pkg_key&quot;</dt> 
<dd>Optional. A key to uniquely identify the package in which the callback subroutine is found. This parameter is useful in systems with many callbacks, where developers may wish to use the same &quot;cb_key&quot; for different subroutines in different packages. The default package key may be set via the &quot;default_pkg_key&quot; parameter to &quot;new()&quot;.</dd> 
<dt>&quot;priority&quot;</dt> 
<dd>Optional. Indicates the level of priority of a callback. Some callbacks are more important than others, and should be executed before the others. Params::CallbackRequest supports priority levels ranging from &quot;0&quot; (highest priority) to &quot;9&quot; (lowest priority). The default priority for functional callbacks may be set via the &quot;default_priority&quot; parameter.</dd>
</dl> 
<dl> 
<dt>&quot;pre_callbacks&quot;</dt> 
<dd>This parameter accepts an array reference of code references that should be executed for <i>every</i> call to &quot;request()&quot; <i>before</i> any parameter-triggered callbacks. They will be executed in the order in which they're listed in the array reference. Each code reference should expect a Params::Callback object as its sole argument. The same instance of a Params::Callback object will be used for all functional callbacks in a single call to &quot;request()&quot;. Use pre-parameter-triggered request callbacks when you want to do something with the parameters submitted for every call to &quot;request()&quot;, such as convert character sets.</dd> 
<dt>&quot;post_callbacks&quot;</dt> 
<dd>This parameter accepts an array reference of code references that should be executed for <i>every</i> call to &quot;request()&quot; <i>after</i> all parameter-triggered callbacks have been called. They will be executed in the order in which they're listed in the array reference. Each code reference should expect a Params::Callback object as its sole argument. The same instance of a Params::Callback object will be used for all functional callbacks in a single call to &quot;request()&quot;. Use post-parameter-triggered request callbacks when you want to do something with the parameters submitted for every call to &quot;request()&quot;, such as encode or escape their values for presentation.</dd> 
<dt>&quot;cb_classes&quot;</dt> 
<dd>An array reference listing the class keys of all of the Params::Callback subclasses containing callback methods that you want included in your Params::CallbackRequest object. Alternatively, the &quot;cb_classes&quot; parameter may simply be the word &quot;ALL&quot;, in which case <i>all</i> Params::Callback subclasses will have their callback methods registered with your Params::CallbackRequest object. See the Params::Callback documentation for details on creating callback classes and methods. <p><b>Note:</b> In a mod_perl environment, be sure to &quot;use Params::CallbackRequest&quot; <i>only</i> after you've &quot;use&quot;d all of the Params::Callback subclasses you need or else you won't be able to use their callback methods.</p> </dd> 
<dt>&quot;default_priority&quot;</dt> 
<dd>The priority level at which functional callbacks will be executed. Does not apply to object-oriented callbacks. This value will be used in each hash reference passed via the &quot;callbacks&quot; parameter to &quot;new()&quot; that lacks a &quot;priority&quot; key. You may specify a default priority level within the range of &quot;0&quot; (highest priority) to &quot;9&quot; (lowest priority). If not specified, it defaults to &quot;5&quot;.</dd> 
<dt>&quot;default_pkg_key&quot;</dt> 
<dd>The default package key for functional callbacks. Does not apply to object-oriented callbacks. This value that will be used in each hash reference passed via the &quot;callbacks&quot; parameter to &quot;new()&quot; that lacks a &quot;pkg_key&quot; key. It can be any string that evaluates to a true value, and defaults to &quot;DEFAULT&quot; if not specified.</dd> 
<dt>&quot;ignore_nulls&quot;</dt> 
<dd>By default, Params::CallbackRequest will execute all callbacks triggered by parameter hash keys. However, in many situations it may be desirable to skip any callbacks that have no value for the callback field. One can do this by simply checking &quot;$cbh-&gt;value&quot; in the callback, but if you need to disable the execution of all parameter-triggered callbacks when the callback parameter value is undefined or the null string (''), pass the &quot;ignore_null&quot; parameter with a true value. It is set to a false value by default.</dd> 
<dt>&quot;leave_notes&quot;</dt> 
<dd>By default, Params::CallbackRequest will clear out the contents of the hash accessed via the &quot;notes()&quot; method just before returning from a call to &quot;request()&quot;. There may be some circumstances when it's desirable to allow the notes hash to persist beyond the duration of a a call to &quot;request()&quot;. For example, a templating architecture may wish to keep the notes around for the duration of the execution of a template request. In such cases, pass a true value to the &quot;leave_notes&quot; parameter, and use the &quot;clear_notes()&quot; method to manually clear out the notes hash at the appropriate point.</dd> 
<dt>&quot;exception_handler&quot;</dt> 
<dd>Params::CallbackRequest installs a custom exception handler during the execution of callbacks. This custom exception handler will simply rethrow any exception objects it comes across, but will throw a Params::Callback::Exception::Execution exception object if it is passed only a string value (such as is passed by &quot;die &quot;fool!&quot;&quot;). <p>But if you find that you're throwing your own exceptions in your callbacks, and want to handle them differently, pass the &quot;exception_handler&quot; parameter a code reference to do what you need.</p> </dd>
</dl> <h3>Instance Methods</h3>
<p>Params::CallbackRequest of course has several instance methods. I cover the most important, first.</p>
<p><i>request</i></p>

<pre>  $cb_request-&gt;request(\%params);
  # If you're in a mod_perl environment, pass in an Apache request object
  # to be passed to the Callback classes.
  $cb_request-&gt;request(\%params, apache_req =&gt; $r);
  # Or pass in argument to be passed to callback class constructors.
  $cb_request-&gt;request(\%params, @args);
</pre>
<p>Executes the callbacks specified when the Params::CallbackRequest object was created. It takes a single required argument, a hash reference of parameters. Any subsequent arguments are passed to the constructor for each callback class for which callbacks will be executed. By default, the only extra parameter supported by the Params::Callback base class is an Apache request object, which can be passed via the &quot;apache_req&quot; parameter. Returns the Params::CallbackRequest object on success, or the code passed to Params::Callback's &quot;abort()&quot; method if callback execution was aborted.</p>
<p>A single call to &quot;request()&quot; is referred to as a &quot;callback request&quot; (naturally!). First, all pre-request callbacks are executed. Then, any parameter-triggered callbacks triggered by the keys in the parameter hash reference passed as the sole argument are executed. And finally, all post-request callbacks are executed. &quot;request()&quot; returns the Params::CallbackRequest object on successful completion of the request.</p>
<p>Any callback that calls &quot;abort()&quot; on its Params::Callback object will prevent any other callbacks scheduled by the request to run subsequent to its execution from being executed (including post-request callbacks). Furthermore, any callback that &quot;die&quot;s or throws an exception will of course also prevent any subsequent callbacks from executing, and in addition must also be caught by the caller or the whole process will terminate:</p>

<pre>  eval { $cb_request-&gt;request(\%params) };
  if (my $err = $@) {
      # Handle exception.
  }
</pre>
<p><i>notes</i></p>

<pre>  $cb_request-&gt;notes($key =&gt; $value);
  my $val = $cb_request-&gt;notes($key);
  my $notes = $cb_request-&gt;notes;
</pre>
<p>The &quot;notes()&quot; method provides a place to store application data, giving developers a way to share data among multiple callbacks over the course of a call to &quot;request()&quot;. Any data stored here persists for the duration of the request unless the &quot;leave_notes&quot; parameter to &quot;new()&quot; has been passed a true value. In such cases, use &quot;clear_notes()&quot; to manually clear the notes.</p>
<p>Conceptually, &quot;notes()&quot; contains a hash of key-value pairs. &quot;notes($key, $value)&quot; stores a new entry in this hash. &quot;notes($key)&quot; returns a previously stored value. &quot;notes()&quot; without any arguments returns a reference to the entire hash of key-value pairs.</p>
<p>&quot;notes()&quot; is similar to the mod_perl method &quot;$r-&gt;pnotes()&quot;. The main differences are that this &quot;notes()&quot; can be used in a non-mod_perl environment, and that its lifetime is tied to the lifetime of the call to &quot;request()&quot; unless the &quot;leave_notes&quot; parameter is true.</p>
<p>For the sake of convenience, a shortcut to &quot;notes()&quot; is provide to callback code via the &quot;notes()&quot; method in Params::Callback.</p>
<p><i>clear_notes</i></p>

<pre>  $cb_request-&gt;clear_notes;
</pre>
<p>Use this method to clear out the notes hash. Most useful when the &quot;leave_notes&quot; parameter to &quot;new()&quot; has been set to at true value and you need to manage the clearing of notes yourself. This method is specifically designed for a templating environment, where it may be advantageous for the templating architecture to allow the notes to persist beyond the duration of a call to &quot;request()&quot;, e.g., to keep them for the duration of a call to the templating architecture itself. See MasonX::Interp::WithCallbacks for an example of this strategy.</p> <h3>Accessor Methods</h3>
<p>The properties &quot;default_priority&quot; and &quot;default_pkg_key&quot; have standard read-only accessor methods of the same name. For example:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new;
  my $default_priority = $cb_request-&gt;default_priority;
  my $default_pkg_key = $cb_request-&gt;default_pkg_key;
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Garth Webb implemented the original callbacks in Bricolage, based on an idea he borrowed from Paul Lindner's work with Apache::ASP. My thanks to them both for planting this great idea! This implementation is however completely independent of previous implementations.</p> <h2>SEE ALSO</h2>
<p>Params::Callback objects get passed as the sole argument to all functional callbacks, and offer access to data relevant to the callback. Params::Callback also defines the object-oriented callback interface, making its documentation a must-read for anyone who wishes to create callback classes and methods.</p>
<p>MasonX::Interp::WithCallbacks uses this module to provide a callback architecture for HTML::Mason.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/params-callbackrequest/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/params-callbackrequest/issues/&gt; or by sending mail to bug-params-callbackrequest@rt.cpan.org &lt;mailto:bug-params-callbackrequest@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Params::Callback(3)"
name: "params-callback"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-callback/"
description: "Params::Callback – Parameter callback base class"
---

<p>Params::Callback – Parameter callback base class</p> <h2>SYNOPSIS</h2>
<p>Functional callback interface:</p><pre><code>  sub my_callback {
      # Sole argument is a Params::Callback object.
      my $cb = shift;
      my $params = $cb-&gt;params;
      my $value = $cb-&gt;value;
      # Do stuff with above data.
  }</code></pre><p>Object-oriented callback interface:</p><pre><code>  package MyApp::Callback;
  use base qw(Params::Callback);
  use constant CLASS_KEY =&gt; 'MyHandler';
  use strict;
  sub my_callback : Callback {
      my $self = shift;
      my $params = $self-&gt;params;
      my $value = $self-&gt;value;
      # Do stuff with above data.
  }</code></pre><h2>DESCRIPTION</h2>
<p>Params::Callback provides the interface for callbacks to access parameter hashes Params::CallbackRequest object, and callback metadata, as well as for executing common request actions, such as aborting a callback execution request. There are two ways to use Params::Callback: via functional-style callback subroutines and via object-oriented callback methods.</p>
<p>For functional callbacks, a Params::Callback object is constructed by Params::CallbackRequest for each call to its &quot;request()&quot; method, and passed as the sole argument for every execution of a callback function. See Params::CallbackRequest for details on how to create a Params::CallbackRequest object to execute your callback code.</p>
<p>In the object-oriented callback interface, Params::Callback is the parent class from which all callback classes inherit. Callback methods are declared in such subclasses via &quot;Callback&quot;, &quot;PreCallback&quot;, and &quot;PostCallback&quot; attributes to each method declaration. Methods and subroutines declared without one of these callback attributes are not callback methods, but normal methods or subroutines of the subclass. Read subclassing for details on subclassing Params::Callback.</p> <h2>INTERFACE</h2>
<p>Params::Callback provides the parameter hash accessors and utility methods that will help manage a callback request (where a &quot;callback request&quot; is considered a single call to the &quot;request()&quot; method on a Params::CallbackRequest object). Functional callbacks always get a Params::Callback object passed as their first argument; the same Params::Callback object will be used for all callbacks in a single request. For object-oriented callback methods, the first argument will of course always be an object of the class corresponding to the class key used in the callback key (or, for request callback methods, an instance of the class for which the request callback method was loaded), and the same object will be reused for all subsequent callbacks to the same class in a single request.</p> <h3>Accessor Methods</h3>
<p>All of the Params::Callback accessor methods are read-only. Feel free to add other attributes in your Params::Callback subclasses if you're using the object-oriented callback interface.</p>
<p><i>cb_request</i></p>

<pre>  my $cb_request = $cb-&gt;cb_request;
</pre>
<p>Returns a reference to the Params::CallbackRequest object that executed the callback.</p>
<p><i>params</i></p>

<pre>  my $params = $cb-&gt;params;
</pre>
<p>Returns a reference to the request parameters hash. Any changes you make to this hash will propagate beyond the lifetime of the request.</p>
<p><i>apache_req</i></p>

<pre>  my $r = $cb-&gt;apache_req;
</pre>
<p>Returns the Apache request object for the current request, provided you've passed one to &quot;Params::CallbackRequest-&gt;request&quot;. This will be most useful in a mod_perl environment, of course. Use Apache:FakeRequest in tests to emmulate the behavior of an Apache request object.</p>
<p><i>requester</i></p>

<pre>  my $r = $cb-&gt;requester;
</pre>
<p>Returns the object that executed the callback by calling &quot;request()&quot; on a Params::CallbackRequest object. Only available if the &quot;requester&quot; parameter is passed to &quot;Params::CallbackRequest-&gt;request&quot;. This can be useful for callbacks to get access to the object that executed the callbacks.</p>
<p><i>priority</i></p>

<pre>  my $priority = $cb-&gt;priority;
</pre>
<p>Returns the priority level at which the callback was executed. Possible values range from &quot;0&quot; to &quot;9&quot;, and may be set by a default priority setting, by the callback configuration or method declaration, or by the parameter callback trigger key. See Params::CallbackRequest for details.</p>
<p><i>cb_key</i></p>

<pre>  my $cb_key = $cb-&gt;cb_key;
</pre>
<p>Returns the callback key that triggered the execution of the callback. For example, this callback-triggering parameter hash:</p>

<pre>  my $params = { &quot;DEFAULT|save_cb&quot; =&gt; 'Save' };
</pre>
<p>Will cause the &quot;cb_key()&quot; method in the relevant callback to return &quot;save&quot;.</p>
<p><i>pkg_key</i></p>

<pre>  my $pkg_key = $cb-&gt;pkg_key;
</pre>
<p>Returns the package key used in the callback trigger parameter key. For example, this callback-triggering parameter hash:</p>

<pre>  my $params = { &quot;MyCBs|save_cb&quot; =&gt; 'Save' };
</pre>
<p>Will cause the &quot;pkg_key()&quot; method in the relevant callback to return &quot;MyCBs&quot;.</p>
<p><i>class_key</i></p>

<pre>  my $class_key = $cb-&gt;class_key;
</pre>
<p>An alias for &quot;pkg_key&quot;, only perhaps a bit more appealing for use in object-oriented callback methods.</p>
<p><i>trigger_key</i></p>

<pre>  my $trigger_key = $cb-&gt;trigger_key;
</pre>
<p>Returns the complete parameter key that triggered the callback. For example, if the parameter key that triggered the callback looks like this:</p>

<pre>  my $params = { &quot;MyCBs|save_cb6&quot; =&gt; 'Save' };
</pre>
<p>Then the value returned by &quot;trigger_key()&quot; method will be &quot;MyCBs|save_cb6&quot;.</p>
<p><b>Note:</b> Most browsers will submit &quot;image&quot; input fields with two arguments, one with &quot;.x&quot; appended to its name, and the other with &quot;.y&quot; appended to its name. Because Params::CallbackRequest is designed to be used with Web form fields populating a parameter hash, it will ignore these fields and either use the field that's named without the &quot;.x&quot; or &quot;.y&quot;, or create a field with that name and give it a value of &quot;1&quot;. The reasoning behind this approach is that the names of the callback-triggering fields should be the same as the names that appear in the HTML form fields. If you want the actual x and y image click coordinates, access them directly from the request parameters:</p>

<pre>  my $params = $cb-&gt;params;
  my $trigger_key = $cb-&gt;trigger_key;
  my $x = $params-&gt;{&quot;$trigger_key.x&quot;};
  my $y = $params-&gt;{&quot;$trigger_key.y&quot;};
</pre>
<p><i>value</i></p>

<pre>  my $value = $cb-&gt;value;
</pre>
<p>Returns the value of the parameter that triggered the callback. This value can be anything that can be stored in a hash value -- that is, any scalar value. Thus, in this example:</p>

<pre>  my $params = { &quot;DEFAULT|save_cb&quot; =&gt; 'Save',
                 &quot;DEFAULT|open_cb&quot; =&gt; [qw(one two)] };
</pre>
<p>&quot;value()&quot; will return the string &quot;Save&quot; in the save callback, but the array reference &quot;['one', 'two']&quot; in the open callback.</p>
<p>Although you may often be able to retrieve the value directly from the hash reference returned by &quot;params()&quot;, if multiple callback keys point to the same subroutine or if the parameter that triggered the callback overrode the priority, you may not be able to determine which value was submitted for a particular callback execution. So Params::Callback kindly provides the value for you. The exception to this rule is values submitted under keys named for HTML &quot;image&quot; input fields. See the note about this under the documentation for the &quot;trigger_key()&quot; method.</p>
<p><i>redirected</i></p>

<pre>  $cb-&gt;redirect($url) unless $cb-&gt;redirected;
</pre>
<p>If the request has been redirected, this method returns the redirection URL. Otherwise, it returns false. This method is useful for conditions in which one callback has called &quot;$cb-&gt;redirect&quot; with the optional $wait argument set to a true value, thus allowing subsequent callbacks to continue to execute. If any of those subsequent callbacks want to call &quot;$cb-&gt;redirect&quot; themselves, they can check the value of &quot;$cb-&gt;redirected&quot; to make sure it hasn't been done already.</p> <h3>Other Methods</h3>
<p>Params::Callback offers has a few other publicly accessible methods.</p>
<p><i>notes</i></p>

<pre>  $cb-&gt;notes($key =&gt; $value);
  my $val = $cb-&gt;notes($key);
  my $notes = $cb-&gt;notes;
</pre>
<p>Shortcut for &quot;$cb-&gt;cb_request-&gt;notes&quot;. It provides a place to store application data, giving developers a way to share data among multiple callbacks. See &quot;notes()&quot; for more information.</p>
<p><i>redirect</i></p>

<pre>  $cb-&gt;redirect($url);
  $cb-&gt;redirect($url, $wait);
  $cb-&gt;redirect($url, $wait, $status);
</pre>
<p>This method can be used to redirect a request in a mod_perl environment, provided that an Apache request object has been passed to &quot;Params::CallbackRequest-&gt;new&quot;. Outide of a mod_perl environment or without an Apache request object, &quot;redirect()&quot; will still set the proper value for the the &quot;redirected()&quot; method to return, and will still abort the callback request.</p>
<p>Given a URL, this method generates a proper HTTP redirect for that URL. By default, the status code used is &quot;302&quot;, but this can be overridden via the $status argument. If the optional $wait argument is true, any callbacks scheduled to be executed after the call to &quot;redirect&quot; will continue to be executed. In that case, &quot;$cb-&gt;abort&quot; will not be called; rather, Params::CallbackRequest will finish executing all remaining callbacks and then return the abort status. If the $wait argument is unspecified or false, then the request will be immediately terminated without executing subsequent callbacks or. This approach relies on the execution of &quot;$cb-&gt;abort&quot;.</p>
<p>Since &quot;$cb-&gt;redirect&quot; calls &quot;$cb-&gt;abort&quot;, it will be trapped by an &quot;eval {}&quot; block. If you are using an &quot;eval {}&quot; block in your code to trap exceptions, you need to make sure to rethrow these exceptions, like this:</p>

<pre>  eval {
      ...
  };
  die $@ if $cb-&gt;aborted;
  # handle other exceptions
</pre>
<p><i>abort</i></p>

<pre>  $cb-&gt;abort($status);
</pre>
<p>Aborts the current request without executing any more callbacks. The $status argument specifies a request status code to be returned to by &quot;Params::CallbackRequest-&gt;request()&quot;.</p>
<p>&quot;abort()&quot; is implemented by throwing a Params::Callback::Exception::Abort object and can thus be caught by &quot;eval{}&quot;. The &quot;aborted()&quot; method is a shortcut for determining whether an exception was generated by &quot;abort()&quot;.</p>
<p><i>aborted</i></p>

<pre>  die $err if $cb-&gt;aborted;
  die $err if $cb-&gt;aborted($err);
</pre>
<p>Returns true or &quot;undef&quot; to indicate whether the specified $err was generated by &quot;abort()&quot;. If no $err argument is passed, &quot;aborted()&quot; examines $@, instead.</p>
<p>In this code, we catch and process fatal errors while letting &quot;abort()&quot; exceptions pass through:</p>

<pre>  eval { code_that_may_die_or_abort() };
  if (my $err = $@) {
      die $err if $cb-&gt;aborted($err);
      # handle fatal errors...
  }
</pre>
<p>$@ can lose its value quickly, so if you're planning to call &quot;$cb-&gt;aborted&quot; more than a few lines after the &quot;eval&quot;, you should save $@ to a temporary variable and explicitly pass it to &quot;aborted()&quot; as in the above example.</p> <h2>SUBCLASSING</h2>
<p>Under Perl 5.6.0 and later, Params::Callback offers an object-oriented callback interface. The object-oriented approach is to subclass Params::Callback, add the callback methods you need, and specify a class key that uniquely identifies your subclass across all Params::Callback subclasses in your application. The key is to use Perl method attributes to identify methods as callback methods, so that Params::Callback can find them and execute them when the time comes. Here's an example:</p>

<pre>  package MyApp::CallbackHandler;
  use base qw(Params::Callback);
  use strict;
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyHandler' );
  sub build_utc_date : Callback( priority =&gt; 2 ) {
      my $self = shift;
      my $params = $self-&gt;params;
      $params-&gt;{date} = sprintf &quot;%04d-%02d-%02dT%02d:%02d:%02d&quot;,
        delete @{$params}{qw(year month day hour minute second)};
  }
</pre>
<p>This parameter-triggered callback can then be executed via a parameter hash such as this:</p>

<pre>  my $params = { &quot;MyHandler|build_utc_date_cb&quot; =&gt; 1 };
</pre>
<p>Think of the part of the name preceding the pipe (the package key) as the class name, and the part of the name after the pipe (the callback key) as the method to call (plus '_cb'). If multiple parameters use the &quot;MyHandler&quot; class key in a single request, then a single MyApp::CallbackHandler object instance will be used to execute each of those callback methods for that request.</p>
<p>To configure your Params::CallbackRequest object to use this callback, use its &quot;cb_classes&quot; constructor parameter:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( cb_classes =&gt; [qw(MyHandler)] );
  $cb_request-&gt;request($params);
</pre>
<p>Now, there are a few of things to note in the above callback class example. The first is the call to &quot;__PACKAGE__-&gt;register_subclass&quot;. This step is <b>required</b> in all callback subclasses in order that Params::Callback will know about them, and thus they can be loaded into an instance of a Params::CallbackRequest object via its &quot;cb_classes&quot; constructor parameter.</p>
<p>Second, a callback class key <b>must</b> be declared for the class. This can be done either by implementing the &quot;CLASS_KEY()&quot; class method or constant in your subclass, or by passing the &quot;class_key&quot; parameter to &quot;__PACKAGE__-&gt;register_subclass&quot;, which will then create the &quot;CLASS_KEY()&quot; method for you. If no callback key is declared, then Params::Callback will throw an exception when you try to load your subclass' callback methods into a Params::CallbackRequest object.</p>
<p>One other, optional parameter, &quot;default_priority&quot;, may also be passed to &quot;register_subclass()&quot;. The value of this parameter (an integer between 0 and 9) will be used to create a &quot;DEFAULT_PRIORITY()&quot; class method in the subclass. You can also explicitly implement the &quot;DEFAULT_PRIORITY()&quot; class method or constant in the subclass, if you'd rather. All parameter-triggered callback methods in that class will have their priorities set to the value returned by &quot;DEFAULT_PRIORITY()&quot;, unless they override it via their &quot;Callback&quot; attributes.</p>
<p>And finally, notice the &quot;Callback&quot; attribute on the &quot;build_utc_date&quot; method declaration in the example above. This attribute is what identifies &quot;build_utc_date&quot; as a parameter-triggered callback. Without the &quot;Callback&quot; attribute, any subroutine declaration in your subclass will just be a subroutine or a method; it won't be a callback, and it will never be executed by Params::CallbackRequest. One parameter, &quot;priority&quot;, can be passed via the &quot;Callback&quot; attribute. In the above example, we pass &quot;priority =&gt; 2&quot;, which sets the priority for the callback. Without the &quot;priority&quot; parameter, the callback's priority will be set to the value returned by the &quot;DEFAULT_PRIORITY()&quot; class method. Of course, the priority can still be overridden by adding it to the callback trigger key. For example, here we force the callback priority for the execution of the &quot;build_utc_date&quot; callback method for this one field to be the highest priority, &quot;0&quot;:</p>

<pre>  my $params = { &quot;MyHandler|build_utc_date_cb0&quot; =&gt; 1 };
</pre>
<p>Other parameters to the &quot;Callback&quot; attribute may be added in future versions of Params::Callback.</p>
<p>Request callbacks can also be implemented as callback methods using the &quot;PreCallback&quot; and &quot;PostCallback&quot; attributes, which currently support no parameters.</p> <h3>Subclassing Examples</h3>
<p>At this point, you may be wondering what advantage the object-oriented callback interface offer over functional callbacks. There are a number of advantages. First, it allows you to make use of callbacks provided by other users without having to reinvent the wheel for yourself. Say someone has implemented the above class with its exceptionally complex &quot;build_utc_date()&quot; callback method. You need to have the same functionality, only with fractions of a second added to the date format so that you can insert them into your database without an error. (This is admittedly a contrived example, but you get the idea.) To make it happen, you merely have to subclass the above class and override the &quot;build_utc_date()&quot; method to do what you need:</p>

<pre>  package MyApp::Callback::Subclass;
  use base qw(MyApp::CallbackHandler);
  use strict;
  __PACKAGE__-&gt;register_subclass;
  # Implement CLASS_KEY ourselves.
  use constant CLASS_KEY =&gt; 'SubHandler';
  sub build_utc_date : Callback( priority =&gt; 1 ) {
      my $self = shift;
      $self-&gt;SUPER::build_utc_date;
      my $params = $self-&gt;params;
      $params-&gt;{date} .= '.000000';
  }
</pre>
<p>This callback can then be triggered by a parameter hash such as this:</p>

<pre>  my $params = { &quot;SubHandler|build_utc_date_cb&quot; =&gt; 1 };
</pre>
<p>Note that we've used the &quot;SubHandler&quot; class key. If we used the &quot;MyHandler&quot; class key, then the &quot;build_utc_date()&quot; method would be called on an instance of the MyApp::CallbackHandler class, instead.</p>
<p><i>Request Callback Methods</i></p>
<p>I'll admit that the case for request callback methods is a bit more tenuous. Granted, a given application may have 100s or even 1000s of parameter-triggered callbacks, but only one or two request callbacks, if any. But the advantage of request callback methods is that they encourage code sharing, in that Params::Callback creates a kind of plug-in architecture Perl templating architectures.</p>
<p>For example, say someone has kindly created a Params::Callback subclass, Params::Callback::Unicodify, with the request callback method &quot;unicodify()&quot;, which translates character sets, allowing you to always store data in the database in Unicode. That's all well and good, as far as it goes, but let's say that you want to make sure that your Unicode strings are actually encoded using the Perl &quot;\x{..}&quot; notation. Again, just subclass:</p>

<pre>  package Params::Callback::Unicodify::PerlEncode;
  use base qw(Params::Callback::Unicodify);
  use strict;
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'PerlEncode' );
  sub unicodify : PreCallback {
      my $self = shift;
      $self-&gt;SUPER::unicodify;
      my $params = $self-&gt;params;
      encode_unicode($params); # Hand waving.
  }
</pre>
<p>Now you can just tell Params::CallbackRequest to use your subclassed callback handler:</p>

<pre>  my $cb_request = Params::CallbackRequest-&gt;new
    ( cb_classes =&gt; [qw(PerlEncode)] );
</pre>
<p>Yeah, okay, you could just create a second pre-callback request callback to encode the Unicode characters using the Perl &quot;\x{..}&quot; notation. But you get the idea. Better examples welcome.</p>
<p><i>Overriding the Constructor</i></p>
<p>Another advantage to using callback classes is that you can override the Params::Callback &quot;new()&quot; constructor. Since every callback for a single class will be executed on the same instance object in a single request, you can set up object properties in the constructor that subsequent callback methods in the same request can then access.</p>
<p>For example, say you had a series of pages that all do different things to manage objects in your application. Each of those pages might have a number of parameters in common to assist in constructing an object:</p>

<pre>  my $params = { class  =&gt; &quot;MyApp::Spring&quot;,
                 obj_id =&gt; 10,
                 # ...
               };
</pre>
<p>Then the remaining parameters created for each of these pages have different key/value pairs for doing different things with the object, perhaps with numerous parameter-triggered callbacks. Here's where subclassing comes in handy: you can override the constructor to construct the object when the callback object is constructed, so that each of your callback methods doesn't have to:</p>

<pre>  package MyApp::Callback;
  use base qw(Params::Callback);
  use strict;
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyCBHandler' );
  sub new {
      my $class = shift;
      my $self = $class-&gt;SUPER::new(@_);
      my $params = $self-&gt;params;
      $self-&gt;object($params-&gt;{class}-&gt;lookup( id =&gt; $params-&gt;{obj_id} ));
  }
  sub object {
      my $self = shift;
      if (@_) {
          $self-&gt;{object} = shift;
      }
      return $self-&gt;{object};
  }
  sub save : Callback {
      my $self = shift;
      $self-&gt;object-&gt;save;
  }
</pre> <h2>SUBCLASSING INTERFACE</h2>
<p>Much of the interface for subclassing Params::Callback is evident in the above examples. Here is a reference to the complete callback subclassing API.</p> <h3>Callback Class Declaration</h3>
<p>Callback classes always subclass Params::Callback, so of course they must always declare such. In addition, callback classes must always call &quot;__PACKAGE__-&gt;register_subclass&quot; so that Params::Callback is aware of them and can tell Params::CallbackRequest about them.</p>
<p>Second, callback classes <b>must</b> have a class key. The class key can be created either by implementing a &quot;CLASS_KEY()&quot; class method or constant that returns the class key, or by passing the &quot;class_key&quot; parameter to &quot;register_subclass()&quot; method. If no &quot;class_key&quot; parameter is passed to &quot;register_subclass()&quot; and no &quot;CLASS_KEY()&quot; method exists, &quot;register_subclass()&quot; will create the &quot;CLASS_KEY()&quot; class method to return the actual class name. So here are a few example callback class declarations:</p>

<pre>  package MyApp::Callback;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyCBHandler' );
</pre>
<p>In this declaration &quot;register_subclass()&quot; will create a &quot;CLASS_KEY()&quot; class method returning &quot;MyCBHandler&quot; in the MyApp::CallbackHandler class.</p>

<pre>  package MyApp::AnotherCallback;
  use base qw(MyApp::Callback);
  __PACKAGE__-&gt;register_subclass;
  use constant CLASS_KEY =&gt; 'AnotherCallback';
</pre>
<p>In this declaration, we've created an explicit &quot;CLASS_KEY()&quot; class method (using the handy &quot;use constant&quot; syntax, so that &quot;register_subclass()&quot; doesn't have to.</p>

<pre>  package MyApp::Callback::Foo;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass;
</pre>
<p>And in this callback class declaration, we've specified neither a &quot;class_key&quot; parameter to &quot;register_subclass()&quot;, nor created a &quot;CLASS_KEY()&quot; class method. This causes &quot;register_subclass()&quot; to create the &quot;CLASS_KEY()&quot; class method returning the name of the class itself, i.e., &quot;MyApp::FooHandler&quot;. Thus any parameter-triggered callbacks in this class can be triggered by using the class name in the trigger key:</p>

<pre>  my $params = { &quot;MyApp::Callback::Foo|take_action_cb&quot; =&gt; 1 };
</pre>
<p>A second, optional parameter, &quot;default_priority&quot;, may also be passed to &quot;register_subclass()&quot; in order to set a default priority for all of the methods in the class (and for all the methods in subclasses that don't declare their own &quot;default_priority&quot;s):</p>

<pre>  package MyApp::Callback;
  use base qw(Params::Callback);
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyCB',
                                  default_priority =&gt; 7 );
</pre>
<p>As with the &quot;class_key&quot; parameter, the &quot;default_priority&quot; parameter creates a class method, &quot;DEFAULT_PRIORITY()&quot;. If you'd rather, you can create this class method yourself; just be sure that its value is a valid priority -- that is, an integer between &quot;0&quot; and &quot;9&quot;:</p>

<pre>  package MyApp::Callback;
  use base qw(Params::Callback);
  use constant DEFAULT_PRIORITY =&gt; 7;
  __PACKAGE__-&gt;register_subclass( class_key =&gt; 'MyCB' );
</pre>
<p>Any callback class that does not specify a default priority via the &quot;default_priority&quot; or by implementing a &lt;<b>DEFAULT_PRIORITY()</b>&gt; class method will simply inherit the priority returned by &quot;Params::Callback-&gt;DEFAULT_PRIORITY&quot;, which is &quot;5&quot;.</p>
<p><b>Note:</b> In a mod_perl environment, it's important that you &quot;use&quot; any and all Params::Callback subclasses <i>before</i> you &quot;use Params::CallbackRequest&quot;. This is to get around an issue with identifying the names of the callback methods in mod_perl. Read the comments in the source code if you're interested in learning more.</p> <h3>Method Attributes</h3>
<p>These method attributes are required to create callback methods in Params::Callback subclasses.</p>
<p><i>Callback</i></p>

<pre>  sub take_action : Callback {
      my $self = shift;
      # Do stuff.
  }
</pre>
<p>This attribute identifies a parameter-triggered callback method. The callback key is the same as the method name (&quot;take_action&quot; in this example). The priority for the callback may be set via an optional &quot;priority&quot; parameter to the &quot;Callback&quot; attribute, like so:</p>

<pre>  sub take_action : Callback( priority =&gt; 5 ) {
      my $self = shift;
      # Do stuff.
  }
</pre>
<p>Otherwise, the priority will be that returned by &quot;$self-&gt;DEFAULT_PRIORITY&quot;.</p>
<p><b>Note:</b> The priority set via the &quot;priority&quot; parameter to the &quot;Callback&quot; attribute is not inherited by any subclasses that override the callback method. This may change in the future.</p>
<p><i>PreCallback</i></p>

<pre>  sub early_action : PreCallback {
      my $self = shift;
      # Do stuff.
  }
</pre>
<p>This attribute identifies a method as a request callback that gets executed for every request <i>before</i> any parameter-triggered callbacks are executed . No parameters to &quot;PreCallback&quot; are currently supported.</p>
<p><i>PostCallback</i></p>

<pre>  sub late_action : PostCallback {
      my $self = shift;
      # Do stuff.
  }
</pre>
<p>This attribute identifies a method as a request callback that gets executed for every request <i>after</i> any parameter-triggered callbacks are executed . No parameters to &quot;PostCallback&quot; are currently supported.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Allow methods that override parent methods to inherit the parent method's priority?</dd>
</dl> <h2>SEE ALSO</h2>
<p>Params::CallbackRequest constructs Params::Callback objects and executes the appropriate callback functions and/or methods. It's worth a read.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open repository at the following address:</p>
<p>&lt;https://svn.kineticode.com/Params-CallbackRequest/trunk/&gt;</p>
<p>Patches against Params::CallbackRequest are welcome. Please send bug reports to &lt;bug-params-callbackrequest@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

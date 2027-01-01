---
title: "Exception::Class::Base(3)"
name: "exception-class-base"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exception-class-base/"
description: "Exception::Class::Base – A base class for exception objects"
---

<p>Exception::Class::Base – A base class for exception objects</p> <h2>VERSION</h2>
<p>version 1.45</p> <h2>SYNOPSIS</h2>
<pre><code>  use Exception::Class 'MyException';
  eval { MyException-&gt;throw( error =&gt; 'I feel funny.' ) };
  print $@-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>This class is the base class for all exceptions created by Exception::Class. It provides a number of methods for getting information about the exception.</p> <h2>METHODS</h2> <h3>MyException-&gt;Trace($boolean)</h3>
<p>Each &quot;Exception::Class::Base&quot; subclass can be set individually to include a stacktrace when the &quot;as_string&quot; method is called. The default is to not include a stacktrace. Calling this method with a value changes this behavior. It always returns the current value (after any change is applied).</p>
<p>This value is inherited by any subclasses. However, if this value is set for a subclass, it will thereafter be independent of the value in &quot;Exception::Class::Base&quot;.</p>
<p>Do not call this on the &quot;Exception::Class::Base&quot; class directly or you'll change it for all exception classes that use Exception::Class, including ones created in modules you don't control.</p>
<p>This is a class method, not an object method.</p> <h3>MyException-&gt;UnsafeRefCapture($boolean)</h3>
<p>When a &quot;Devel::StackTrace&quot; object is created, it walks through the stack and stores the arguments which were passed to each subroutine on the stack. If any of these arguments are references, then that means that the &quot;Devel::StackTrace&quot; ends up increasing the ref count of these references, delaying their destruction.</p>
<p>Since &quot;Exception::Class::Base&quot; uses &quot;Devel::StackTrace&quot; internally, this method provides a way to tell &quot;Devel::StackTrace&quot; not to store these references. Instead, &quot;Devel::StackTrace&quot; replaces references with their stringified representation.</p>
<p>This method defaults to false. As with &quot;Trace&quot;, it is inherited by subclasses but setting it in a subclass makes it independent thereafter.</p>
<p>Do not call this on the &quot;Exception::Class::Base&quot; class directly or you'll change it for all exception classes that use Exception::Class, including ones created in modules you don't control.</p> <h3>MyException-&gt;RespectOverload($boolean)</h3>
<p>When a &quot;Devel::StackTrace&quot; object stringifies, by default it ignores stringification overloading on any objects being dealt with.</p>
<p>Since &quot;Exception::Class::Base&quot; uses &quot;Devel::StackTrace&quot; internally, this method provides a way to tell &quot;Devel::StackTrace&quot; to respect overloading.</p>
<p>This method defaults to false. As with &quot;Trace&quot;, it is inherited by subclasses but setting it in a subclass makes it independent thereafter.</p>
<p>Do not call this on the &quot;Exception::Class::Base&quot; class directly or you'll change it for all exception classes that use Exception::Class, including ones created in modules you don't control.</p> <h3>MyException-&gt;MaxArgLength($boolean)</h3>
<p>When a &quot;Devel::StackTrace&quot; object stringifies, by default it displays the full argument for each function. This parameter can be used to limit the maximum length of each argument.</p>
<p>Since &quot;Exception::Class::Base&quot; uses &quot;Devel::StackTrace&quot; internally, this method provides a way to tell &quot;Devel::StackTrace&quot; to limit the length of arguments.</p>
<p>This method defaults to 0. As with &quot;Trace&quot;, it is inherited by subclasses but setting it in a subclass makes it independent thereafter.</p>
<p>Do not call this on the &quot;Exception::Class::Base&quot; class directly or you'll change it for all exception classes that use Exception::Class, including ones created in modules you don't control.</p> <h3>MyException-&gt;Fields</h3>
<p>This method returns the extra fields defined for the given class, as a list.</p>
<p>Do not call this on the &quot;Exception::Class::Base&quot; class directly or you'll change it for all exception classes that use Exception::Class, including ones created in modules you don't control.</p> <h3>MyException-&gt;throw( $message )</h3> <h3>MyException-&gt;throw( message =&gt; $message )</h3> <h3>MyException-&gt;throw( error =&gt; $error )</h3>
<p>This method creates a new object with the given error message. If no error message is given, this will be an empty string. It then dies with this object as its argument.</p>
<p>This method also takes a &quot;show_trace&quot; parameter which indicates whether or not the particular exception object being created should show a stacktrace when its &quot;as_string&quot; method is called. This overrides the value of &quot;Trace&quot; for this class if it is given.</p>
<p>The frames included in the trace can be controlled by the &quot;ignore_class&quot; and &quot;ignore_package&quot; parameters. These are passed directly to Devel::Stacktrace's constructor. See &quot;Devel::Stacktrace&quot; for more details. This class <b>always</b> passes &quot;__PACKAGE__&quot; for &quot;ignore_class&quot; and 'Exception::Class' for &quot;ignore_package&quot;, in addition to any arguments you provide.</p>
<p>If only a single value is given to the constructor it is assumed to be the message parameter.</p>
<p>Additional keys corresponding to the fields defined for the particular exception subclass will also be accepted.</p> <h3>MyException-&gt;new(...)</h3>
<p>This method takes the same parameters as &quot;throw&quot;, but instead of dying simply returns a new exception object.</p>
<p>This method is always called when constructing a new exception object via the &quot;throw&quot; method.</p> <h3>MyException-&gt;description</h3>
<p>Returns the description for the given &quot;Exception::Class::Base&quot; subclass. The &quot;Exception::Class::Base&quot; class's description is &quot;Generic exception&quot; (this may change in the future). This is also an object method.</p> <h3>$exception-&gt;rethrow</h3>
<p>Simply dies with the object as its sole argument. It's just syntactic sugar. This does not change any of the object's attribute values. However, it will cause &quot;caller&quot; to report the die as coming from within the &quot;Exception::Class::Base&quot; class rather than where rethrow was called.</p>
<p>Of course, you always have access to the original stacktrace for the exception object.</p> <h3>$exception-&gt;message</h3> <h3>$exception-&gt;error</h3>
<p>Returns the error/message associated with the exception.</p> <h3>$exception-&gt;pid</h3>
<p>Returns the pid at the time the exception was thrown.</p> <h3>$exception-&gt;uid</h3>
<p>Returns the real user id at the time the exception was thrown.</p> <h3>$exception-&gt;gid</h3>
<p>Returns the real group id at the time the exception was thrown.</p> <h3>$exception-&gt;euid</h3>
<p>Returns the effective user id at the time the exception was thrown.</p> <h3>$exception-&gt;egid</h3>
<p>Returns the effective group id at the time the exception was thrown.</p> <h3>$exception-&gt;time</h3>
<p>Returns the time in seconds since the epoch at the time the exception was thrown.</p> <h3>$exception-&gt;package</h3>
<p>Returns the package from which the exception was thrown.</p> <h3>$exception-&gt;file</h3>
<p>Returns the file within which the exception was thrown.</p> <h3>$exception-&gt;line</h3>
<p>Returns the line where the exception was thrown.</p> <h3>$exception-&gt;context_hash</h3>
<p>Returns a hash reference with the following keys:</p>
<ul> <li>time</li> <li>pid</li> <li>uid</li> <li>euid</li> <li>gid</li> <li>egid</li>
</ul> <h3>$exception-&gt;field_hash</h3>
<p>Returns a hash reference where the keys are any fields defined for the exception class and the values are the values associated with the field in the given object.</p> <h3>$exception-&gt;trace</h3>
<p>Returns the trace object associated with the object.</p> <h3>$exception-&gt;show_trace($boolean)</h3>
<p>This method can be used to set whether or not a stack trace is included when the as_string method is called or the object is stringified.</p> <h3>$exception-&gt;as_string</h3>
<p>Returns a string form of the error message (something like what you'd expect from die). If the class or object is set to show traces then then the full trace is also included. The result looks like &quot;Carp::confess&quot;.</p> <h3>$exception-&gt;full_message</h3>
<p>Called by the &quot;as_string&quot; method to get the message. By default, this is the same as calling the &quot;message&quot; method, but may be overridden by a subclass. See below for details.</p> <h2>LIGHTWEIGHT EXCEPTIONS</h2>
<p>A lightweight exception is one which records no information about its context when it is created. This can be achieved by setting &quot;$class-&gt;NoContextInfo&quot; to a true value.</p>
<p>You can make this the default for a class of exceptions by setting it after creating the class:</p>

<pre>  use Exception::Class (
      'LightWeight',
      'HeavyWeight',
  );
  LightWeight-&gt;NoContextInfo(1);
</pre>
<p>A lightweight exception does have a stack trace object, nor does it record the time, pid, uid, euid, gid, or egid. It only has a message.</p> <h2>OVERLOADING</h2>
<p>&quot;Exception::Class::Base&quot; objects are overloaded so that stringification produces a normal error message. This just calls the &quot;$exception-&gt;as_string&quot; method described above. This means that you can just &quot;print $@&quot; after an &quot;eval&quot; and not worry about whether or not its an actual object. It also means an application or module could do this:</p>

<pre>  $SIG{__DIE__} = sub { Exception::Class::Base-&gt;throw( error =&gt; join '', @_ ); };
</pre>
<p>and this would probably not break anything (unless someone was expecting a different type of exception object from &quot;die&quot;).</p> <h2>OVERRIDING THE as_string METHOD</h2>
<p>By default, the &quot;as_string&quot; method simply returns the value &quot;message&quot; or &quot;error&quot; param plus a stack trace, if the class's &quot;Trace&quot; method returns a true value or &quot;show_trace&quot; was set when creating the exception.</p>
<p>However, once you add new fields to a subclass, you may want to include those fields in the stringified error.</p>
<p>Inside the &quot;as_string&quot; method, the message (non-stack trace) portion of the error is generated by calling the &quot;full_message&quot; method. This can be easily overridden. For example:</p>

<pre>  sub full_message {
      my $self = shift;
      my $msg = $self-&gt;message;
      $msg .= &quot; and foo was &quot; . $self-&gt;foo;
      return $msg;
  }
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Exception-Class/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Exception-Class can be found at &lt;https://github.com/houseabsolute/Exception-Class&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

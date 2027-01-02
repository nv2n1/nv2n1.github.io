---
title: "Params::CallbackRequest::Exceptions(3)"
name: "params-callbackrequest-exceptions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-params-callbackrequest-exceptions/"
description: "Params::CallbackRequest::Exceptions – Parameter callback exception definitions"
---

<p>Params::CallbackRequest::Exceptions – Parameter callback exception definitions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Params::CallbackRequest::Exceptions;
  Params::Callback::Exception::Execution-&gt;throw("Whoops!");
  use Params::CallbackRequest::Exceptions abbr =&gt; [qw(throw_cb_exec)];
  throw_cb_exec "Whoops!";</code></pre><h2>DESCRIPTION</h2>
<p>This module creates the exceptions used by Params::CallbackRequest and Params::Callback. The exceptions are subclasses of Exception::Class::Base, created by the interface defined by Exception::Class.</p> <h2>INTERFACE</h2> <h3>Exported Functions</h3>
<p>This module exports two functions by default.</p>
<p><i></i><i>&quot;isa_cb_exception&quot;</i><i></i></p>

<pre>  eval { something_that_dies() };
  if (my $err = $@) {
      if (isa_cb_exception($err, 'Abort')) {
          print &quot;All hands abandon ship!&quot;;
      } elsif (isa_cb_exception($err)) {
          print &quot;I recall an exceptional fault.&quot;;
      } else {
          print &quot;No clue.&quot;;
      }
  }
</pre>
<p>This function takes a single argument and returns true if it's a Params::Callback::Exception object. A second, optional argument can be used to identify a particular subclass of Params::Callback::Exception.</p>
<p><i></i><i>&quot;rethrow_exception&quot;</i><i></i></p>

<pre>  eval { something_that_dies() };
  if (my $err = $@) {
      # Do something intelligent, and then...
      rethrow_exception($err);
  }
</pre>
<p>This function takes an exception as its sole argument and rethrows it. If the argument is an object that &quot;can('throw')&quot;, such as any subclass of Exception::Class, then &quot;rethrow_exception()&quot; will call its rethrow method. If not, but the argument is a reference, &quot;rethrow_exception()&quot; will simply die with it. And finally, if the argument is not a reference at all, &quot;rethrow_exception()&quot; will throw a new Params::Callback::Exception exception with the argument used as the exception error message.</p>
<p><i>Abbreviated Exception Functions</i></p>
<p>Each of the exception classes created by Params::CallbackRequest::Exceptions has a functional alias for its throw class method. These may be imported by passing an array reference of the names of the abbreviated functions to import via the &quot;abbr&quot; parameter:</p>

<pre>  use Params::CallbackRequest::Exceptions abbr =&gt; [qw(throw_cb_exec)];
</pre>
<p>The names of the abbreviated functions are:</p>
<dl> 
<dt>throw_cb</dt> 
<dd>Params::Callback::Exception</dd> 
<dt>throw_bad_key</dt> 
<dd>Params::Callback::Exception::InvalidKey</dd> 
<dt>throw_cb_exec</dt> 
<dd>Params::Callback::Exception::Execution</dd> 
<dt>throw_bad_params</dt> 
<dd>Params::Callback::Exception::Params</dd> 
<dt>throw_abort</dt> 
<dd>Params::Callback::Exception::Abort</dd>
</dl> <h3>Exception Classes</h3>
<p>The exception classes created by Params::Callback::Exception are as follows:</p>
<p><i>Params::Callback::Exception</i></p>
<p>This is the base class for all Params::Callback exception classes. Its functional alias is &quot;throw_cb&quot;.</p>
<p><i>Params::Callback::Exception::InvalidKey</i></p>
<p>Params::CallbackRequest throws this exception when a callback key in the parameter hash passed to &quot;new()&quot; has no corresponding callback. In addition to the attributes offered by Exception::Class::Base, this class also features the attribute &quot;callback_key&quot;. Use the &quot;callback_key()&quot; accessor to see what callback key triggered the exception. Params::Callback::Exception::InvalidKey's functional alias is &quot;throw_bad_key&quot;.</p>
<p><i>Params::Callback::Exception::Execution</i></p>
<p>This is the exception thrown by Params::CallbackRequest's default exception handler when a callback subroutine or method dies. In addition to the attributes offered by Exception::Class::Base, this class also features the attributes &quot;callback_key&quot;, which corresponds to the parameter key that triggered the callback, and &quot;callback_error&quot; which is the error thrown by the callback subroutine or method. Params::Callback::Exception::Execution's functional alias is &quot;throw_cb_exec&quot;.</p>
<p><i>Params::Callback::Exception::Params</i></p>
<p>This is the exception thrown when an invalid parameter is passed to Params::CallbackRequest's or Params::Callback's &quot;new()&quot; constructors. Its functional alias is &quot;throw_bad_params&quot;.</p>
<p><i>Params::Callback::Exception::Abort</i></p>
<p>This is the exception thrown by Params::Callback's &quot;abort()&quot; method. functional alias is &quot;throw_cb&quot;. In addition to the attributes offered by Exception::Class::Base, this class also features the attribute &quot;aborted_value&quot; attribute. Use the &quot;aborted_value()&quot; accessor to see what value was passed to &quot;abort()&quot;. Params::Callback::Exception::Abort's functional alias is &quot;throw_abort&quot;.</p> <h2>SEE ALSO</h2>
<p>Params::Callback is the base class for all callback classes.</p>
<p>Params::CallbackRequest sets up callbacks for execution.</p>
<p>Exception::Class defines the interface for the exception classes created here.</p> <h2>SUPPORT</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/params-callbackrequest/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/params-callbackrequest/issues/&gt; or by sending mail to bug-params-callbackrequest@rt.cpan.org &lt;mailto:bug-params-callbackrequest@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2011 David E. Wheeler. Some Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

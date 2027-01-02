---
title: "Dancer::Exception(3)"
name: "dancer-exception"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-exception/"
description: "Dancer::Exception – class for throwing and catching exceptions"
---

<p>Dancer::Exception – class for throwing and catching exceptions</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer::Exception qw(:all);
    register_exception('DataProblem',
                        message_pattern =&gt; "test message : %s"
                      );
    sub do_stuff {
      raise DataProblem =&gt; "we've lost data!";
    }
    try {
      do_stuff()
    } catch {
      # an exception was thrown
      my ($exception) = @_;
      if ($exception-&gt;does('DataProblem')) {
        # handle the data problem
        my $message = $exception-&gt;message();
      } else {
        $exception-&gt;rethrow
      }
    };</code></pre><h2>DESCRIPTION</h2>
<p>Dancer::Exception is based on Try::Tiny. You can try and catch exceptions, like in Try::Tiny.</p>
<p>Exceptions are objects, from subclasses of Dancer::Exception::Base.</p>
<p>However, for internal Dancer usage, we introduce a special class of exceptions, called Dancer::Continuation. Exceptions that are from this class are not caught with a &quot;catch&quot; block, but only with a &quot;continuation&quot;. That's a cheap way to implement a <i>workflow interruption</i>. Dancer users should ignore this feature.</p> <h3>What it means for Dancer users</h3>
<p>Users can throw and catch exceptions, using &quot;try&quot; and &quot;catch&quot;. They can reuse some Dancer core exceptions (&quot;Dancer::Exception::Base::*&quot;), but they can also create new exception classes, and use them for their own means. That way it's easy to use custom exceptions in a Dancer application. Have a look at &quot;register_exception&quot;, &quot;raise&quot;, and the methods in Dancer::Exception::Base.</p> <h2>METHODS</h2> <h3>try</h3>
<p>Same as in Try::Tiny</p> <h3>catch</h3>
<p>Same as in Try::Tiny. The exception can be retrieved as the first parameter:</p>

<pre>    try { ... } catch { my ($exception) = @_; };
</pre> <h3>continuation</h3>
<p>To be used by Dancer developers only, in Dancer core code.</p> <h3>raise</h3>
<pre>  # raise Dancer::Exception::Base::Custom
  raise Custom =&gt; &quot;user $username is unknown&quot;;
  # raise Dancer::Exception::Base::Custom::Frontend
  raise 'Custom::Frontend' =&gt; &quot;user $username is unknown&quot;;
  # same, raise Dancer::Exception::Base::Custom::Frontend
  raise custom_frontend =&gt; &quot;user $username is unknown&quot;;
  # raise My::Own::ExceptionSystem::Invalid::Login
  raise '+My::Own::ExceptionSystem::Invalid::Login' =&gt; &quot;user $username is unknown&quot;;
</pre>
<p>raise provides an easy way to throw an exception. First parameter is the name of the exception class, without the &quot;Dancer::Exception::&quot; prefix. other parameters are stored as <i>raising arguments</i> in the exception. Usually the parameters is an exception message, but it's left to the exception class implementation.</p>
<p>If the exception class name starts with a &quot;+&quot;, then the &quot;Dancer::Exception::&quot; won't be added. This allows one to build their own exception class hierarchy, but you should first look at &quot;register_exception&quot; before implementing your own class hierarchy. If you really wish to build your own exception class hierarchy, we recommend that all exceptions inherit of Dancer::Exception::. Or at least it should implement its methods.</p>
<p>The exception class can also be written as words separated by underscores, it'll be camelized automatically. So 'Exception::Foo' and 'exception_foo' are equivalent. Be careful, 'MyException' can't be written 'myexception', as it would be camelized into 'Myexception'.</p> <h3>register_exception</h3>
<p>This method allows one to register custom exceptions, usable by Dancer users in their route code (actually pretty much everywhere).</p>

<pre>  # simple exception
  register_exception ('InvalidCredentials',
                      message_pattern =&gt; &quot;invalid credentials : %s&quot;,
                     );
</pre>
<p>This registers a new custom exception. To use it, do:</p>

<pre>  raise InvalidCredentials =&gt; &quot;user Herbert not found&quot;;
</pre>
<p>The exception message can be retrieved with the &quot;$exception-&gt;message&quot; method, and we'll be &quot;invalid credentials : user Herbert not found&quot; (see methods in Dancer::Exception::Base)</p>

<pre>  # complex exception
  register_exception ('InvalidLogin',
                      composed_from =&gt; [qw(Fatal InvalidCredentials)],
                      message_pattern =&gt; &quot;wrong login or password&quot;,
                   );
</pre>
<p>In this example, the &quot;InvalidLogin&quot; is built as a composition of the &quot;Fatal&quot; and &quot;InvalidCredentials&quot; exceptions. See the &quot;does&quot; method in Dancer::Exception::Base.</p> <h3>registered_exceptions</h3>
<pre>  my @exception_classes = registered_exceptions;
</pre>
<p>Returns the list of exception class names. It will list core exceptions &quot;and&quot; custom exceptions (except the one you've registered with a leading &quot;+&quot;, see &quot;register_exception&quot;). The list is sorted.</p> <h2>GLOBAL VARIABLE</h2> <h3>$Dancer::Exception::Verbose</h3>
<p>When set to 1, exceptions will stringify with a long stack trace. This variable is similar to $Carp::Verbose. I recommend you use it like that:</p>

<pre>  local $Dancer::Exception::Verbose;
  $Dancer::Exception::Verbose = 1;
</pre>
<p>All the Carp global variables can also be used to alter the stacktrace generation.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

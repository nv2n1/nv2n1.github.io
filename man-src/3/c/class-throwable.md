---
title: "Class::Throwable(3)"
name: "class-throwable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-throwable/"
description: "Class::Throwable – A minimal lightweight exception class"
---

<p>Class::Throwable – A minimal lightweight exception class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::Throwable;     
  
  # simple usage
  eval {
      # code code code,
      if ($something_goes_wrong) {
          throw Class::Throwable "Something has gone wrong";
      }
  };
  if ($@) {
      # we just print out the exception message here
      print "There has been an exception: " $@-&gt;getMessage();  
      # but if we are debugging we get the whole
      # stack trace as well
      if (DEBUG) {
          print $@-&gt;getStackTraceAsString();
      }
  }
  
  # it can be used to catch perl exceptions
  # and wrap them in a Class::Throwable exception
  eval {
      # generate a perl exception
      eval "2 / 0";
      # then throw our own with the 
      # perl exception as a sub-exception
      throw Class::Throwable "Throwing an exception" =&gt; $@ if $@;
  };    
  if ($@) {
      # setting the verbosity to 
      # 2 gives a full stack trace
      # including any sub-exceptions
      # (see below for examples of 
      # this output format)
      $@-&gt;toString(2);  
  }
  
  # you can also declare inline exceptions
  use Class::Throwable qw(My::App::Exception::IllegalOperation);
  
  # set their global verbosity as well
  # with the class method
  My::App::Exception::IllegalOperation-&gt;setVerbosity(2);
  
  eval {
      throw My::App::Exception::IllegalOperation "Bad, real bad";
  };
  
  # can also declare subclasses of Class::Throwable 
  # in other files, then when you import them, you
  # can set their verbosity
  use My::Sub::Class::In::A::Separate::File (VERBOSE =&gt; 1);
  
  throw My::Sub::Class::In::A::Separate::File "This exception will use a verbosity of 1";
  
  # you can even create exceptions, then throw them later
  my $e = Class::Throwable-&gt;new("Things have gone bad, but I need to do something first", $@);
  
  # do something else ...
  
  # then throw the exception we created earlier
  throw $e</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a minimal lightweight exception object. It is meant to be a compromise between more basic solutions like Carp which can only print information and cannot handle exception objects, and more more complex solutions like Exception::Class which can be used to define complex inline exceptions and has a number of module dependencies.</p> <h3>Inline Exceptions</h3>
<p>You can easily create new exception classes inline by passing them with the &quot;use&quot; statment like this:</p>

<pre>  use Class::Throwable ('My::InlineException', 'My::Other::InlineException');
</pre>
<p>This is a quick and easy way to define arbitrary exception classes without the need to manually create separate files or packages for them. However, it should be noted that subclasses of Class::Throwable cannot be used to define inline exceptions. If you attempt to do this, an exception will be thrown.</p> <h3>Exception Verbosity</h3>
<p>Class::Throwable offers a number of different types of diagnostic outputs to suit your needs. Most of this is controlled through the verbosity levels. If the verbosity level is set to 0 or below, an empty string is returned. If the value is set to 1, then the exception's message is returned. If the value is set to 2 or above, a full stack trace along with full stack traces for all sub-exceptions are returned in the format shown in &quot;stackTraceToString&quot;. The default verbosity setting is 1.</p>
<p>There are a number of ways in which you can set the verbosity of the exceptions produced by Class::Throwable. The simplest way is as the argument to the &quot;toString&quot; method. Using this method will override any other settings you may have, and insure that the output of this method is as you ask it to be.</p>

<pre>  $@-&gt;toString(2);
</pre>
<p>However, to use this style properly, this requires that you test the value of $@ to be sure it is a Class::Throwable object. In some cases, this may not be an issue, while in others, it makes more sense to set verbosity on a wider scale.</p>
<p>For instance, if you define inline exceptions, then the simplest way to set a verbostity level for a particular inline exception is through the class method &quot;setVerbosity&quot;.</p>

<pre>  use Class::Throwable qw(My::InlineException);
  
  My::InlineException-&gt;setVerbosity(2);
</pre>
<p>This means that unless the &quot;toString&quot; verbosity argument overrides it, all <i>My::InlineException</i> exceptions will use a verbosity setting of 2. This method means that you can easily &quot;print&quot; the value of $@ and then any <i>My::InlineException</i> exceptions will be automatically stringified with a verbosity level of 2. This can simplify exception catching by reducing the need to inspect the value of $@.</p>
<p>If you defined your exceptions as subclasses of Class::Throwable and stored them in separate files, then another means of setting the verbosity level is to assign it in the &quot;use&quot; statement.</p>

<pre>  use My::SeparateFileSubClass::Exception (VERBOSE =&gt; 2);
</pre>
<p>This has the same effect as the &quot;setVerbosity&quot; class method, in fact, there is nothing to stop you from using the &quot;setVerbosity&quot; class method in this case if you like. This method can also be used on Class::Throwable itself, however, this does not set the verbosity level for all subclasses, only for Class::Throwable exceptions.</p>
<p>There is one last method which can be used. This method has the widest scope of all the methods. The variable $Class::Throwable::DEFAULT_VERBOSITY can be set. Setting this value will take effect if, 1) there is no value passed to the &quot;toString&quot; method and 2) no verbosity level has been set for the particular class, either through &quot;setVerbosity&quot; or the &quot;use&quot; statement.</p> <h3>Module exception retro-fitting</h3>
<p>It is possible to retrofit a module to use Class::Throwable exceptions if you want to. Basically this will allow modules which &quot;die&quot; with either strings or some other value, to throw Class::Throwable based exceptions. This feature is relatively new and should be considered to be experimental, any feedback on it is greatly appreciated.</p>
<p><b>NOTE:</b> It is important to do module retrofitting at the earliest possible moment (preferrably before the module you are retrofitting is compiled), as it will override &quot;die&quot; within a specified package.</p>
<p>Other than all this, retrofitting is quite simple. Here is a basic example:</p>

<pre>  use Class::Throwable retrofit =&gt; 'My::Class';
</pre>
<p>Now anytime &quot;die&quot; is called within <i>My::Class</i> the calls will get converted to a Class::Throwable instance. You can also control how exceptions are converted like so:</p>

<pre>  use Class::Throwable retrofit =&gt; 'My::Class' =&gt; sub { My::Exception-&gt;throw(@_) };
</pre>
<p>Now anytime &quot;die&quot; is called within <i>My::Class</i> the calls will get converted to a My::Exception instance instead. Or a slightly more complex examples like this:</p>

<pre>  use Class::Throwable retrofit =&gt; (
                'My::Class' =&gt; sub { 
                    My::IllegalOperation-&gt;throw(@_) if $_[0] =~ /^Illegal Operation/;
                    My::Exception-&gt;throw(@_);
                });
</pre>
<p>Now anytime &quot;die&quot; is called within <i>My::Class</i> the calls will get converted to a My::Exception instance unless the exception matches the reg-exp, in which case an My::IllegalOperation exception is thrown.</p>
<p>There are a couple of points to be made regarding this functionality. First, it will add another stack frame to your exceptions (the retrofit routine basically). This is probably avoidable, but as this is still experimental I wanted to keep things somewhat simple. And second, if you supply a custom &quot;die&quot; handler, you should be sure that it will &quot;die&quot; somewhere within that routine. If you do not, you may have many un-intended consequences.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><b>throw ($message, </b><b>$sub_exception</b><b>)</b></dt> 
<dd>The most common way to construct an exception object is to &quot;throw&quot; it. This method will construct the exception object, collect all the information from the call stack and then &quot;die&quot;. <p>The optional $message argument can be used to pass custom information along with the exception object. Commonly this will be a string, but this module makes no attempt to enforce that it be anything other than a scalar, so more complex references or objects can be used. If no $message is passed in, a default one will be constructed for you.</p> <p>The second optional argument, $sub_exception, can be used to retain information about an exception which has been caught but might not be appropriate to be re-thrown and is better wrapped within a new exception object. While this argument will commonly be another Class::Throwable object, that fact is not enforced so you can pass in normal string based perl exceptions as well.</p> <p>If this method is called as an instance method on an exception object pre-built with &quot;new&quot;, only then is the stack trace information populated and the exception is then passed to &quot;die&quot;.</p> </dd> 
<dt><b>new ($message, </b><b>$sub_exception</b><b>)</b></dt> 
<dd>This is an alternate means of creating an exception object, it is much like &quot;throw&quot;, except that it does not collect stack trace information or &quot;die&quot;. It stores the $message and $sub_exception values, and then returns the exception instance, to be possibly thrown later on.</dd>
</dl> <h3>Class Methods</h3>
<dl> 
<dt><b>setVerbosity ($verbosity)</b></dt> 
<dd>This is a class method, if it is called with an instance, and exception will be thrown. This class method can be used to set the verbosity level for a particular class. See the section &quot;Exception Verbosity&quot; above for more details.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt><b>getMessage</b></dt> 
<dd>This allows access to the message in the exception, to allow more granular exception reporting.</dd> 
<dt><b>getStackTrace</b></dt> 
<dd>This returns the raw stack trace information as an array of arrays. There are 10 values returned by &quot;caller&quot; ($package, $filename, $line, $subroutine, $hasargs, $wantarray, $evaltext, $is_require, $hints, $bitmask) we do not bother to capture the last two as they are subject to change and meant for internal use, all others are retained in the order returned by &quot;caller&quot;.</dd> 
<dt><b>hasSubException</b></dt> 
<dd>The returns true (1) if this exception has a sub-exception, and false (0) otherwise.</dd> 
<dt><b>getSubException</b></dt> 
<dd>This allows access to the stored sub-exception.</dd>
</dl> <h3>Output Methods</h3>
<p>This object overloads the stringification operator, and will call the &quot;toString&quot; method to perform that stringification.</p>
<dl> 
<dt><b>toString ($verbosity)</b></dt> 
<dd>This will print out the exception object's information at a variable level of verbosity which is specified be the optional argument $verbosity. See the section &quot;Exception Verbosity&quot; above for more details.</dd> 
<dt><b>stringValue</b></dt> 
<dd>This will return the normal perl stringified value of the object without going through the &quot;toString&quot; method.</dd> 
<dt><b>stackTraceToString</b></dt> 
<dd>This method is used to print the stack trace information, the stack trace is presented in the following format:  <pre>    |--[ main::foo called in my_script.pl line 12 ]
    |--[ main::bar called in my_script.pl line 14 ]
    |--[ main::baz called in my_script.pl line 16 ]
    </pre> </dd>
</dl> <h2>EXAMPLE OUTPUT</h2>
<p>Given the following code:</p>

<pre>  {
    package Foo;
    sub foo { eval { Bar::bar() }; throw Class::Throwable &quot;Foo!!&quot;, $@ }
    
    package Bar;
    sub bar { eval { Baz::baz() }; throw Class::Throwable &quot;Bar!!&quot;, $@ }
    
    package Baz;
    sub baz { throw Class::Throwable &quot;Baz!!&quot; }
  }
  eval { Foo::foo() };
  print $@-&gt;toString($verbosity) if $@;
</pre>
<p>If you were to print the exception with verbosity of 0, you would get no output at all. This mode can be used to suppress exception output if needed. If you were to print the exception with verbosity of 1, you would get this output.</p>

<pre>  Class::Throwable : Foo!!
</pre>
<p>If you were to print the exception with verbosity of 2, you would get this output.</p>

<pre>  Class::Throwable : Foo!!
    |--[ Foo::foo called in test.pl line 26 ]
    |--[ main::(eval) called in test.pl line 26 ]
    + Class::Throwable : Bar!!
        |--[ Bar::bar called in test.pl line 19 ]
        |--[ Foo::(eval) called in test.pl line 19 ]
        |--[ Foo::foo called in test.pl line 26 ]
        |--[ main::(eval) called in test.pl line 26 ]
        + Class::Throwable : Baz!!
            |--[ Baz::baz called in test.pl line 21 ]
            |--[ Bar::(eval) called in test.pl line 21 ]
            |--[ Bar::bar called in test.pl line 19 ]
            |--[ Foo::(eval) called in test.pl line 19 ]
            |--[ Foo::foo called in test.pl line 26 ]
            |--[ main::(eval) called in test.pl line 26 ]
</pre> <h2>BUGS</h2>
<p>None that I am aware of. Of course, if you find a bug, let me know, and I will be sure to fix it. This is based on code which has been heavily used in production sites for over 2 years now without incident.</p> <h2>CODE COVERAGE</h2>
<p>I use <b>Devel::Cover</b> to test the code coverage of my tests, below is the <b>Devel::Cover</b> report on this module test suite.</p>

<pre> ---------------------------- ------ ------ ------ ------ ------ ------ ------
 File                           stmt branch   cond    sub    pod   time  total
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
 Class/Throwable.pm            100.0   98.0   63.6  100.0  100.0  100.0   95.7
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
 Total                         100.0   98.0   63.6  100.0  100.0  100.0   95.7
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>SEE ALSO</h2>
<p>There are a number of ways to do exceptions with perl, I was not really satisifed with the way anyone else did them, so I created this module. However, if you find this module unsatisfactory, you may want to check these out.</p>
<dl> 
<dt>Throwable</dt> 
<dd>Throwable is a role for classes that are meant to be thrown as exceptions to standard program flow.</dd> 
<dt>Exception::Class</dt> 
<dd>This in one of the more common exception classes out there. It does an excellent job with it's default behavior, and allows a number of complex options which can likely serve any needs you might have. My reasoning for not using this module is that I felt these extra options made things more complex than they needed to be, it also introduced a number of dependencies. I am not saying this module is bloated at all, but that for me it was far more than I have found I needed. If you have heavy duty exception needs, this is your module.</dd> 
<dt>Error</dt> 
<dd>This is the classic perl exception module, complete with a try/catch mechanism. This module has a lot of bad karma associated with it because of the obscure nested closure memory leak that try/catch has. I never really liked the way its exception object Error::Simple did things either.</dd> 
<dt>Exception</dt> 
<dd>This module I have never really experimented with, so take my opinion with a large grain of salt. My problem with this module was always that it seemed to want to do too much. It attempts to make perl into a language with real exceptions, but messing with %SIG handlers and other such things. This can be dangerous territory sometimes, and for me, far more than my needs.</dd>
</dl> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

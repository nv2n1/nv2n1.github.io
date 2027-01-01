---
title: "Exception::Class(3)"
name: "exception-class"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exception-class/"
description: "Exception::Class – A module that allows you to declare real exception classes in Perl"
---

<p>Exception::Class – A module that allows you to declare real exception classes in Perl</p> <h2>VERSION</h2>
<p>version 1.45</p> <h2>SYNOPSIS</h2>
<pre><code>  use Exception::Class (
      'MyException',
      'AnotherException' =&gt; { isa =&gt; 'MyException' },
      'YetAnotherException' =&gt; {
          isa         =&gt; 'AnotherException',
          description =&gt; 'These exceptions are related to IPC'
      },
      'ExceptionWithFields' =&gt; {
          isa    =&gt; 'YetAnotherException',
          fields =&gt; [ 'grandiosity', 'quixotic' ],
          alias  =&gt; 'throw_fields',
      },
  );
  use Scalar::Util qw( blessed );
  use Try::Tiny;
  try {
      MyException-&gt;throw( error =&gt; 'I feel funny.' );
  }
  catch {
      die $_ unless blessed $_ &amp;&amp; $_-&gt;can('rethrow');
      if ( $_-&gt;isa('Exception::Class') ) {
          warn $_-&gt;error, "\n", $_-&gt;trace-&gt;as_string, "\n";
          warn join ' ', $_-&gt;euid, $_-&gt;egid, $_-&gt;uid, $_-&gt;gid, $_-&gt;pid, $_-&gt;time;
          exit;
      }
      elsif ( $_-&gt;isa('ExceptionWithFields') ) {
          if ( $_-&gt;quixotic ) {
              handle_quixotic_exception();
          }
          else {
              handle_non_quixotic_exception();
          }
      }
      else {
          $_-&gt;rethrow;
      }
  };
  # without Try::Tiny
  eval { ... };
  if ( my $e = Exception::Class-&gt;caught ) { ... }
  # use an alias - without parens subroutine name is checked at
  # compile time
  throw_fields error =&gt; "No strawberry", grandiosity =&gt; "quite a bit";</code></pre><h2>DESCRIPTION</h2>
<p><b>RECOMMENDATION 1</b>: If you are writing modern Perl code with Moose or Moo I highly recommend using Throwable instead of this module.</p>
<p><b>RECOMMENDATION 2</b>: Whether or not you use Throwable, you should use Try::Tiny.</p>
<p>Exception::Class allows you to declare exception hierarchies in your modules in a &quot;Java-esque&quot; manner.</p>
<p>It features a simple interface allowing programmers to 'declare' exception classes at compile time. It also has a base exception class, Exception::Class::Base, that can be easily extended.</p>
<p>It is designed to make structured exception handling simpler and better by encouraging people to use hierarchies of exceptions in their applications, as opposed to a single catch-all exception class.</p>
<p>This module does not implement any try/catch syntax. Please see the &quot;OTHER EXCEPTION MODULES (try/catch syntax)&quot; section for more information on how to get this syntax.</p>
<p>You will also want to look at the documentation for Exception::Class::Base, which is the default base class for all exception objects created by this module.</p> <h2>DECLARING EXCEPTION CLASSES</h2>
<p>Importing &quot;Exception::Class&quot; allows you to automagically create Exception::Class::Base subclasses. You can also create subclasses via the traditional means of defining your own subclass with @ISA. These two methods may be easily combined, so that you could subclass an exception class defined via the automagic import, if you desired this.</p>
<p>The syntax for the magic declarations is as follows:</p>

<pre>  'MANDATORY CLASS NAME' =&gt; \%optional_hashref
</pre>
<p>The hashref may contain the following options:</p>
<ul> <li>isa <p>This is the class's parent class. If this isn't provided then the class name in $Exception::Class::BASE_EXC_CLASS is assumed to be the parent (see below).</p> <p>This parameter lets you create arbitrarily deep class hierarchies. This can be any other Exception::Class::Base subclass in your declaration <i>or</i> a subclass loaded from a module.</p> <p>To change the default exception class you will need to change the value of $Exception::Class::BASE_EXC_CLASS <i>before</i> calling &quot;import&quot;. To do this simply do something like this:</p>  <pre>  BEGIN { $Exception::Class::BASE_EXC_CLASS = 'SomeExceptionClass'; }
    </pre> <p>If anyone can come up with a more elegant way to do this please let me know.</p> <p>CAVEAT: If you want to automagically subclass an Exception::Class::Base subclass loaded from a file, then you <i>must</i> compile the class (via use or require or some other magic) <i>before</i> you import &quot;Exception::Class&quot; or you'll get a compile time error.</p> </li> <li>fields <p>This allows you to define additional attributes for your exception class. Any field you define can be passed to the &quot;throw&quot; or &quot;new&quot; methods as additional parameters for the constructor. In addition, your exception object will have an accessor method for the fields you define.</p> <p>This parameter can be either a scalar (for a single field) or an array reference if you need to define multiple fields.</p> <p>Each field name must be a legal Perl identifier: it starts with a ASCII letter or underscore, and is followed by zero or more ASCII letters, ASCII digits, or underscores. If a field name does not match this, the creation of that exception class croaks.</p> <p>Fields will be inherited by subclasses.</p> </li> <li>alias <p>Specifying an alias causes this class to create a subroutine of the specified name in the <i>caller's</i> namespace. Calling this subroutine is equivalent to calling &quot;&lt;class&gt;-&gt;throw(@_)&quot; for the given exception class.</p> <p>Besides convenience, using aliases also allows for additional compile time checking. If the alias is called <i>without parentheses</i>, as in &quot;throw_fields &quot;an error occurred&quot;&quot;, then Perl checks for the existence of the &quot;throw_fields&quot; subroutine at compile time. If instead you do &quot;ExceptionWithFields-&gt;throw(...)&quot;, then Perl checks the class name at runtime, meaning that typos may sneak through.</p> </li> <li>description <p>Each exception class has a description method that returns a fixed string. This should describe the exception <i>class</i> (as opposed to any particular exception object). This may be useful for debugging if you start catching exceptions you weren't expecting (particularly if someone forgot to document them) and you don't understand the error messages.</p> </li>
</ul>
<p>The &quot;Exception::Class&quot; magic attempts to detect circular class hierarchies and will die if it finds one. It also detects missing links in a chain, for example if you declare Bar to be a subclass of Foo and never declare Foo.</p> <h2>Try::Tiny</h2>
<p>If you are interested in adding try/catch/finally syntactic sugar to your code then I recommend you check out Try::Tiny. This is a great module that helps you ignore some of the weirdness with &quot;eval&quot; and $@. Here's an example of how the two modules work together:</p>

<pre>  use Exception::Class ( 'My::Exception' );
  use Scalar::Util qw( blessed );
  use Try::Tiny;
  try {
      might_throw();
  }
  catch {
      if ( blessed $_ &amp;&amp; $_-&gt;isa('My::Exception') ) {
          handle_it();
      }
      else {
          die $_;
      }
  };
</pre>
<p>Note that you <b>cannot</b> use &quot;Exception::Class-&gt;caught&quot; with Try::Tiny.</p> <h2>Catching Exceptions Without Try::Tiny</h2>
<p>&quot;Exception::Class&quot; provides some syntactic sugar for catching exceptions in a safe manner:</p>

<pre>  eval {...};
  if ( my $e = Exception::Class-&gt;caught('My::Error') ) {
      cleanup();
      do_something_with_exception($e);
  }
</pre>
<p>The &quot;caught&quot; method takes a class name and returns an exception object if the last thrown exception is of the given class, or a subclass of that class. If it is not given any arguments, it simply returns $@.</p>
<p>You should <b>always</b> make a copy of the exception object, rather than using $@ directly. This is necessary because if your &quot;cleanup&quot; function uses &quot;eval&quot;, or calls something which uses it, then $@ is overwritten. Copying the exception preserves it for the call to &quot;do_something_with_exception&quot;.</p>
<p>Exception objects also provide a caught method so you can write:</p>

<pre>  if ( my $e = My::Error-&gt;caught ) {
      cleanup();
      do_something_with_exception($e);
  }
</pre> <h3>Uncatchable Exceptions</h3>
<p>Internally, the &quot;caught&quot; method will call &quot;isa&quot; on the exception object. You could make an exception &quot;uncatchable&quot; by overriding &quot;isa&quot; in that class like this:</p>

<pre> package Exception::Uncatchable;
 sub isa { shift-&gt;rethrow }
</pre>
<p>Of course, this only works if you always call &quot;Exception::Class-&gt;caught&quot; after an &quot;eval&quot;.</p> <h2>USAGE RECOMMENDATION</h2>
<p>If you're creating a complex system that throws lots of different types of exceptions, consider putting all the exception declarations in one place. For an app called Foo you might make a &quot;Foo::Exceptions&quot; module and use that in all your code. This module could just contain the code to make &quot;Exception::Class&quot; do its automagic class creation. Doing this allows you to more easily see what exceptions you have, and makes it easier to keep track of them.</p>
<p>This might look something like this:</p>

<pre>  package Foo::Bar::Exceptions;
  use Exception::Class (
      Foo::Bar::Exception::Senses =&gt;
          { description =&gt; 'sense-related exception' },
      Foo::Bar::Exception::Smell =&gt; {
          isa         =&gt; 'Foo::Bar::Exception::Senses',
          fields      =&gt; 'odor',
          description =&gt; 'stinky!'
      },
      Foo::Bar::Exception::Taste =&gt; {
          isa         =&gt; 'Foo::Bar::Exception::Senses',
          fields      =&gt; [ 'taste', 'bitterness' ],
          description =&gt; 'like, gag me with a spoon!'
      },
      ...
  );
</pre>
<p>You may want to create a real module to subclass Exception::Class::Base as well, particularly if you want your exceptions to have more methods.</p> <h3>Subclassing Exception::Class::Base</h3>
<p>As part of your usage of &quot;Exception::Class&quot;, you may want to create your own base exception class which subclasses Exception::Class::Base. You should feel free to subclass any of the methods documented above. For example, you may want to subclass &quot;new&quot; to add additional information to your exception objects.</p> <h2>Exception::Class FUNCTIONS</h2>
<p>The &quot;Exception::Class&quot; method offers one function, &quot;Classes&quot;, which is not exported. This method returns a list of the classes that have been created by calling the &quot;Exception::Class&quot; &quot;import&quot; method. Note that this is <i>all</i> the subclasses that have been created, so it may include subclasses created by things like CPAN modules, etc. Also note that if you simply define a subclass via the normal Perl method of setting @ISA or &quot;use base&quot;, then your subclass will not be included.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Exception-Class/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Exception-Class can be found at &lt;https://github.com/houseabsolute/Exception-Class&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexander Batyrshin &lt;0x62ash@gmail.com&gt;</li> <li>brian d foy &lt;brian.d.foy@gmail.com&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

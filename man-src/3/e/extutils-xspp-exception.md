---
title: "ExtUtils::XSpp::Exception(3)"
name: "extutils-xspp-exception"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-exception/"
description: "ExtUtils::XSpp::Exception – Map C++ exceptions to Perl exceptions"
---

<p>ExtUtils::XSpp::Exception – Map C++ exceptions to Perl exceptions</p> <h2>DESCRIPTION</h2>
<p>This class is both the base class for the different exception handling mechanisms and the container for the global set of exception mappings from C++ exceptions (indicated by a C++ data type to catch) to Perl exceptions. The Perl exceptions are implemented via croak().</p>
<p>The basic idea is that you can declare the C++ exception types that you want to handle and how you plan to do so by using the %exception directive in your XS++ (or better yet, in the XS++ typemap):</p>

<pre>  // OutOfBoundsException would have been declared
  // elsewhere as:
  //
  // class OutOfBoundsException : public std::exception {
  // public:
  //   OutOfBoundsException() {}
  //   virtual const char* what() const throw() {
  //     return &quot;You accessed me out of bounds, fool!&quot;;
  //   }
  // }
  
  %exception{outOfBounds}{OutOfBoundsException}{stdmessage};
</pre>
<p>If you know a function or method may throw &quot;MyOutOfBoundsException&quot;s, you can annotate the declaration in your XS++ as follows:</p>

<pre>  double get_from_array(unsigned int index)
    %catch{outOfBounds};
</pre>
<p>When &quot;get_from_array&quot; now throws an &quot;OutOfBoundsException&quot;, the user gets a Perl croak with the message &quot;Caught exception of type 'OutOfBoundsException': You accessed me out of bounds, fool!&quot;. There may be any number of %catch directives per method.</p>
<p><i>Note:</i> Why do we assign another name (&quot;outOfBounds&quot;) to the existing &quot;OutOfBoundsException&quot;? Because you may need to catch exceptions of the same C++ type with different handlers for different methods. You can, in principle, re-use the C++ exception class name for the exception <i>map</i> name, but that may be confusing to posterity.</p>
<p>Instead of adding %catch to methods, you may also specify exceptions that you wish to handle for all methods of a class:</p>

<pre>  class Foo %catch{SomeException,AnotherException} {
    ...
  };
</pre>
<p>The %catch{Foo,Bar,...} syntax is shorthand for &quot;%catch{Foo} %catch{Bar} ...&quot;. If there are exceptions to be caught both from the class and attached to a method directly, the exceptions that are attached to the method only will be handled first. No single type of exceptions will be handled more than once, therefore it is safe to use this precedence to re-order the class-global exception handling for a single method.</p>
<p>If there are no %catch decorators on a method, exceptions derived from &quot;std::exception&quot; will be caught with a generic &quot;stdmessage&quot; handler such as above. Even if there are %catch clauses for the given method, all otherwise uncaught exceptions will be caught with a generic error message for safety.</p> <h2>Exception handlers</h2>
<p>There are different cases of Perl exceptions that are implemented as sub-classes of &quot;ExtUtils::XSpp::Exception&quot;:</p>
<dl> 
<dt>ExtUtils::XSpp::Exception::simple</dt> 
<dd>implements the most general case of simply throwing a generic error message that includes the name of the C++ exception type.</dd> 
<dt>ExtUtils::XSpp::Exception::stdmessage</dt> 
<dd>handles C++ exceptions that are derived from &quot;std::exception&quot; and which provide a &quot;char* what()&quot; method that will provide an error message. The Perl-level error message will include the C++ exception type name and the exception's what() message.</dd> 
<dt>ExtUtils::XSpp::Exception::code</dt> 
<dd>allows the user to supply custom C/C++/XS code that will be included in the exception handler verbatim. The code has access to the exception object as the variable &quot;e&quot;. Your user supplied code is expected to propagate the exception to Perl by calling <b>croak()</b>.</dd> 
<dt>ExtUtils::XSpp::Exception::object</dt> 
<dd>maps C++ exceptions to throwing an instance of some Perl exception class. <p>Syntax:</p>  <pre>  %exception{myClassyException}{CppException}{object}{PerlClass};
    </pre> <p>Currently, this means just calling &quot;PerlClass-&gt;new()&quot; and then <b>die()</b>ing with that object in $@. There is no good way to pass information from the C++ exception object to the Perl object. Will change in future.</p> </dd> 
<dt>ExtUtils::XSpp::Exception::unknown</dt> 
<dd>is the default exception handler that is added to the list of handlers automatically during code generation. It simply throws an entirely unspecific error and catches the type &quot;...&quot; (meaning <i>anything</i>).</dd>
</dl>
<p>There is a special exception handler &quot;nothing&quot; which is always available:</p>

<pre>  int foo() %catch{nothing};
</pre>
<p>It indicates that the given method (or function) is to handle no exceptions. It squishes any exception handlers that might otherwise be inherited from the method's class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Exception&quot;.</p>
<p>Calls the &quot;$self-&gt;init(@_)&quot; method after construction. init() must be overridden in subclasses.</p> <h3>handler_code</h3>
<p>Unimplemented in this base class, but must be implemented in all actual exception classes.</p>
<p>Generates the &quot;catch(){}&quot; block of code for inclusion in the XS output. First (optional) argument is an integer indicating the number of spaces to use for the first indentation level.</p> <h3>indent_code</h3>
<p>Given a piece of code and a number of spaces to use for global indentation, indents the code and returns it.</p> <h3>cpp_type</h3>
<p>Fetches the C++ type of the exception from the &quot;type&quot; attribute and returns it.</p> <h2>ACCESSORS</h2> <h3>name</h3>
<p>Returns the name of the exception. This is the &quot;myException&quot; in &quot;%exception{myException}{char*}{handler}&quot;.</p> <h3>type</h3>
<p>Returns the ExtUtils::XSpp::Node::Type C++ type that is used for this exception. This is the &quot;char*&quot; in &quot;%exception{myException}{char*}{handler}&quot;.</p> <h2>CLASS METHODS</h2> <h3>add_exception</h3>
<p>Given an &quot;ExtUtils::XSpp::Exception&quot; object, adds this object to the global registry, potentially overwriting an exception map of the same name that was in effect before.</p> <h3>get_exception_for_name</h3>
<p>Given the XS++ name of the exception map, fetches the corresponding &quot;ExtUtils::XSpp::Exception&quot; object from the global registry and returns it. Croaks on error.</p>

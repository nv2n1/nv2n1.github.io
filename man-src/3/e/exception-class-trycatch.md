---
title: "Exception::Class::TryCatch(3)"
name: "exception-class-trycatch"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exception-class-trycatch/"
description: "Exception::Class::TryCatch – Syntactic try/catch sugar for use with Exception::Class"
---

<p>Exception::Class::TryCatch – Syntactic try/catch sugar for use with Exception::Class</p> <h2>VERSION</h2>
<p>version 1.13</p> <h2>SYNOPSIS</h2>
<pre><code>     use Exception::Class::TryCatch;
 
     # simple usage of catch()
 
     eval { Exception::Class::Base-&gt;throw('error') };
     catch my $err and warn $err-&gt;error;
 
     # catching only certain types or else rethrowing
 
     eval { Exception::Class::Base::SubClass-&gt;throw('error') };
     catch( my $err, ['Exception::Class::Base', 'Other::Exception'] )
         and warn $err-&gt;error; 
 
     # catching and handling different types of errors
 
     eval { Exception::Class::Base-&gt;throw('error') };
     if ( catch my $err ) {
         $err-&gt;isa('this') and do { handle_this($err) };
         $err-&gt;isa('that') and do { handle_that($err) };
     }
 
     # use "try eval" to push exceptions onto a stack to catch later
 
     try eval { 
         Exception::Class::Base-&gt;throw('error') 
     };
     do {
         # cleanup that might use "try/catch" again
     };
     catch my $err; # catches a matching "try"</code></pre><h2>DESCRIPTION</h2>
<p>Exception::Class::TryCatch provides syntactic sugar for use with Exception::Class using the familiar keywords &quot;try&quot; and &quot;catch&quot;. Its primary objective is to allow users to avoid dealing directly with $@ by ensuring that any exceptions caught in an &quot;eval&quot; are captured as Exception::Class objects, whether they were thrown objects to begin with or whether the error resulted from &quot;die&quot;. This means that users may immediately use &quot;isa&quot; and various Exception::Class methods to process the exception.</p>
<p>In addition, this module provides for a method to push errors onto a hidden error stack immediately after an &quot;eval&quot; so that cleanup code or other error handling may also call &quot;eval&quot; without the original error in $@ being lost.</p>
<p>Inspiration for this module is due in part to Dave Rolsky's article &quot;Exception Handling in Perl With Exception::Class&quot; in <i>The Perl Journal</i> (Rolsky 2004).</p>
<p>The &quot;try/catch&quot; syntax used in this module does not use code reference prototypes the way the Error.pm module does, but simply provides some helpful functionality when used in combination with &quot;eval&quot;. As a result, it avoids the complexity and dangers involving nested closures and memory leaks inherent in Error.pm (Perrin 2003).</p>
<p>Rolsky (2004) notes that these memory leaks may not occur in recent versions of Perl, but the approach used in Exception::Class::TryCatch should be safe for all versions of Perl as it leaves all code execution to the &quot;eval&quot; in the current scope, avoiding closures altogether.</p> <h2>USAGE</h2> <h3>&quot;catch&quot;</h3>
<pre>     # zero argument form
     my $err = catch;
 
     # one argument forms
     catch my $err;
     my $err = catch( [ 'Exception::Type', 'Exception::Other::Type' ] );
 
     # two argument form
     catch my $err, [ 'Exception::Type', 'Exception::Other::Type' ];
</pre>
<p>Returns an &quot;Exception::Class::Base&quot; object (or an object which is a subclass of it) if an exception has been caught by &quot;eval&quot;. If no exception was thrown, it returns &quot;undef&quot; in scalar context and an empty list in list context. The exception is either popped from a hidden error stack (see &quot;try&quot;) or, if the stack is empty, taken from the current value of $@.</p>
<p>If the exception is not an &quot;Exception::Class::Base&quot; object (or subclass object), an &quot;Exception::Class::Base&quot; object will be created using the string contents of the exception. This means that calls to &quot;die&quot; will be wrapped and may be treated as exception objects. Other objects caught will be stringified and wrapped likewise. Such wrapping will likely result in confusing stack traces and the like, so any methods other than &quot;error&quot; used on &quot;Exception::Class::Base&quot; objects caught should be used with caution.</p>
<p>&quot;catch&quot; is prototyped to take up to two optional scalar arguments. The single argument form has two variations.</p>
<ul> <li>If the argument is a reference to an array, any exception caught that is not of the same type (or a subtype) of one of the classes listed in the array will be rethrown.</li> <li>If the argument is not a reference to an array, &quot;catch&quot; will set the argument to the same value that is returned. This allows for the &quot;catch my $err&quot; idiom without parentheses.</li>
</ul>
<p>In the two-argument form, the first argument is set to the same value as is returned. The second argument must be an array reference and is handled the same as as for the single argument version with an array reference, as given above.</p> <h3>&quot;caught&quot; (DEPRECATED)</h3>
<p>&quot;caught&quot; is a synonym for &quot;catch&quot; for syntactic convenience.</p>
<p>NOTE: Exception::Class version 1.21 added a &quot;caught&quot; method of its own. It provides somewhat similar functionality to this subroutine, but with very different semantics. As this class is intended to work closely with Exception::Class, the existence of a subroutine and a method with the same name is liable to cause confusion and this method is deprecated and may be removed in future releases of Exception::Class::TryCatch.</p>
<p>This method is no longer exported by default.</p> <h3>&quot;try&quot;</h3>
<pre>     # void context
     try eval {
       # dangerous code
     };
     do {
       # cleanup code can use try/catch
     };
     catch my $err;
 
     # scalar context
     $rv = try eval { return $scalar };
 
     # list context
     @rv = try [ eval { return @array } ];
</pre>
<p>Pushes the current error ($@) onto a hidden error stack for later use by &quot;catch&quot;. &quot;try&quot; uses a prototype that expects a single scalar so that it can be used with eval without parentheses. As &quot;eval { BLOCK }&quot; is an argument to try, it will be evaluated just prior to &quot;try&quot;, ensuring that &quot;try&quot; captures the correct error status. &quot;try&quot; does not itself handle any errors -- it merely records the results of &quot;eval&quot;. &quot;try { BLOCK }&quot; will be interpreted as passing a hash reference and will (probably) not compile. (And if it does, it will result in very unexpected behavior.)</p>
<p>Since &quot;try&quot; requires a single argument, &quot;eval&quot; will normally be called in scalar context. To use &quot;eval&quot; in list context with &quot;try&quot;, put the call to &quot;eval&quot; in an anonymous array:</p>

<pre>   @rv = try [ eval {return @array} ];
</pre>
<p>When &quot;try&quot; is called in list context, if the argument to &quot;try&quot; is an array reference, &quot;try&quot; will dereference the array and return the resulting list.</p>
<p>In scalar context, &quot;try&quot; passes through the scalar value returned by &quot;eval&quot; without modifications -- even if that is an array reference.</p>

<pre>   $rv = try eval { return $scalar };
   $rv = try eval { return [ qw( anonymous array ) ] };
</pre>
<p>Of course, if the eval throws an exception, &quot;eval&quot; and thus &quot;try&quot; will return undef.</p>
<p>&quot;try&quot; must always be properly bracketed with a matching &quot;catch&quot; or unexpected behavior may result when &quot;catch&quot; pops the error off of the stack. &quot;try&quot; executes right after its &quot;eval&quot;, so inconsistent usage of &quot;try&quot; like the following will work as expected:</p>

<pre>     try eval {
         eval { die &quot;inner&quot; };
         catch my $inner_err
         die &quot;outer&quot; if $inner_err;
     };
     catch my $outer_err;
     # handle $outer_err;
</pre>
<p>However, the following code is a problem:</p>

<pre>     # BAD EXAMPLE
     try eval {
         try eval { die &quot;inner&quot; };
         die $@ if $@;
     };
     catch my $outer_err;
     # handle $outer_err;
</pre>
<p>This code will appear to run correctly, but &quot;catch&quot; gets the exception from the inner &quot;try&quot;, not the outer one, and there will still be an exception on the error stack which will be caught by the next &quot;catch&quot; in the program, causing unexpected (and likely hard to track) behavior.</p>
<p>In short, if you use &quot;try&quot;, you must have a matching &quot;catch&quot;. The problem code above should be rewritten as:</p>

<pre>     try eval {
         try eval { die &quot;inner&quot; };
         catch my $inner_err;
         $inner_err-&gt;rethrow if $inner_err;
     };
     catch my $outer_err;
     # handle $outer_err;
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>1.</dt> 
<dd>perrin. (2003), &quot;Re: Re2: Learning how to use the Error module by example&quot;, (perlmonks.org), Available: http://www.perlmonks.org/index.pl?node_id=278900 (Accessed September 8, 2004).</dd> 
<dt>2.</dt> 
<dd>Rolsky, D. (2004), &quot;Exception Handling in Perl with Exception::Class&quot;, <i>The Perl Journal</i>, vol. 8, no. 7, pp. 9-13</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Exception::Class</li> <li>Error -- but see (Perrin 2003) before using</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Exception-Class-TryCatch/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Exception-Class-TryCatch&gt;</p>

<pre>  git clone https://github.com/dagolden/Exception-Class-TryCatch.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

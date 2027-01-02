---
title: "Test::ExpectAndCheck(3)"
name: "test-expectandcheck"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-expectandcheck/"
description: "\"Test::ExpectAndCheck\" – \"expect/check\"-style unit testing with object methods"
---

<p>&quot;Test::ExpectAndCheck&quot; – &quot;expect/check&quot;-style unit testing with object methods</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More;
   use Test::ExpectAndCheck;
   my ( $controller, $mock ) = Test::ExpectAndCheck-&gt;create;
   {
      $controller-&gt;expect( act =&gt; 123, 45 )
         -&gt;will_return( 678 );
      is( $mock-&gt;act( 123, 45 ), 678, '$mock-&gt;act returns result' );
      $controller-&gt;check_and_clear( '-&gt;act' );
   }
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>This package creates objects that assist in writing unit tests with mocked object instances. Each mock instance will expect to receive a given list of method calls. Each method call is checked that it received the right arguments, and will return a prescribed result. At the end of each test, each object is checked to ensure all the expected methods were called.</p> <h3>Verbose Mode</h3>
<p>Sometimes when debugging a failing test it can be useful to see a log of which expectations have been called. By setting the $VERBOSE package variable to a true value, extra printing will happen during the test.</p>

<pre>   {
      local $Test::ExpectAndCheck::VERBOSE = 1;
      $controller-&gt;expect( ... );
      ...
   }
</pre>
<p>This is printed directly to &quot;STDERR&quot; and is intended for temporary debugging during development.</p> <h2>METHODS</h2> <h3>create</h3>
<pre>   ( $controller, $mock ) = Test::ExpectAndCheck-&gt;create( %params );
</pre>
<p>Objects are created in &quot;entangled pairs&quot; by the &quot;create&quot; method. The first object is called the &quot;controller&quot;, and is used by the unit testing script to set up what method calls are to be expected, and what their results shall be. The second object is the &quot;mock&quot;, the object to be passed to the code being tested, on which the expected method calls are (hopefully) invoked. It will have whatever interface is implied by the method call expectations.</p>
<p>Takes the following optional named parameters:</p>
<dl> 
<dt>isa</dt> 
<dd> <pre>   isa =&gt; [qw( Some Class Names )],
    </pre> <p><i>Since version 0.08.</i></p> <p>Specifies a list of class names that the mock object will claim to be if interrogated by its &quot;isa&quot; method. This is useful if the code under test will use an &quot;-&gt;isa&quot; check on the passed-in mocking object and therefore it needs to pretend to be of some particular class.</p> <p>Note though that no <i>actual</i> method inheritence will take place here. This simply provides the &quot;isa&quot; method. Any actual required behaviour will still have to be created using the &quot;expect&quot; or &quot;whenever&quot; methods as usual.</p> </dd>
</dl> <h3>expect</h3>
<pre>   $exp = $controller-&gt;expect( $method, @args );
</pre>
<p>Specifies that the mock will expect to receive a method call of the given name, with the given arguments.</p>
<p>The argument values are compared using &quot;cmp_deeply&quot; in Test::Deep. Values can be specified literally, or using any of the &quot;Special Comparisons&quot; defined by Test::Deep. Additionally, the &quot;namedargs&quot; function listed below can also appear as the final argument test.</p>
<p>The test script can call the &quot;will_return&quot; or &quot;will_throw&quot; methods on the expectation to set what the result of invoking this method will be.</p> <h3>whenever</h3>
<pre>   $exp = $controller-&gt;whenever( $method, @args );
</pre>
<p><i>Since version 0.05.</i></p>
<p>Specifies that the mock might expect to receive method calls of the given name with the given arguments. These expectations are not expired once called, nor do they expect to be called in any particular order. Furthermore it is not a test failure for one of these not to be invoked at all.</p>
<p>These expectations do not directly form part of the test assertions checked by the &quot;check_and_clear&quot; method, but they may be useful to assist the code under test, such as providing support behaviours that it may rely on but would make the test script too fragile if spelled out in full using a regular &quot;expect&quot;.</p>
<p>These expectations are only used as a fallback mechanism, if the next real &quot;expect&quot;-based expectation does not match a method call. Individual special cases can still be set up using &quot;expect&quot; even though a &quot;whenever&quot; exists that might also match it.</p>
<p>As with &quot;expect&quot;, the argument values are compared using &quot;Test::Deep&quot;, and results can be set with &quot;will_return&quot; or &quot;will_throw&quot;.</p> <h3>check_and_clear</h3>
<pre>   $controller-&gt;check_and_clear( $name );
</pre>
<p>Checks that by now, every expected method has been called, and emits a new test output line via Test::Builder. Regardless, the expectations are also cleared out ready for the start of the next test.</p> <h2>FUNCTIONS</h2> <h3>namedargs</h3>
<pre>   $cmp = namedargs(name =&gt; $val, ...)
</pre>
<p><i>Since version 0.07.</i></p>
<p>This exportable function may be used as the final argument to an &quot;expect&quot; or &quot;whenever&quot; expectation, to indicate that all of the remaining arguments passed at that position should be treated like named parameters in a list of key/value pairs. This makes then insensitive to the order that the values are passed by the caller.</p>
<p>Each value given can be a literal value or a special comparison from &quot;Test::Deep&quot;.</p>
<p>For example, this simple expectation will fail 50% of the time due to hash order randomisation:</p>

<pre>   $controller-&gt;expect( m =&gt; x =&gt; &quot;X&quot;, y =&gt; &quot;Y&quot; );
   my %args = ( x =&gt; &quot;X&quot;, y =&gt; &quot;Y&quot; );
   $puppet-&gt;m( %args );
</pre>
<p>This is solved by using the namedargs() function.</p>

<pre>   use Test::ExpectAndCheck 'namedargs';
   $controller-&gt;expect( m =&gt; namedargs(x =&gt; &quot;X&quot;, y =&gt; &quot;Y&quot;) );
</pre>
<p>Additionally, positional arguments may appear before this call.</p>

<pre>   $controller-&gt;expect( n =&gt; 1, 2, namedargs(x =&gt; &quot;X&quot;, y =&gt; &quot;Y&quot;) );
   $puppet-&gt;n( $one, $two, %args );
</pre> <h2>EXPECTATIONS</h2>
<p>Each value returned by the &quot;expect&quot; method is an &quot;expectation&quot;, an object that represents one expected method call, the arguments it should receive, and the return value it should provide.</p> <h3>will_return</h3>
<pre>   $exp-&gt;will_return( @result );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Sets the result that will be returned by this method call.</p>
<p>This method used to be named &quot;returns&quot;, which should be avoided in new code. Uses of the old name will print a deprecation warning.</p> <h3>will_return_using</h3>
<pre>   $exp-&gt;will_return_using( sub ($args) { ... } );
</pre>
<p><i>Since version 0.05.</i></p>
<p>Sets the result that will be returned, calculated by invoking the code.</p>
<p>The code block is invoked at the time that a result is needed. It is invoked with an array reference containing the arguments to the original method call. This is especially useful for expectations created using &quot;whenever&quot;.</p>
<p><i>Since version 0.06</i> the code block is passed a reference to the caller's actual arguments array, and therefore can modify values in it if required - e.g. when trying to mock functions such as open() or sysread() which modify lvalues passed in as arguments.</p>
<p>There is no corresponding &quot;will_throw_using&quot;, but an exception thrown by this code will be seen by the calling code.</p> <h3>will_throw</h3>
<pre>   $exp-&gt;will_throw( $e );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Sets the exception that will be thrown by this method call.</p>
<p>This method used to be named &quot;throws&quot;, which should be avoided in new code.</p> <h3>will_also</h3>
<pre>   $exp-&gt;will_also( sub { ... } );
</pre>
<p><i>Since version 0.04.</i></p>
<p>Adds extra code which is run when the expected method is called, in addition to generating the result value or exception.</p>
<p>When invoked, the code body is invoked in void context with no additional arguments.</p> <h3>indefinitely</h3>
<pre>   $exp-&gt;indefinitely;
</pre>
<p><i>Since version 0.05.</i></p>
<p>On an expectation created using &quot;whenever&quot;, this expectation will not be cleared by &quot;check_and_clear&quot;, effectively establishing its effects for the entire lifetime of the test script.</p>
<p>On an expectation created using &quot;expect&quot; this has no effect; such an expectation will still be cleared as usual.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

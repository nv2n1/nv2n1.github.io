---
title: "Test2::Tools::Refcount(3)"
name: "test2-tools-refcount"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-refcount/"
description: "\"Test2::Tools::Refcount\" – assert reference counts on objects"
---

<p>&quot;Test2::Tools::Refcount&quot; – assert reference counts on objects</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test2::Tools::Refcount;
   use Some::Class;
   my $object = Some::Class-&gt;new();
   is_oneref( $object, '$object has a refcount of 1' );
   my $otherref = $object;
   is_refcount( $object, 2, '$object now has 2 references' );</code></pre><h2>DESCRIPTION</h2>
<p>The Perl garbage collector uses simple reference counting during the normal execution of a program. This means that cycles or unweakened references in other parts of code can keep an object around for longer than intended. To help avoid this problem, the reference count of a new object from its class constructor ought to be 1. This way, the caller can know the object will be properly DESTROYed when it drops all of its references to it.</p>
<p>This module provides two test functions to help ensure this property holds for an object class, so as to be polite to its callers.</p>
<p>If the assertion fails; that is, if the actual reference count is different to what was expected, either of the following two modules may be used to assist the developer in finding where the references are.</p>
<dl> 
<dt>•</dt> 
<dd>If Devel::MAT is installed, this test module will use it to dump the state of the memory after a failure. It will create a <i>.pmat</i> file named the same as the unit test, but with the trailing <i>.t</i> suffix replaced with <i>-TEST.pmat</i> where &quot;TEST&quot; is the number of the test that failed (in case there was more than one).</dd>
</dl>
<p>See the examples below for more information.</p> <h2>FUNCTIONS</h2> <h3>is_refcount</h3>
<pre>   is_refcount( $object, $count, $name )
</pre>
<p>Test that $object has $count references to it.</p> <h3>is_oneref</h3>
<pre>   is_oneref( $object, $name )
</pre>
<p>Assert that the $object has only 1 reference to it.</p> <h3>refcount</h3>
<pre>   $count = refcount( $object )
</pre>
<p>Returns the reference count of the given object as used by the test functions. This is useful for making tests that don't care what the count is before they start, but simply assert that the count hasn't changed by the end.</p>

<pre>   use Test2::Tools::Refcount import =&gt; [qw( is_refcount refcount )];
   {
      my $count = refcount( $object );
      do_something( $object );
      is_refcount( $object, $count, 'do_something() preserves refcount' );
   }
</pre> <h2>EXAMPLE</h2>
<p>Suppose, having written a new class &quot;MyBall&quot;, you now want to check that its constructor and methods are well-behaved, and don't leak references. Consider the following test script:</p>

<pre>   use Test::More tests =&gt; 2;
   use Test2::Tools::Refcount;
   use MyBall;
   my $ball = MyBall-&gt;new();
   is_oneref( $ball, 'One reference after construct' );
   $ball-&gt;bounce;
   # Any other code here that might be part of the test script
   is_oneref( $ball, 'One reference just before EOF' );
</pre>
<p>The first assertion is just after the constructor, to check that the reference returned by it is the only reference to that object. This fact is important if we ever want &quot;DESTROY&quot; to behave properly. The second call is right at the end of the file, just before the main scope closes. At this stage we expect the reference count also to be one, so that the object is properly cleaned up.</p>
<p>Suppose, when run, this produces the following output (presuming Devel::MAT::Dumper is available):</p>

<pre>   1..2
   ok 1 - One reference after construct
   not ok 2 - One reference just before EOF
   #   Failed test 'One reference just before EOF'
   #   at ex.pl line 26.
   #   expected 1 references, found 2
   # SV address is 0x55e14c310278
   # Writing heap dump to ex-2.pmat
   # Looks like you failed 1 test of 2.
</pre>
<p>This has written a <i>ex-2.pmat</i> file we can load using the &quot;pmat&quot; shell and use the &quot;identify&quot; command on the given address to find where it went:</p>

<pre>   $ pmat ex-2.pmat 
   Perl memory dumpfile from perl 5.28.1 threaded
   Heap contains 25233 objects
   pmat&gt; identify 0x55e14c310278
   HASH(0)=MyBall at 0x55e14c310278 is:
   ├─(via RV) the lexical $ball at depth 1 of CODE() at 0x55e14c3104a0=main_cv, which is:
   │ └─the main code
   └─(via RV) value {self} of HASH(2) at 0x55e14cacb860, which is (*A):
     └─(via RV) value {cycle} of HASH(2) at 0x55e14cacb860, which is:
       itself
</pre>
<p>(This document isn't intended to be a full tutorial on Devel::MAT and the &quot;pmat&quot; shell; for that see Devel::MAT::UserGuide).</p>
<p>From this output, we can see that the constructor was well-behaved, but that a reference was leaked by the end of the script - the reference count was 2, when we expected just 1. Reading the trace output, we can see that there were 2 references that could be found - one stored in the $ball lexical in the main program, and one stored in a HASH. Since we expected to find the $ball lexical variable, we know we are now looking for a leak in a hash somewhere in the code. From reading the test script, we can guess this leak is likely to be in the <b>bounce()</b> method. Furthermore, we know that the reference to the object will be stored in a HASH in a member called &quot;self&quot;.</p>
<p>By reading the code which implements the <b>bounce()</b> method, we can see this is indeed the case:</p>

<pre>   sub bounce
   {
      my $self = shift;
      my $cycle = { self =&gt; $self };
      $cycle-&gt;{cycle} = $cycle;
   }
</pre>
<p>From reading the tracing output, we find that the HASH this object is referenced in also contains a reference to itself, in a member called &quot;cycle&quot;. This comes from the last line in this function, a line that purposely created a cycle, to demonstrate the point. While a real program probably wouldn't do anything quite this obvious, the trace would still be useful in finding the likely cause of the leak.</p>
<p>If &quot;Devel::MAT::Dumper&quot; is not available, then these detailed traces will not be produced. The basic reference count testing will still take place, but a smaller message will be produced:</p>

<pre>   1..2
   ok 1 - One reference after construct
   not ok 2 - One reference just before EOF
   #   Failed test 'One reference just before EOF'
   #   at demo.pl line 16.
   #   expected 1 references, found 2
   # Looks like you failed 1 test of 2.
</pre> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Temporaries created on the stack <p>Code which creates temporaries on the stack, to be released again when the called function returns does not work correctly on perl 5.8 (and probably before). Examples such as</p>  <pre>   is_oneref( [] );
    </pre> <p>may fail and claim a reference count of 2 instead.</p> <p>Passing a variable such as</p>  <pre>   my $array = [];
   is_oneref( $array );
    </pre> <p>works fine. Because of the intention of this test module; that is, to assert reference counts on some object stored in a variable during the lifetime of the test script, this is unlikely to cause any problems.</p> </dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Peter Rabbitson &lt;ribasushi@cpan.org&gt; - for suggesting using core's &quot;B&quot; instead of &quot;Devel::Refcount&quot; to obtain refcounts</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

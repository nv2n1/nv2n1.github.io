---
title: "Test::Exception::LessClever(3)"
name: "test-exception-lessclever"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-exception-lessclever/"
description: "Test::Exception::LessClever – (DEPRECATED) Test::Exception simplified"
---

<p>Test::Exception::LessClever – (DEPRECATED) Test::Exception simplified</p> <h2>DEPRECATION NOTICE</h2>
<p>*** This module is deprecated: please do not use it! ***</p>
<p>An alternative to Test::Exception that is much simpler. This alternative does not use fancy stack tricks to hide itself. The idea here is to keep it simple. This also solves the Test::Exception bug where some dies will be hidden when a DESTROY method calls eval. If a DESTROY method masks $@ a warning will be generated as well.</p> <h2>WHY REWRITE TEST-EXCEPTION</h2>
<p>Here is an IRC log.</p>

<pre>    &lt;Exodist&gt; wtf? Bizarre copy of HASH in sassign at /usr/lib64/perl5/5.10.1/Carp/Heavy.pm line 104
    &lt;Exodist&gt; hmm, it doesn't happen when I step through the debugger, that sure is helpful yessir
    &lt;Exodist&gt; hmm, throws_ok or dies_ok { stuff that croaks in a package used by the one being tested }, at least in this case causes that error. If I change it to eval {}; ok( $@ ); like( $@, qr// ); it works fine
    &lt;Exodist&gt; Ah-Ha,   earlier when I mentioned I stopped using throws_ok because of something I could not remember, this was it, I stumbled on it again!
    &lt;confound&gt; probably because throws_ok tries to do clever things to fiddle with the call stack to make it appear as though its guts are not being called
    &lt;confound&gt; less clever would be more useful
</pre> <h2>SYNOPSIS</h2>
<p>Pretty much a clone of Test::Exception Refer to those docs for more details.</p><pre><code>    use Test::More;
    use Test::Exception;
    dies_ok { die( 'xxx' )} "Should die";
    lives_ok { 1 } "Should live";
    throws_ok { die( 'xxx' )} qr/xxx/, "Throws 'xxx'";
    lives_and { ok( 1, "We did not die" )} "Ooops we died";
    done_testing;</code></pre><h2>EXPORTABLE FUNCTIONS</h2>
<dl> 
<dt>$status = live_or_die( sub { ... }, $name )</dt> 
 
<dt>($status, $msg) = live_or_die( sub { ... }, $name )</dt> 
<dd>Check if the code lives or dies. In scalar context returns true or false. In array context returns the same true or false with the error message. If the return is true the error message will be something along the lines of 'did not die' but this may change in the future. <p>Will generate a warning if the test dies, $@ is empty AND called in array context. This usually occurs when an objects DESTROY method calls eval and masks $@.</p> <p>*NOT EXPORTED BY DEFAULT*</p> </dd> 
<dt>lives_ok( sub { ... }, $name )</dt> 
<dd>Test passes if the sub does not die, false if it does.</dd> 
<dt>dies_ok( sub { ... }, $name )</dt> 
<dd>Test passes if the sub dies, false if it does not.</dd> 
<dt>throws_ok( sub { ... }, qr/message/, $name )</dt> 
<dd>Check that the sub dies, and that it throws an error that matches the regex. <p>Test fails is the sub does not die, or if the message does not match the regex.</p> </dd> 
<dt>lives_and( sub {...}, $name )</dt> 
<dd>Fails with $name if the sub dies, otherwise is passive. This is useful for running a test that could die. If it dies there is a failure, if it lives it is responsible for itself.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Test::Fatal</li> <li>Test::Exception</li>
</ul> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Test-Exception-LessClever is free software; Standard perl licence.</p>
<p>Test-Exception-LessClever is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>

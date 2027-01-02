---
title: "Catalyst::Middleware::Stash(3)"
name: "catalyst-middleware-stash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-middleware-stash/"
description: "Catalyst::Middleware::Stash – The Catalyst stash - in middleware"
---

<p>Catalyst::Middleware::Stash – The Catalyst stash - in middleware</p> <h2>DESCRIPTION</h2>
<p>We've moved the Catalyst stash to middleware. Please don't use this directly since it is likely to move off the Catalyst namespace into a stand alone distribution</p>
<p>We store a coderef under the &quot;PSGI_KEY&quot; which can be dereferenced with key values or nothing to access the underlying hashref.</p>
<p>Anything placed into the stash will be available in the stash of any 'mounted' Catalyst applications. A mounted Catalyst application may set the stash and 'pass back' information to the parent application. Non Catalyst applications may use this middleware to access and set stash values.</p>
<p>Please note I highly recommend having a stronger interface than a stash key between applications.</p>
<p>For more information the current test case t/middleware-stash.t is the best documentation.</p> <h2>SUBROUTINES</h2>
<p>This class defines the following subroutines.</p> <h3>PSGI_KEY</h3>
<p>Returns the hash key where we store the stash. You should not assume the string value here will never change! Also, its better to use &quot;get_stash&quot; or &quot;stash&quot;.</p> <h3>get_stash</h3>
<p>Expect: $psgi_env.</p>
<p>Exportable subroutine.</p>
<p>Get the stash out of the $env.</p> <h3>stash</h3>
<p>Expects: An object that does &quot;env&quot; and arguments</p>
<p>Exportable subroutine.</p>
<p>Given an object with a method &quot;env&quot; get or set stash values, either as a method or via hashref modification. This stash is automatically reset for each request (it is not persistent or shared across connected clients. Stash key / value are stored in memory.</p>

<pre>    use Plack::Request;
    use Catalyst::Middleware::Stash 'stash';
    my $app = sub {
      my $env = shift;
      my $req = Plack::Request-&gt;new($env);
      my $stashed = $req-&gt;stash-&gt;{in_the_stash};  # Assume the stash was previously populated.
      return [200, ['Content-Type' =&gt; 'text/plain'],
        [&quot;I found $stashed in the stash!&quot;]];
    };
</pre>
<p>If the stash does not yet exist, an exception is thrown.</p> <h2>METHODS</h2>
<p>This class defines the following methods.</p> <h3>call</h3>
<p>Used by plack to call the middleware</p>

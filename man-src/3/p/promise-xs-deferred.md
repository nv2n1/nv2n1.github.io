---
title: "Promise::XS::Deferred(3)"
name: "promise-xs-deferred"
section: "3"
letter: "p"
url: "/docs/linux/man/3-promise-xs-deferred/"
description: "Promise::XS::Deferred – deferred object"
---

<p>Promise::XS::Deferred – deferred object</p> <h2>SYNOPSIS</h2>
<pre><code>See Promise::XS.</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a promise’s “producer” behavior. It is not to be instantiated directly, but rather via Promise::XS.</p> <h2>BASIC METHODS</h2>
<p>The following are what’s needed to implement normal promise workflows:</p> <h3>$obj = <i>OBJ</i>-&gt;resolve( @ARGUMENTS )</h3>
<p>Resolves <i>OBJ</i>’s promise, assigning the given @ARGUMENTS as the value. Returns <i>OBJ</i>.</p>
<p><b>IMPORTANT:</b> Behavior here is <b>not</b> defined if anything in @ARGUMENTS is itself a promise.</p> <h3>$obj = <i>OBJ</i>-&gt;reject( @ARGUMENTS )</h3>
<p>Like resolve() but rejects the promise instead.</p> <h2>ADDITIONAL METHODS</h2> <h3>$yn = <i>OBJ</i>-&gt;<b>is_pending()</b></h3>
<p>Returns a boolean that indicates whether the promise is still pending (as opposed to resolved or rejected).</p>
<p>This shouldn’t normally be necessary but can be useful in debugging.</p>
<p>For compatibility with preexisting promise libraries, is_in_progress() exists as an alias for this logic.</p> <h3>$obj = <i>OBJ</i>-&gt;<b>clear_unhandled_rejection()</b></h3>
<p>Ordinarily, if a promise’s rejection is “unhandled”, a warning about the unhandled rejection is produced. Call this after reject() to silence that warning. (It’s generally better, of course, to handle all errors.)</p>

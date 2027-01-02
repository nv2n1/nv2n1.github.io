---
title: "Plack::Session::State(3)"
name: "plack-session-state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-state/"
description: "Plack::Session::State – Basic parameter-based session state"
---

<p>Plack::Session::State – Basic parameter-based session state</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  use Plack::Session::State;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session',
          state =&gt; Plack::Session::State-&gt;new;
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This will maintain session state by passing the session through the request params. It does not do this automatically though, you are responsible for passing the session param.</p>
<p>This should be considered the state &quot;base&quot; class (although subclassing is not a requirement) and defines the spec for all <b>Plack::Session::State::*</b> modules. You will only need to override a couple methods if you do subclass. See Plack::Session::State::Cookie for an example of this.</p>
<p><b>WARNING</b>: parameter based session ID management makes session fixation really easy, and that makes your website vulnerable. You should really avoid using this state in the production environment except when you have to deal with legacy HTTP clients that do not support cookies.</p>
<p>In the future this parameter based state handling will be removed from this base class and will be moved to its own State class.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ( </b><b>%params</b><b> )</b></dt> 
<dd>The %params can include <i>session_key</i>, <i>sid_generator</i> and <i>sid_checker</i> however in both cases a default will be provided for you.</dd> 
<dt><b>session_key</b></dt> 
<dd>This is the name of the session key, it defaults to 'plack_session'.</dd> 
<dt><b>sid_generator</b></dt> 
<dd>This is a CODE ref used to generate unique session ids, by default it will generate a SHA1 using fairly sufficient entropy. If you are concerned or interested, just read the source.</dd> 
<dt><b>sid_validator</b></dt> 
<dd>This is a regex used to validate requested session id.</dd>
</dl> <h3>Session ID Managment</h3>
<dl> 
<dt><b>get_session_id ( </b><b>$env</b><b> )</b></dt> 
<dd>This is the method used to extract the session id from a $env. Subclasses will often only need to override this method and the &quot;finalize&quot; method.</dd> 
<dt><b>validate_session_id ( </b><b>$session_id</b><b> )</b></dt> 
<dd>This will use the &quot;sid_validator&quot; regex and confirm that the $session_id is valid.</dd> 
<dt><b>extract ( </b><b>$env</b><b> )</b></dt> 
<dd>This will attempt to extract the session from a $env by looking for the &quot;session_key&quot; in the request params. It will then check to see if the session is valid and that it has not expired. It will return the session id if everything is good or undef otherwise.</dd> 
<dt><b>generate ( </b><b>$request</b><b> )</b></dt> 
<dd>This will generate a new session id using the &quot;sid_generator&quot; callback. The $request argument is not used by this method but is there for use by subclasses. The $request is expected to be a Plack::Request instance or an object with an equivalent interface.</dd> 
<dt><b>finalize ( </b><b>$session_id</b><b>, </b><b>$response</b><b> )</b></dt> 
<dd>Given a $session_id and a $response this will perform any finalization necessary to preserve state. This method is called by the Plack::Session &quot;finalize&quot; method. The $response is expected to be a Plack::Response instance or an object with an equivalent interface.</dd>
</dl> <h3>Session Expiration Handling</h3>
<dl> 
<dt><b>expire_session_id ( </b><b>$id</b><b>, </b><b>$response</b><b> )</b></dt> 
<dd>This will mark the session for $id as expired. This method is called by the Plack::Session &quot;expire&quot; method.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan.little@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

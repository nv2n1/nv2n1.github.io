---
title: "Net::Async::IRC(3)"
name: "net-async-irc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-irc/"
description: "\"Net::Async::IRC\" – use IRC with \"IO::Async\""
---

<p>&quot;Net::Async::IRC&quot; – use IRC with &quot;IO::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   use Net::Async::IRC;
   my $loop = IO::Async::Loop-&gt;new;
   my $irc = Net::Async::IRC-&gt;new(
      on_message_text =&gt; sub {
         my ( $self, $message, $hints ) = @_;
         print "$hints-&gt;{prefix_name} says: $hints-&gt;{text}\n";
      },
   );
   $loop-&gt;add( $irc );
   await $irc-&gt;login(
      nick =&gt; "MyName",
      host =&gt; "irc.example.org",
   );
   await $irc-&gt;do_PRIVMSG( target =&gt; "YourName", text =&gt; "Hello world!" );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This object class implements an asynchronous IRC client, for use in programs based on IO::Async.</p>
<p>Most of the actual IRC message handling behaviour is implemented by the parent class Net::Async::IRC::Protocol.</p>
<p>Most of the behaviour related to being an IRC client is implemented by the parent class Protocol::IRC::Client.</p>
<p>The following documentation may make mention of these above two parent classes; the reader should make reference to them when required.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>nick =&gt; STRING</dt> 
 
<dt>user =&gt; STRING</dt> 
 
<dt>realname =&gt; STRING</dt> 
<dd>Connection details. See also &quot;connect&quot;, &quot;login&quot;. <p>If &quot;user&quot; is not supplied, it will default to either $ENV{LOGNAME} or the current user's name as supplied by &quot;getpwuid()&quot; or &quot;Win32::LoginName()&quot;.</p> <p>If unconnected, changing these properties will set the default values to use when logging in.</p> <p>If logged in, changing the &quot;nick&quot; property is equivalent to calling &quot;change_nick&quot;. Changing the other properties will not take effect until the next login.</p> </dd> 
<dt>use_caps =&gt; ARRAY of STRING</dt> 
<dd>Attempts to negotiate IRC v3.1 CAP at connect time. The array gives the names of capabilities which will be requested, if the server supports them. <p>If the &quot;sasl&quot; capability is requested and supported by the server, the &quot;login&quot; method will use that.</p> </dd>
</dl> <h2>METHODS</h2>
<p>The following methods documented in an &quot;await&quot; expression return Future instances.</p> <h3>connect</h3>
<pre>   $irc = await $irc-&gt;connect( %args );
</pre>
<p>Connects to the IRC server. This method does not perform the complete IRC login sequence; for that see instead the &quot;login&quot; method. The returned Future will yield the $irc instance itself, to make chaining easier.</p>
<dl> 
<dt>host =&gt; STRING</dt> 
<dd>Hostname of the IRC server.</dd> 
<dt>service =&gt; STRING or NUMBER</dt> 
<dd>Optional. Port number or service name of the IRC server. Defaults to 6667.</dd>
</dl>
<p>Any other arguments are passed into the underlying &quot;IO::Async::Loop&quot; &quot;connect&quot; method.</p>

<pre>   $irc-&gt;connect( %args );
</pre>
<p>The following additional arguments are used to provide continuations when not returning a Future.</p>
<dl> 
<dt>on_connected =&gt; CODE</dt> 
<dd>Continuation to invoke once the connection has been established. Usually used by the &quot;login&quot; method to perform the actual login sequence.  <pre>   $on_connected-&gt;( $irc )
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>Continuation to invoke in the case of an error preventing the connection from taking place.  <pre>   $on_error-&gt;( $errormsg )
    </pre> </dd>
</dl> <h3>login</h3>
<pre>   $irc = await $irc-&gt;login( %args );
</pre>
<p>Logs in to the IRC network, connecting first using the &quot;connect&quot; method if required. Takes the following named arguments:</p>
<dl> 
<dt>nick =&gt; STRING</dt> 
 
<dt>user =&gt; STRING</dt> 
 
<dt>realname =&gt; STRING</dt> 
<dd>IRC connection details. Defaults can be set with the &quot;new&quot; or &quot;configure&quot; methods.</dd> 
<dt>pass =&gt; STRING</dt> 
<dd>Server password to connect with.</dd>
</dl>
<p>Any other arguments that are passed, are forwarded to the &quot;connect&quot; method if it is required; i.e. if &quot;login&quot; is invoked when not yet connected to the server.</p>

<pre>   $irc-&gt;login( %args );
</pre>
<p>The following additional arguments are used to provide continuations when not returning a Future.</p>
<dl> 
<dt>on_login =&gt; CODE</dt> 
<dd>A continuation to invoke once login is successful.  <pre>   $on_login-&gt;( $irc )
    </pre> </dd>
</dl>
<p>If the &quot;sasl&quot; capability was requested and is supported by the server, this will be used instead of the simple &quot;USER/PASS&quot; command combination.</p>
<p>At the current version, only the &quot;PLAIN&quot; SASL mechanism is supported.</p> <h3>change_nick</h3>
<pre>   $irc-&gt;change_nick( $newnick );
</pre>
<p>Requests to change the nick. If unconnected, the change happens immediately to the stored defaults. If logged in, sends a &quot;NICK&quot; command to the server, which may suceed or fail at a later point.</p> <h2>IRC v3.1 CAPABILITIES</h2>
<p>The following methods relate to IRC v3.1 capabilities negotiations.</p> <h3>caps_supported</h3>
<pre>   $caps = $irc-&gt;caps_supported;
</pre>
<p>Returns a HASH whose keys give the capabilities listed by the server as supported in its &quot;CAP LS&quot; response. If the server ignored the &quot;CAP&quot; negotiation then this method returns &quot;undef&quot;.</p> <h3>cap_supported</h3>
<pre>   $supported = $irc-&gt;cap_supported( $cap );
</pre>
<p>Returns a boolean indicating if the server supports the named capability.</p> <h3>caps_enabled</h3>
<pre>   $caps = $irc-&gt;caps_enabled;
</pre>
<p>Returns a HASH whose keys give the capabilities successfully enabled by the server as part of the &quot;CAP REQ&quot; login sequence. If the server ignored the &quot;CAP&quot; negotiation then this method returns &quot;undef&quot;.</p> <h3>cap_enabled</h3>
<pre>   $enabled = $irc-&gt;cap_enabled( $cap );
</pre>
<p>Returns a boolean indicating if the client successfully enabled the named capability.</p> <h2>MESSAGE-WRAPPING METHODS</h2>
<p>The following methods are all inherited from Protocol::IRC::Client but are mentioned again for convenient. For further details see the documentation in the parent module.</p>
<p>In particular, each method returns a Future instance.</p> <h3>do_PRIVMSG</h3> <h3>do_NOTICE</h3>
<pre>   await $irc-&gt;do_PRIVMSG( target =&gt; $target, text =&gt; $text );
   await $irc-&gt;do_NOTICE( target =&gt; $target, text =&gt; $text );
</pre>
<p>Sends a &quot;PRIVMSG&quot; or &quot;NOITICE&quot; command.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc2812&gt; - Internet Relay Chat: Client Protocol</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

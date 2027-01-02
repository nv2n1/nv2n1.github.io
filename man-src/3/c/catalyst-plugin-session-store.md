---
title: "Catalyst::Plugin::Session::Store(3)"
name: "catalyst-plugin-session-store"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-store/"
description: "Catalyst::Plugin::Session::Store – Base class for session storage drivers."
---

<p>Catalyst::Plugin::Session::Store – Base class for session storage drivers.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catalyst::Plugin::Session::Store::MyBackend;
    use base qw/Catalyst::Plugin::Session::Store/;</code></pre><h2>DESCRIPTION</h2>
<p>This class doesn't actually provide any functionality, but when the &quot;Catalyst::Plugin::Session&quot; module sets up it will check to see that &quot;YourApp-&gt;isa(&quot;Catalyst::Plugin::Session::Store&quot;)&quot;. When you write a session storage plugin you should subclass this module for this reason. This documentation is intended for authors of session storage plugins, not for end users.</p> <h2>WRITING STORE PLUGINS</h2>
<p>All session storage plugins need to adhere to the following interface specification to work correctly:</p> <h3>Required Methods</h3>
<dl> 
<dt>get_session_data $key</dt> 
 
<dt>store_session_data $key, $data</dt> 
<dd>Retrieve or store session data by key. <p>$data is currently either a hash reference (for most keys) or an integer value (for expires), but all value types should be supported.</p> <p>Keys are in the format &quot;prefix:id&quot;, where &quot;prefix&quot; is &quot;session&quot;, &quot;expires&quot;, or &quot;flash&quot;, and &quot;id&quot; is always the session ID. Plugins such as Catalyst::Plugin::Session::PerUser store extensions to this format, such as &quot;user:username&quot;.</p> <p>It is suggested that the store should split on the colon and store the data more efficiently - the API should remain stable, with the possible addition of new prefixes in the future.</p> <p>For example, &quot;Store::DBI&quot; maps &quot;expires:id&quot; a column of &quot;session:id&quot; by special-casing &quot;get_session_data&quot; and &quot;store_session_data&quot; for that key format, in order to ease the implementation of &quot;delete_expired_sessions&quot;.</p> <p>The only assurance stores are required to make is that given</p>  <pre>    $c-&gt;store_session_data( $x, $y );
    </pre> <p>for any $x,</p>  <pre>    $y == $c-&gt;get_session_data( $x )
    </pre> <p>will hold.</p> </dd> 
<dt>store_session_data ( $key, $data )</dt> 
<dd>Store a session whose KEY is the first parameter and data is the second parameter in storage. <p>The second parameter is a hash reference, which should normally be serialized (and later deserialized by &quot;get_session_data&quot;).</p> </dd> 
<dt>delete_session_data ( $key )</dt> 
<dd>Delete the session whose KEY is the parameter.</dd> 
<dt>delete_expired_sessions</dt> 
<dd>This method is not called by any code at present, but may be called in the future, as part of a Catalyst-specific maintenance script. <p>If you are wrapping around a backend which manages its own auto expiry you can just give this method an empty body.</p> </dd>
</dl> <h3>Error handling</h3>
<p>All errors should be thrown using Catalyst::Exception. Return values are not checked, and are assumed to be OK. Missing values are not errors.</p> <h3>Auto-Expiry on the Backend</h3>
<p>Storage plugins are encouraged to use &quot;$c-&gt;session_expires&quot;, &quot;$c-&gt;config('Plugin::Session' =&gt; { expires =&gt; $val })&quot;, or the storage of the &quot;expires:$sessionid&quot; key to perform more efficient expiration, but only for the key prefixes &quot;session&quot;, &quot;flash&quot; and &quot;expires&quot;.</p>
<p>If the backend chooses not to do so, Catalyst::Plugin::Session will detect expired sessions as they are retrieved and delete them if necessary.</p>
<p>Note that session store that use this approach may leak disk space, since nothing will actively delete an expired session. The &quot;delete_expired_sessions&quot; method is there so that regularly scheduled maintenance scripts can give your backend the opportunity to clean up.</p> <h3>Early Finalization</h3>
<p>By default the main session plugin will finalize during body finalization which ensures that all controller code related to the session has completed. However some storage plugins may wish to finalize earlier, during header finalization. For example a storage that saved state in a client cookie would wish this. If a storage plugin wants to finalize early it should set $c-&gt;_needs_early_session_finalization to true. Please note that if you do this in a storage plugin, you should warn users not to attempt to change or add session keys if you use a streaming or socket interface such as $c-&gt;res-&gt;write, $c-&gt;res-&gt;write_fh or $c-&gt;req-&gt;io_fh.</p>

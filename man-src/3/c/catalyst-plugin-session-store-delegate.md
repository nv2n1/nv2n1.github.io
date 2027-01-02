---
title: "Catalyst::Plugin::Session::Store::Delegate(3)"
name: "catalyst-plugin-session-store-delegate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-store-delegate/"
description: "Catalyst::Plugin::Session::Store::Delegate – Delegate session storage to an application model object."
---

<p>Catalyst::Plugin::Session::Store::Delegate – Delegate session storage to an application model object.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Catalyst::Plugin::Session::Store::Delegate;</code></pre><h2>DESCRIPTION</h2>
<p>This store plugins makes delegating session storage to a first class object model easy.</p> <h2>THE MODEL</h2>
<p>The model is used to retrieve the delegate object for a given session ID.</p>
<p>This is normally something like DBIC's resultset object.</p>
<p>The model must respond to the &quot;get_delegate&quot; method or closure in the sesion config hash (defaults to &quot;get_session_store_delegate&quot;).</p>
<p>An object <b>must always</b> be returned from this method, even if it means autovivifying. The object may optimize and create itself lazily in the actual store only when -&gt;store methods are actually called.</p> <h2>THE DELEGATE</h2>
<p>A single delegate belongs to a single session ID. It provides storage space for arbitrary fields.</p>
<p>The delegate object must respond to method calls as per the &quot;session_store_delegate_key_to_accessor&quot; method's return values.</p>
<p>Typically this means responding to $obj-&gt;$field type accessors.</p>
<p>If necessary, the delegate should maintain an internal reference count of the stored fields, so that it can garbage collect itself when all fields have been deleted.</p>
<p>The fields are arbitrary, and are goverend by the various session plugins.</p>
<p>The basic keys that must be supported are:</p>
<dl> 
<dt>expires</dt> 
<dd>A timestamp indicating when the session will expire. <p>If a store so chooses it may clean up session data after this timestamp, even without being told to delete.</p> </dd> 
<dt>session</dt> 
<dd>The main session data hash. <p>Might not be used, if only &quot;flash&quot; exists.</p> </dd> 
<dt>flash</dt> 
<dd>A hash much like the main session data hash, which can be created and deleted multiple times per session, as required.</dd>
</dl>
<p>The delegate must also respond to the &quot;flush&quot; method which is used to tell the store delegate that no more set/get/delete methods will be invoked on it.</p> <h2>METHODS</h2>
<dl> 
<dt>session_store_delegate_key_to_accessor $key, $operation</dt> 
<dd>This method implements the various calling conventions. It accepts a key and an operation name (&quot;get&quot;, &quot;set&quot; or &quot;delete&quot;), and must return a method (could be a string or a code reference), and an optional list of arguments that will be invoked on the delegate. <p>The default version splits $key on the first colon, extracting the field name and the ID. It then returns the unaltered field name, and if the operation is 'delete' also provides the extra argument &quot;undef&quot;. This works with accessor semantics like these:</p>  <pre>    $obj-&gt;foo;
    $obj-&gt;foo(&quot;bar&quot;);
    $obj-&gt;foo(undef);
    </pre> <p>To facilitate a convention like</p>  <pre>    $obj-&gt;get_foo;
    $obj-&gt;set_foo(&quot;bar&quot;);
    $obj-&gt;delete_foo;
    </pre> <p>or</p>  <pre>    $obj-&gt;get(&quot;foo&quot;);
    $obj-&gt;set(&quot;foo&quot;, &quot;bar&quot;);
    $obj-&gt;delete(&quot;foo&quot;);
    </pre> <p>simply override this method. You may look in the source of this module to find commented out versions which should help you.</p> </dd> 
<dt>session_store_delegate</dt> 
<dd>This method returns the delegate, which may be cached in $c.</dd> 
<dt>get_session_store_delegate $id</dt> 
<dd>This method should get the delegate object for a given ID. See &quot;THE MODEL&quot; for more details.</dd> 
<dt>session_store_model</dt> 
<dd>This method should return the model that will provide the delegate object.The default implementation will simply return &quot;$c-&gt;model( $c-&gt;session_store_model_name )&quot;.</dd> 
<dt>session_store_model_name</dt> 
<dd>Returns &quot;$c-&gt;config-&gt;{session}{model_name} || &quot;Sessions&quot;&quot;.</dd> 
<dt>finalize_session_delegate $delegate</dt> 
<dd>Invokes the &quot;flush&quot; method on the delegate. May be overridden if that behavior is inappropriate.</dd> 
<dt>get_session_data $key</dt> 
 
<dt>store_session_data $key, $value</dt> 
 
<dt>delete_session_data $key</dt> 
<dd>These methods translate the store API into the delegate API using &quot;session_store_delegate_key_to_accessor&quot;.</dd>
</dl> <h2>AUTHORS</h2>
<p>Yuval Kogman, &quot;nothingmuch@woobling.org&quot;</p>
<p>Tomas Doran, (t0m) &quot;bobtfish@bobtfish.net&quot; (current maintainer)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2006 the aforementioned authors. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

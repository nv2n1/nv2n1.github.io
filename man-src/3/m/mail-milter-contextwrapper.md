---
title: "Mail::Milter::ContextWrapper(3)"
name: "mail-milter-contextwrapper"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-contextwrapper/"
description: "Mail::Milter::ContextWrapper – Perl extension for wrappering the milter context"
---

<p>Mail::Milter::ContextWrapper – Perl extension for wrappering the milter context</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::ContextWrapper;
    my $oldctx = ($ctx from callback);
    # in the connect_callback
    $oldctx-&gt;setpriv(new Mail::Milter::ContextWrapper($ctx,
        { methodname =&gt; \&amp;methodimpl[, ...] }));
    # in all callbacks
    my $newctx = $ctx-&gt;getpriv();
    # in the close_callback
    $oldctx-&gt;setpriv(undef);</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::ContextWrapper wraps the milter context with replacement methods defined by the caller. This can be used to intercept context object actions and manipulate them from within a Mail::Milter::Wrapper.</p>
<p>Because the wrappering must occur on every callback, this implementation suggests embedding the wrapper inside the private data of the milter itself. This works with existing milters by providing separate &quot;setpriv&quot; and &quot;getpriv&quot; methods within the wrapper that do not propagate up to the embedded context object.</p> <h2>METHODS</h2>
<dl> 
<dt>new(CTX, { NAME =&gt; \&amp;SUB[, ...] })</dt> 
<dd>Creates a Mail::Milter::ContextWrapper object. This should be called from the &quot;connect&quot; callback and passed back to &quot;setpriv()&quot;. <p>NAMEs are names of methods to override within the wrapper. These methods will be called with the wrapper as first argument (like a normal object method).</p> </dd> 
<dt><b>getpriv()</b></dt> 
<dd>Returns a private data item set by &quot;setpriv()&quot;. See Sendmail::Milter for more information. This implementation stores the datum in the wrapper, thus allowing the parent context to store a reference to the wrapper itself. <p>This method cannot be overridden by the user.</p> </dd> 
<dt><b>get_ctx()</b></dt> 
<dd>Returns the parent context object stored within this wrapper. Typically used by method overrides to defer back to the real method. <p>This method cannot be overridden by the user.</p> </dd> 
<dt>get_key(NAME)</dt> 
<dd>Get a keyed data item separate from the &quot;getpriv&quot; private data. This provides out-of-band data storage that need not clobber the single &quot;priv&quot; data item used by most milters.</dd> 
<dt><b>getpriv()</b></dt> 
<dd>Sets a private data item to be returned by &quot;getpriv()&quot;. See Sendmail::Milter for more information. This implementation stores the datum in the wrapper, thus allowing the parent context to store a reference to the wrapper itself. <p>This method cannot be overridden by the user.</p> </dd> 
<dt>set_key(NAME, VALUE)</dt> 
 
<dt>set_key(NAME =&gt; VALUE)</dt> 
<dd>Set a keyed data item separate from the &quot;getpriv&quot; private data. This provides out-of-band data storage that need not clobber the single &quot;priv&quot; data item used by most milters.</dd>
</dl> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter, Sendmail::Milter</p>

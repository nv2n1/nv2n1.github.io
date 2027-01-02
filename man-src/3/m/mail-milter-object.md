---
title: "Mail::Milter::Object(3)"
name: "mail-milter-object"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-object/"
description: "Mail::Milter::Object – Perl extension to encapsulate a milter in an object"
---

<p>Mail::Milter::Object – Perl extension to encapsulate a milter in an object</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use base Mail::Milter::Object;
    sub connect_callback {
        my $this = shift;
        my $ctx = shift;
        my @connect_args = @_;
        ...
    }
    ...
    my $milter = new Foo;</code></pre><h2>DESCRIPTION</h2>
<p>Normally, milters passed to &quot;Sendmail::Milter&quot; consist of nondescript hash references. &quot;Mail::Milter::Object&quot; transforms these callback hashes into fully qualified objects that are easier to maintain and understand. In conjunction with &quot;Mail::Milter::Chain&quot;, this also allows for a more modular approach to milter implementation, by allowing each milter to be a small, granular object that can exist independently of other milters.</p>
<p>Each object inheriting from this class has access to the hash reference making up the object itself. Two caveats must be noted when accessing this hashref:</p>
<p>* Key names used for private data should be prefixed by an underscore (_) in order to prevent accidental recognition as a callback name.</p>
<p>* Since a milter object can be reused many times throughout its existence, and perhaps reentrantly if threads are in use, the hashref should contain only global configuration data for this object rather than per-message data. Data stored per message or connection should be stashed in the milter context object by calling &quot;getpriv()&quot; and &quot;setpriv()&quot; on the context object.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new &quot;Mail::Milter::Object&quot;. The fully qualified class is scanned for milter callback methods with names of the form CALLBACK_callback. If such a method exists, a corresponding callback entry point is added to this object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter, Sendmail::Milter.</p>

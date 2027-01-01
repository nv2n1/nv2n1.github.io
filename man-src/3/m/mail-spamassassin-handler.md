---
title: "Mail::SpamAssassin::Handler(3)"
name: "mail-spamassassin-handler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-handler/"
description: "Mail::SpamAssassin::Handler – superclass for MIME-part handlers"
---

<p>Mail::SpamAssassin::Handler – superclass for MIME-part handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHandler;
  use Mail::SpamAssassin::Handler;
  our @ISA = qw(Mail::SpamAssassin::Handler);
  sub new {
    my ($class, $mailsaobject) = @_;
    $class = ref($class) || $class;
    my $self = $class-&gt;SUPER::new($mailsaobject);
    bless ($self, $class);
    $self-&gt;register_handler('image/jpeg', 'handle_jpeg');
    return $self;
  }
  sub handle_jpeg {
    my ($self, $node, $permsgstatus) = @_;
    # ... analyse the part, optionally return synthetic child parts ...
    return [];
  }</code></pre><h2>DESCRIPTION</h2>
<p>A <b>handler</b> is a plugin that processes individual MIME parts: it registers itself for one or more content types with register_handler and is invoked once per matching part during message metadata extraction.</p>
<p>&quot;Mail::SpamAssassin::Handler&quot; is a thin subclass of Mail::SpamAssassin::Plugin. Handlers are loaded, configured and dispatched through the same machinery as plugins; inheriting from this class instead of from &quot;Mail::SpamAssassin::Plugin&quot; gives handlers a distinct identity (so they can be told apart with &quot;$obj-&gt;isa('Mail::SpamAssassin::Handler')&quot;) and a place for handler-specific behaviour to live in future. Handlers are loaded with the &quot;loadhandler&quot; / &quot;tryhandler&quot; configuration directives, and a block of configuration can be made conditional on a handler with &quot;ifhandler&quot;.</p>
<p>Everything in Mail::SpamAssassin::Plugin is available to handlers; only the handler-specific method below is added here.</p>
<dl> 
<dt>$handler-&gt;register_handler ($mime_pattern, $nameofsub)</dt> 
<dd>Register one of this handler's methods as the MIME-part handler for a content-type pattern. $mime_pattern is an exact type (&quot;image/jpeg&quot;) or a major-type glob (&quot;image/*&quot;); the most specific match wins. $nameofsub is the name of a method on this handler that will be called as &quot;$handler-&gt;$nameofsub($node, $permsgstatus)&quot; for each matching MIME part, during message metadata extraction (before body rules run and before the URI list is frozen). <p>The method may inject extracted text into the part with &quot;$node-&gt;set_rendered($text, $type)&quot;, accumulate per-message findings on $permsgstatus, and return an arrayref of synthetic child-part specs (&quot;{ type =&gt; ..., data =&gt; $bytes, name =&gt; ... }&quot;) which are dispatched recursively -- or &quot;undef&quot;/&quot;[]&quot; for none.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SpamAssassin::Plugin</p>

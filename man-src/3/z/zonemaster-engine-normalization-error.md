---
title: "Zonemaster::Engine::Normalization::Error(3)"
name: "zonemaster-engine-normalization-error"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-normalization-error/"
description: "Zonemaster::Engine::Normalization::Error – normalization error class"
---

<p>Zonemaster::Engine::Normalization::Error – normalization error class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Zonemaster::Engine::Normalization::Error;
    my $error = Zonemaster::Engine::Normalization::Error-&gt;new(LABEL_TOO_LONG =&gt; {label =&gt; $label});</code></pre><h2>ATTRIBUTES</h2>
<dl> 
<dt>tag</dt> 
<dd>The message tag associated to the error.</dd> 
<dt>params</dt> 
<dd>The error message parameters to use in the message string.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new($tag, $params)</dt> 
<dd>Creates and returns a new error object. This function will croak if there is a missing parameter for the given tag.</dd> 
<dt>message</dt> 
<dd>Returns the translated error message using the parameters given when creating the object.</dd> 
<dt>tag</dt> 
<dd>Returns the message tag associated to the error.</dd> 
<dt>string</dt> 
<dd>Returns a string representation of the error object. Equivalent to <b>message()</b>.</dd>
</dl>

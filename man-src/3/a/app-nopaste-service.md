---
title: "App::Nopaste::Service(3)"
name: "app-nopaste-service"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-service/"
description: "App::Nopaste::Service – base class for nopaste services"
---

<p>App::Nopaste::Service – base class for nopaste services</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>SYNOPSIS</h2>
<pre><code>    package App::Nopaste::Service::Shadowcat;
    use parent 'App::Nopaste::Service';
    sub uri { "http://paste.scsys.co.uk/" }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;App::Nopaste::Service&quot; defines a generic interface for uploading to nopaste sites. It provides a default interface to that of the POE Pastebot.</p> <h2>METHODS</h2> <h3>nopaste</h3>
<p>This is the outermost method called by App::Nopaste and other clients. You should not override this method, as it will (XXX: eventually) perform canonicalization of arguments (such as &quot;lang&quot;) for you.</p> <h3>run args -&gt; (OK, message)</h3>
<p>This is the outermost method you should override. You'll be passed a hash of arguments. The only arguments you should pay attention to are:</p>
<dl> 
<dt>text</dt> 
<dd>The body of text to paste.</dd> 
<dt>desc</dt> 
<dd>A short (one-line) summary of the paste.</dd> 
<dt>nick</dt> 
<dd>The name of the person performing the paste.</dd> 
<dt>chan</dt> 
<dd>The IRC channel to which the paste belongs.</dd> 
<dt>lang</dt> 
<dd>The programming language of the body of text.</dd> 
<dt>private</dt> 
<dd>If false, the paste will be public (default).</dd>
</dl> <h3>get mech, args</h3>
<p>This should &quot;get&quot; the form to paste using the provided WWW::Mechanize object. By default it does just that. See &quot;uri&quot; below.</p> <h3>uri</h3>
<p>If you only need to call &quot;mech-&gt;get(uri)&quot; then you may define this method to provide the URI of the nopaste service.</p> <h3>fill_form mech, args</h3>
<p>This should have the WWW::Mechanize fill in the form using the arguments, and submit it.</p> <h3>return mech, args</h3>
<p>This should look at &quot;WWW::Mechanize-&gt;content&quot; to find the URI to the pasted text.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &lt;sartak at gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

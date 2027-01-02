---
title: "KiokuDB::TypeMap::Default(3)"
name: "kiokudb-typemap-default"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-typemap-default/"
description: "KiokuDB::TypeMap::Default – A standard KiokuDB::TypeMap with predefined entries."
---

<p>KiokuDB::TypeMap::Default – A standard KiokuDB::TypeMap with predefined entries.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    # the user typemap implicitly inherits from the default one, which is
    # provided by the backend.
    my $dir = KiokuDB-&gt;new(
        backend =&gt; $b,
        typemap =&gt; $user_typemap,
    );</code></pre><h2>DESCRIPTION</h2>
<p>The default typemap is actually defined per backend, in KiokuDB::TypeMap::Default::JSON and KiokuDB::TypeMap::Default::Storable. The list of classes handled by both is the same, but the typemap entries themselves are tailored to the specific backend's requirements/capabilities.</p>
<p>The entries have no impact unless you are actually using the listed modules.</p>
<p>The default typemap is created using KiokuDB::TypeMap::Composite and accepts all the standard options</p> <h2>SUPPORTED TYPES</h2>
<p>The following typemaps provide support for these classes:</p>
<dl> 
<dt>core</dt> 
<dd>KiokuDB::Set</dd> 
<dt>tie</dt> 
<dd>Tie::RefHash, Tie::IxHash</dd> 
<dt>datetime</dt> 
<dd>DateTime</dd> 
<dt>uri_typemap</dt> 
<dd>URI, URI::WithBase</dd> 
<dt>path_class</dt> 
<dd>Path::Class::Entity</dd> 
<dt>authen_passphrase</dt> 
<dd>Authen::Passphrase</dd>
</dl> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

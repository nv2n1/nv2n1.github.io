---
title: "Text::MicroMason::CompileCache(3)"
name: "text-micromason-compilecache"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-compilecache/"
description: "Text::MicroMason::CompileCache – Use a Cache for Template Compilation"
---

<p>Text::MicroMason::CompileCache – Use a Cache for Template Compilation</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -CompileCache );</code></pre><p>Use the standard compile and execute methods to parse and evaluate templates:</p><pre><code>    print $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Dave' );</code></pre><p>The template does not have to be parsed the second time because it's cached:</p><pre><code>    print $mason-&gt;execute( text=&gt;$template, 'name'=&gt;'Bob' );</code></pre><p>Templates stored in files are also cached, until the file changes:</p><pre><code>    print $mason-&gt;execute( file=&gt;"./greeting.msn", 'name'=&gt;'Charles');</code></pre><h2>DESCRIPTION</h2> <h3>Public Methods</h3>
<dl> 
<dt><b>compile()</b></dt> 
<dd>Caching wrapper around normal <b>compile()</b> behavior.</dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>compile_cache_text</dt> 
<dd>Defaults to an instance of Text::MicroMason::Cache::Simple. You may pass in your own cache object.</dd> 
<dt>compile_cache_file</dt> 
<dd>Defaults to an instance of Text::MicroMason::Cache::File. You may pass in your own cache object.</dd>
</dl>
<p>This module uses a simple cache interface that is widely supported: the only methods required are &quot;get($key)&quot; and &quot;set($key, $value)&quot;. You can use the simple cache classes provided in the Text::MicroMason::Cache:: namespace, or select other caching modules on CPAN that support the interface described in Cache::Cache.</p> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>

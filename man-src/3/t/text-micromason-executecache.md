---
title: "Text::MicroMason::ExecuteCache(3)"
name: "text-micromason-executecache"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-micromason-executecache/"
description: "Text::MicroMason::ExecuteCache – Use a Cache for Template Results"
---

<p>Text::MicroMason::ExecuteCache – Use a Cache for Template Results</p> <h2>SYNOPSIS</h2>
<p>Instead of using this class directly, pass its name to be mixed in:</p><pre><code>    use Text::MicroMason;
    my $mason = Text::MicroMason-&gt;new( -ExecuteCache );</code></pre><p>Use the standard compile method to parse a template into a subroutine:</p><pre><code>    my $subref = $mason-&gt;compile( text=&gt;$template );
    print $subref-&gt;( 'name'=&gt;'Dave' );</code></pre><p>The template does not have to be interpreted the second time because the results are cached:</p><pre><code>    print $subref-&gt;( 'name'=&gt;'Dave' ); # fast second time</code></pre><p>When run with different arguments, the template is re-interpreted and the results stored:</p><pre><code>    print $subref-&gt;( 'name'=&gt;'Bob' ); # first time for Bob
    print $subref-&gt;( 'name'=&gt;'Bob' ); # fast second time for Bob</code></pre><h2>DESCRIPTION</h2>
<p>Caches the output of templates.</p>
<p>Note that you should not use this feature if your template code interacts with any external state, such as making changes to an external data source or obtaining values that will change in the future. (However, you can still use the caching provided by Text::MicroMason::CompileCache.)</p> <h3>Public Methods</h3>
<dl> 
<dt><b>compile()</b></dt> 
<dd>Wraps each template that is compiled into a Perl subroutine in a memoizing closure.</dd>
</dl> <h3>Supported Attributes</h3>
<dl> 
<dt>execute_cache</dt> 
<dd>Defaults to an instance of Text::MicroMason::Cache::Simple.</dd>
</dl>
<p>This module uses a simple cache interface that is widely supported: the only methods required are &quot;get($key)&quot; and &quot;set($key, $value)&quot;. You can use the simple cache classes provided in the Text::MicroMason::Cache:: namespace, or select other caching modules on CPAN that support the interface described in Cache::Cache.</p> <h2>SEE ALSO</h2>
<p>For an overview of this templating framework, see Text::MicroMason.</p>
<p>This is a mixin class intended for use with Text::MicroMason::Base.</p>
<p>For distribution, installation, support, copyright and license information, see Text::MicroMason::Docs::ReadMe.</p>

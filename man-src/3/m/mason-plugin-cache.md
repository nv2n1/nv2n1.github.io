---
title: "Mason::Plugin::Cache(3)"
name: "mason-plugin-cache"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-cache/"
description: "Mason::Plugin::Cache – Provide component cache object and filter"
---

<p>Mason::Plugin::Cache – Provide component cache object and filter</p> <h2>VERSION</h2>
<p>version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>    my $result = $.cache-&gt;get('key');
    if (!defined($result)) {
        ... compute $result ...
        $.cache-&gt;set('key', $result, '5 minutes');
    }
    ...
    % $.Cache('key2', '1 hour') {{
      &lt;!-- this will be cached for an hour --&gt;
    % }}</code></pre><h2>DESCRIPTION</h2>
<p>Adds a &quot;cache&quot; method and &quot;Cache&quot; filter to access a cache (CHI) object with a namespace unique to the component.</p> <h2>INTERP PARAMETERS</h2>
<dl> 
<dt>cache_defaults</dt> 
<dd>Hash of parameters passed to cache constructor. Defaults to  <pre>    driver=&gt;'File', root_dir =&gt; 'DATA_DIR/cache'
    </pre> <p>which will create a basic file cache under Mason's data directory.</p> </dd> 
<dt>cache_root_class</dt> 
<dd>Class used to create a cache. Defaults to CHI.</dd>
</dl> <h2>COMPONENT CLASS METHODS</h2>
<dl> 
<dt>cache</dt> 
<dd>Returns a new cache object with the namespace set to the component's path. Parameters to this method, if any, are combined with cache_defaults and passed to the cache_root_class constructor. The cache object is memoized when no parameters are passed.  <pre>    my $result = $.cache-&gt;get('key');
    </pre> </dd>
</dl> <h2>REQUEST METHODS</h2>
<dl> 
<dt>cache</dt> 
<dd>Same as calling &quot;cache&quot; on the current component class. This usage will be familiar to Mason 1 users.  <pre>    my $result = $m-&gt;cache-&gt;get('key');
    </pre> </dd>
</dl> <h2>FILTERS</h2>
<dl> 
<dt>Cache ($key, $options, [%cache_params])</dt> 
<dd>Caches the content using &quot;$self-&gt;cache&quot; and the supplied cache <i></i><i>$key</i><i></i>. <p><i></i><i>$options</i><i></i> is a scalar or hash reference. If a scalar, it is treated as the &quot;expires_in&quot; duration and passed as the third argument to &quot;set&quot;. If it is a hash reference, it may contain name/value pairs for both &quot;get&quot; and &quot;set&quot;.</p> <p><i></i><i>%cache_params</i><i></i>, if any, are passed to &quot;$self-&gt;cache&quot;.</p>  <pre>    % $.Cache($my_key, '1 hour') {{
      &lt;!-- this will be cached for an hour --&gt;
    % }}
    % $.Cache($my_key, { expire_if =&gt; sub { $.refresh } }, driver =&gt; 'RawMemory') {{
      &lt;!-- this will be cached until $.refresh is true --&gt;
    % }}
    </pre> <p>If neither <i></i><i>$key</i><i></i> nor <i></i><i>$options</i><i></i> are passed, the key is set to 'Default' and the cache never expires.</p>  <pre>    % $.Cache() {{
      &lt;!-- cache this forever, or until explicitly removed --&gt;
    % }}
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p>The mailing list for Mason and Mason plugins is mason-users@lists.sourceforge.net. You must be subscribed to send a message. To subscribe, visit &lt;https://lists.sourceforge.net/lists/listinfo/mason-users&gt;.</p>
<p>You can also visit us at &quot;#mason&quot; on &lt;irc://irc.perl.org/#mason&gt;.</p>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=Mason-Plugin-Cache
    bug-mason-plugin-cache@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-mason-plugin-cache
    git clone git://github.com/jonswar/perl-mason-plugin-cache.git
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

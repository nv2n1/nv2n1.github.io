---
title: "Template::Provider(3)"
name: "template-provider"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-provider/"
description: "Template::Provider – Provider module for loading/compiling templates"
---

<p>Template::Provider – Provider module for loading/compiling templates</p> <h2>SYNOPSIS</h2>
<pre><code>    $provider = Template::Provider-&gt;new(\%options);
    ($template, $error) = $provider-&gt;fetch($name);</code></pre><h2>DESCRIPTION</h2>
<p>The Template::Provider is used to load, parse, compile and cache template documents. This object may be sub-classed to provide more specific facilities for loading, or otherwise providing access to templates.</p>
<p>The Template::Context objects maintain a list of Template::Provider objects which are polled in turn (via <b>fetch()</b>) to return a requested template. Each may return a compiled template, raise an error, or decline to serve the request, giving subsequent providers a chance to do so.</p>
<p>The Template::Provider can also be subclassed to provide templates from a different source, e.g. a database. See SUBCLASSING below.</p>
<p>This documentation needs work.</p> <h2>PUBLIC METHODS</h2> <h3>new(\%options)</h3>
<p>Constructor method which instantiates and returns a new &quot;Template::Provider&quot; object. A reference to a hash array of configuration options may be passed.</p>
<p>See &quot;CONFIGURATION OPTIONS&quot; below for a summary of configuration options and Template::Manual::Config for full details.</p> <h3>fetch($name)</h3>
<p>Returns a compiled template for the name specified. If the template cannot be found then &quot;(undef, STATUS_DECLINED)&quot; is returned. If an error occurs (e.g. read error, parse error) then &quot;($error, STATUS_ERROR)&quot; is returned, where $error is the error message generated. If the TOLERANT option is set the the method returns &quot;(undef, STATUS_DECLINED)&quot; instead of returning an error.</p> <h3>load($name)</h3>
<p>Loads a template without parsing or compiling it. This is used by the the INSERT directive.</p> <h3>store($name, $template)</h3>
<p>Stores the compiled template, $template, in the cache under the name, $name. Susbequent calls to fetch($name) will return this template in preference to any disk-based file.</p> <h3>include_path(\@newpath)</h3>
<p>Accessor method for the &quot;INCLUDE_PATH&quot; setting. If called with an argument, this method will replace the existing &quot;INCLUDE_PATH&quot; with the new value.</p> <h3><b>paths()</b></h3>
<p>This method generates a copy of the &quot;INCLUDE_PATH&quot; list. Any elements in the list which are dynamic generators (e.g. references to subroutines or objects implementing a paths() method) will be called and the list of directories returned merged into the output list.</p>
<p>It is possible to provide a generator which returns itself, thus sending this method into an infinite loop. To detect and prevent this from happening, the $MAX_DIRS package variable, set to 64 by default, limits the maximum number of paths that can be added to, or generated for the output list. If this number is exceeded then the method will immediately return an error reporting as much.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>The following list summarises the configuration options that can be provided to the &quot;Template::Provider&quot; <b>new()</b> constructor. Please consult Template::Manual::Config for further details and examples of each configuration option in use.</p> <h3>INCLUDE_PATH</h3>
<p>The INCLUDE_PATH option is used to specify one or more directories in which template files are located.</p>

<pre>    # single path
    my $provider = Template::Provider-&gt;new({
        INCLUDE_PATH =&gt; '/usr/local/templates',
    });
    # multiple paths
    my $provider = Template::Provider-&gt;new({
        INCLUDE_PATH =&gt; [ '/usr/local/templates',
                          '/tmp/my/templates' ],
    });
</pre> <h3>ABSOLUTE</h3>
<p>The ABSOLUTE flag is used to indicate if templates specified with absolute filenames (e.g. '&quot;/foo/bar&quot;') should be processed. It is disabled by default and any attempt to load a template by such a name will cause a '&quot;file&quot;' exception to be raised.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        ABSOLUTE =&gt; 1,
    });
</pre> <h3>RELATIVE</h3>
<p>The RELATIVE flag is used to indicate if templates specified with filenames relative to the current directory (e.g. &quot;./foo/bar&quot; or &quot;../../some/where/else&quot;) should be loaded. It is also disabled by default, and will raise a &quot;file&quot; error if such template names are encountered.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        RELATIVE =&gt; 1,
    });
</pre> <h3>DEFAULT</h3>
<p>The DEFAULT option can be used to specify a default template which should be used whenever a specified template can't be found in the INCLUDE_PATH.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        DEFAULT =&gt; 'notfound.html',
    });
</pre>
<p>If a non-existant template is requested through the Template <b>process()</b> method, or by an &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive, then the &quot;DEFAULT&quot; template will instead be processed, if defined. Note that the &quot;DEFAULT&quot; template is not used when templates are specified with absolute or relative filenames, or as a reference to a input file handle or text string.</p> <h3>ENCODING</h3>
<p>The Template Toolkit will automatically decode Unicode templates that have a Byte Order Marker (BOM) at the start of the file. This option can be used to set the default encoding for templates that don't define a BOM.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        ENCODING =&gt; 'utf8',
    });
</pre>
<p>See Encode for further information.</p> <h3>CACHE_SIZE</h3>
<p>The CACHE_SIZE option can be used to limit the number of compiled templates that the module should cache. By default, the CACHE_SIZE is undefined and all compiled templates are cached.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        CACHE_SIZE =&gt; 64,   # only cache 64 compiled templates
    });
</pre> <h3>STAT_TTL</h3>
<p>The STAT_TTL value can be set to control how long the &quot;Template::Provider&quot; will keep a template cached in memory before checking to see if the source template has changed.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        STAT_TTL =&gt; 60,  # one minute
    });
</pre> <h3>COMPILE_EXT</h3>
<p>The COMPILE_EXT option can be provided to specify a filename extension for compiled template files. It is undefined by default and no attempt will be made to read or write any compiled template files.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        COMPILE_EXT =&gt; '.ttc',
    });
</pre> <h3>COMPILE_DIR</h3>
<p>The COMPILE_DIR option is used to specify an alternate directory root under which compiled template files should be saved.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        COMPILE_DIR =&gt; '/tmp/ttc',
    });
</pre> <h3>TOLERANT</h3>
<p>The TOLERANT flag can be set to indicate that the &quot;Template::Provider&quot; module should ignore any errors encountered while loading a template and instead return &quot;STATUS_DECLINED&quot;.</p> <h3>PARSER</h3>
<p>The PARSER option can be used to define a parser module other than the default of Template::Parser.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        PARSER =&gt; MyOrg::Template::Parser-&gt;new({ ... }),
    });
</pre> <h3>DEBUG</h3>
<p>The DEBUG option can be used to enable debugging messages from the Template::Provider module by setting it to include the &quot;DEBUG_PROVIDER&quot; value.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_PROVIDER,
    });
</pre> <h2>SUBCLASSING</h2>
<p>The &quot;Template::Provider&quot; module can be subclassed to provide templates from a different source (e.g. a database). In most cases you'll just need to provide custom implementations of the _template_modified() and _template_content() methods. If your provider requires and custom initialisation then you'll also need to implement a new _init() method.</p>
<p>Caching in memory and on disk will still be applied (if enabled) when overriding these methods.</p> <h3>_template_modified($path)</h3>
<p>Returns a timestamp of the $path passed in by calling stat(). This can be overridden, for example, to return a last modified value from a database. The value returned should be a timestamp value (as returned by time(), although a sequence number should work as well.</p> <h3>_template_content($path)</h3>
<p>This method returns the content of the template for all &quot;INCLUDE&quot;, &quot;PROCESS&quot;, and &quot;INSERT&quot; directives.</p>
<p>When called in scalar context, the method returns the content of the template located at $path, or &quot;undef&quot; if $path is not found.</p>
<p>When called in list context it returns &quot;($content, $error, $mtime)&quot;, where $content is the template content, $error is an error string (e.g. &quot;&quot;$path: File not found&quot;&quot;), and $mtime is the template modification time.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Template::Parser, Template::Context</p>

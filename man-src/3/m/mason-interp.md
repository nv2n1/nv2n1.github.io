---
title: "Mason::Interp(3)"
name: "mason-interp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-interp/"
description: "Mason::Interp – Mason Interpreter"
---

<p>Mason::Interp – Mason Interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $interp = Mason-&gt;new(
        comp_root =&gt; '/path/to/comps',
        data_dir  =&gt; '/path/to/data',
        ...
    );
    my $output = $interp-&gt;run( '/request/path', foo =&gt; 5 )-&gt;output();</code></pre><h2>DESCRIPTION</h2>
<p>Interp is the central Mason object, returned from &quot;Mason-&gt;new&quot;. It is responsible for creating new requests, compiling components, and maintaining the cache of loaded components.</p> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<dl> 
<dt>allow_globals (varnames)</dt> 
<dd>List of one or more global variable names that will be available in all components, like $m is by default.  <pre>    allow_globals =&gt; [qw($dbh)]
    </pre> <p>As in any programming environment, globals should be created sparingly (if at all) and only when other mechanisms (parameter passing, attributes, singletons) will not suffice. Catalyst::View::Mason2, for example, creates a $c global set to the context object in each request.</p> <p>Set the values of globals with set_global.</p> </dd> 
<dt>autobase_names</dt> 
<dd>Array reference of autobase filenames to check in order when determining a component's superclass. Default is &quot;[&quot;Base.mp&quot;, &quot;Base.mc&quot;]&quot;.</dd> 
<dt>autoextend_request_path</dt> 
<dd>Whether to automatically add the top level extensions (by default &quot;.mp&quot; and &quot;.mc&quot;) to the request path when searching for a matching page component. Defaults to true.</dd> 
<dt>class_header</dt> 
<dd>Perl code to be added at the top of the compiled class for every component, e.g. to bring in common features or import common methods. Default is the empty string.  <pre>    # Add to the top of every component class:
    #   use Modern::Perl;
    #   use JSON::XS qw(encode_json decode_json);
    #
    my $mason = Mason-&gt;new(
        ...
        class_header =&gt; qq(
            use Modern::Perl;
            use JSON::XS qw(encode_json decode_json);
        ),
    );
    </pre> <p>This is used by Mason::Compilation::output_class_header. For more advanced usage you can override that method in a subclass or plugin.</p> </dd> 
<dt>comp_root</dt> 
<dd>Required. The component root marks the top of your component hierarchy and defines how component paths are translated into real file paths. For example, if your component root is <i>/usr/local/httpd/docs</i>, a component path of <i>/products/sales.mc</i> translates to the file <i>/usr/local/httpd/docs/products/sales.mc</i>. <p>This parameter may be either a single path or an array reference of paths. If it is an array reference, the paths will be searched in the provided order whenever a component path is resolved, much like Perl's @INC.</p> </dd> 
<dt>component_class_prefix</dt> 
<dd>Prefix to use in generated component classnames. Defaults to 'MC' plus the interpreter's count, e.g. MC0. So a component '/foo/bar' would get a classname like 'MC0::foo::bar'.</dd> 
<dt>data_dir</dt> 
<dd>The data directory is a writable directory that Mason uses for various features and optimizations: for example, component object files and data cache files. Mason will create the directory on startup if necessary. <p>Defaults to a temporary directory that will be cleaned up at process end. This will hurt performance as Mason will have to recompile components on each run.</p> </dd> 
<dt>dhandler_names</dt> 
<dd>Array reference of dhandler file names to check in order when resolving a top-level path. Default is &quot;[&quot;dhandler.mp&quot;, &quot;dhandler.mc&quot;]&quot;. An empty list disables this feature.</dd> 
<dt>index_names</dt> 
<dd>Array reference of index file names to check in order when resolving a top-level path. Default is &quot;[&quot;index.mp&quot;, &quot;index.mc&quot;]&quot;. An empty list disables this feature.</dd> 
<dt>no_source_line_numbers</dt> 
<dd>Do not put in source line number comments when generating code. Setting this to true will cause error line numbers to reflect the real object file, rather than the source component.</dd> 
<dt>object_file_extension</dt> 
<dd>Extension to add to the end of object files. Default is &quot;.mobj&quot;.</dd> 
<dt>plugins</dt> 
<dd>A list of plugins and/or plugin bundles:  <pre>    plugins =&gt; [
      'OnePlugin', 
      'AnotherPlugin',
      '+My::Mason::Plugin::AThirdPlugin',
      '@APluginBundle',
      '-DontLikeThisPlugin',
    ]);
    </pre> <p>See Mason::Manual::Plugins.</p> </dd> 
<dt>out_method</dt> 
<dd>Default out_method passed to each new request.</dd> 
<dt>pure_perl_extensions</dt> 
<dd>A listref of file extensions of components to be considered as pure perl (see Pure Perl Components). Default is &quot;['.mp']&quot;. If an empty list is specified, then no components will be considered pure perl.</dd> 
<dt>static_source</dt> 
<dd>True or false, default is false. When false, Mason checks the timestamp of the component source file each time the component is used to see if it has changed. This provides the instant feedback for source changes that is expected for development. However it does entail a file stat for each component executed. <p>When true, Mason assumes that the component source tree is unchanging: it will not check component source files to determine if the memory cache or object file has expired. This can save many file stats per request. However, in order to get Mason to recognize a component source change, you must touch the static_source_touch_file.</p> <p>We recommend turning this mode on in your production sites if possible, if performance is of any concern.</p> </dd> 
<dt>static_source_touch_file</dt> 
<dd>Specifies a filename that Mason will check once at the beginning of every request when in static_source mode. When the file timestamp changes (indicating that a component has changed), Mason will clear its in-memory component cache and recheck existing object files.</dd> 
<dt>top_level_extensions</dt> 
<dd>A listref of file extensions of components to be considered &quot;top level&quot;, accessible directly from &quot;$interp-&gt;run&quot; or a web request. Default is &quot;['.mp', '.mc']&quot;. If an empty list is specified, then there will be <i>no</i> restriction; that is, <i>all</i> components will be considered top level.</dd>
</dl> <h2>CUSTOM MASON CLASSES</h2>
<p>These parameters specify alternate classes to use instead of the default Mason:: classes.</p>
<p>For example, to use your own Compilation base class:</p>

<pre>    my $interp = Mason-&gt;new(base_compilation_class =&gt; 'MyApp::Mason::Compilation', ...);
</pre>
<p>Relevant plugins, if any, will applied to this class to create a final class, which you can get with</p>

<pre>    $interp-&gt;compilation_class
</pre>
<dl> 
<dt>base_code_cache_class</dt> 
<dd>Specify alternate to Mason::CodeCache</dd> 
<dt>base_compilation_class</dt> 
<dd>Specify alternate to Mason::Compilation</dd> 
<dt>base_component_class</dt> 
<dd>Specify alternate to Mason::Component</dd> 
<dt>base_component_moose_class</dt> 
<dd>Specify alternate to Mason::Component::Moose</dd> 
<dt>base_component_class_meta_class</dt> 
<dd>Specify alternate to Mason::Component::ClassMeta</dd> 
<dt>base_component_import_class</dt> 
<dd>Specify alternate to Mason::Component::Import</dd> 
<dt>base_request_class</dt> 
<dd>Specify alternate to Mason::Request</dd> 
<dt>base_result_class</dt> 
<dd>Specify alternate to Mason::Result</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>all_paths ([dir_path])</dt> 
<dd>Returns a list of distinct component paths under <i>dir_path</i>, which defaults to '/' if not provided. For example,  <pre>   $interp-&gt;all_paths('/foo/bar')
      =&gt; ('/foo/bar/baz.mc', '/foo/bar/blargh.mc')
    </pre> <p>Note that these are all component paths, not filenames, and all component roots are searched if there are multiple ones.</p> </dd> 
<dt>comp_exists (path)</dt> 
<dd>Returns a boolean indicating whether a component exists for the absolute component <i>path</i>.</dd> 
<dt>count</dt> 
<dd>Returns the number of this interpreter, a monotonically increasing integer for the process starting at 0.</dd> 
<dt>flush_code_cache</dt> 
<dd>Empties the component cache and removes all component classes.</dd> 
<dt>glob_paths (pattern)</dt> 
<dd>Returns a list of all component paths matching the glob <i>pattern</i>. e.g.  <pre>   $interp-&gt;glob_paths('/foo/b*.mc')
      =&gt; ('/foo/bar.mc', '/foo/baz.mc')
    </pre> <p>Note that these are all component paths, not filenames, and all component roots are searched if there are multiple ones.</p> </dd> 
<dt>load (path)</dt> 
<dd>Returns the component object corresponding to an absolute component <i>path</i>, or undef if none exists. Dies with an error if the component fails to load because of a syntax error.</dd> 
<dt>object_dir</dt> 
<dd>Returns the directory containing component object files.</dd> 
<dt>run ([request params], path, args...)</dt> 
<dd>Creates a new Mason::Request object for the given <i>path</i> and <i>args</i>, and executes it. Returns a Mason::Result object, which is generally accessed to get the output. e.g.  <pre>    my $output = $interp-&gt;run('/foo/bar', baz =&gt; 5)-&gt;output;
    </pre> <p>The first argument may optionally be a hashref of request parameters, which are passed to the Mason::Request constructor. e.g. this tells the request to output to standard output:</p>  <pre>    $interp-&gt;run({out_method =&gt; sub { print $_[0] }}, '/foo/bar', baz =&gt; 5);
    </pre> </dd> 
<dt>set_global (varname, value)</dt> 
<dd>Set the global <i>varname</i> to <i>value</i>. This will be visible in all components loaded by this interpreter. The variables must be on the allow_globals list.  <pre>    $interp-&gt;set_global('$scalar', 5);
    $interp-&gt;set_global('$scalar2', $some_object);
    </pre> <p>See also set_global.</p> </dd>
</dl> <h2>MODIFIABLE METHODS</h2>
<p>These methods are not intended to be called externally, but may be useful to modify with method modifiers in plugins and subclasses. Their APIs will be kept as stable as possible.</p>
<dl> 
<dt>is_pure_perl_comp_path ($path)</dt> 
<dd>Determines whether <i></i><i>$path</i><i></i> is a pure Perl component - by default, uses pure_perl_extensions.</dd> 
<dt>is_top_level_comp_path ($path)</dt> 
<dd>Determines whether <i></i><i>$path</i><i></i> is a valid top-level component - by default, uses top_level_extensions.</dd> 
<dt>modify_loaded_class ( $compc )</dt> 
<dd>An opportunity to modify loaded component class <i></i><i>$compc</i><i></i> (e.g. add additional methods or apply roles) before it is made immutable.</dd> 
<dt>write_object_file ($object_file, $object_contents)</dt> 
<dd>Write compiled component <i></i><i>$object_contents</i><i></i> to <i></i><i>$object_file</i><i></i>. This is an opportunity to modify <i></i><i>$object_contents</i><i></i> before it is written, or <i></i><i>$object_file</i><i></i> after it is written.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

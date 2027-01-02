---
title: "HTML::Mason::Interp(3)"
name: "html-mason-interp"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-interp/"
description: "HTML::Mason::Interp – Mason Component Interpreter"
---

<p>HTML::Mason::Interp – Mason Component Interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $i = HTML::Mason::Interp-&gt;new (data_dir=&gt;'/usr/local/mason',
                                      comp_root=&gt;'/usr/local/www/htdocs/',
                                      ...other params...);</code></pre><h2>DESCRIPTION</h2>
<p>Interp is the Mason workhorse, executing components and routing their output and errors to all the right places. In a mod_perl environment, Interp objects are handed off immediately to an ApacheHandler object which internally calls the Interp implementation methods. In that case the only user method is the <b>new()</b> constructor.</p> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<dl> 
<dt>autohandler_name</dt> 
<dd>File name used for autohandlers. Default is &quot;autohandler&quot;. If this is set to an empty string (&quot;&quot;) then autohandlers are turned off entirely.</dd> 
<dt>buffer_preallocate_size</dt> 
<dd>Number of bytes to preallocate in the output buffer for each request. Defaults to 0. Setting this to, say, your maximum page size (or close to it) can reduce the number of reallocations Perl performs as components add to the output buffer.</dd> 
<dt>code_cache_max_size</dt> 
<dd>Specifies the maximum number of components that should be held in the in-memory code cache. The default is 'unlimited', meaning no components will ever be discarded; Mason can perform certain optimizations in this mode. Setting this to zero disables the code cache entirely. See the code cache section of the administrator's manual for further details.</dd> 
<dt>comp_root</dt> 
<dd>The component root marks the top of your component hierarchy and defines how component paths are translated into real file paths. For example, if your component root is <i>/usr/local/httpd/docs</i>, a component path of <i>/products/index.html</i> translates to the file <i>/usr/local/httpd/docs/products/index.html</i>. <p>Under Apache and CGI, comp_root defaults to the server's document root. In standalone mode comp_root defaults to the current working directory.</p> <p>This parameter may be either a scalar or an array reference. If it is a scalar, it should be a filesystem path indicating the component root. If it is an array reference, it should be of the following form:</p>  <pre> [ [ foo =&gt; '/usr/local/foo' ],
   [ bar =&gt; '/usr/local/bar' ] ]
    </pre> <p>This is an array of two-element array references, not a hash. The &quot;keys&quot; for each path must be unique and their &quot;values&quot; must be filesystem paths. These paths will be searched in the provided order whenever a component path is resolved. For example, given the above component roots and a component path of <i>/products/index.html</i>, Mason would search first for <i>/usr/local/foo/products/index.html</i>, then for <i>/usr/local/bar/products/index.html</i>.</p> <p>The keys are used in several ways. They help to distinguish component caches and object files between different component roots, and they appear in the title() of a component.</p> <p>When you specify a single path for a component root, this is actually translated into</p>  <pre>  [ [ MAIN =&gt; path ] ]
    </pre> <p>If you have turned on dynamic_comp_root, you may modify the component root(s) of an interpreter between requests by calling &quot;$interp-&gt;comp_root&quot; with a value. However, the path associated with any given key may not change between requests. For example, if the initial component root is</p>  <pre> [ [ foo =&gt; '/usr/local/foo' ],
   [ bar =&gt; '/usr/local/bar' ], ]
    </pre> <p>then it may not be changed to</p>  <pre> [ [ foo =&gt; '/usr/local/bar' ],
   [ bar =&gt; '/usr/local/baz' ],
    </pre> <p>but it may be changed to</p>  <pre> [ [ foo   =&gt; '/usr/local/foo' ],
   [ blarg =&gt; '/usr/local/blarg' ] ]
    </pre> <p>In other words, you may add or remove key/path pairs but not modify an already-used key/path pair. The reason for this restriction is that the interpreter maintains a component cache per key that would become invalid if the associated paths were to change.</p> </dd> 
<dt>compiler</dt> 
<dd>The Compiler object to associate with this Interpreter. By default a new object of class compiler_class will be created.</dd> 
<dt>compiler_class</dt> 
<dd>The class to use when creating a compiler. Defaults to HTML::Mason::Compiler.</dd> 
<dt>data_dir</dt> 
<dd>The data directory is a writable directory that Mason uses for various features and optimizations: for example, component object files and data cache files. Mason will create the directory on startup, if necessary, and set its permissions according to the web server User/Group. <p>Under Apache, data_dir defaults to a directory called &quot;mason&quot; under the Apache server root. You will need to change this on certain systems that assign a high-level server root such as <i>/usr</i>!</p> <p>In non-Apache environments, data_dir has no default. If it is left unspecified, Mason will not use object files, and the default data cache class will be &quot;MemoryCache&quot; instead of &quot;FileCache&quot;.</p> </dd> 
<dt>dynamic_comp_root</dt> 
<dd>True or false, defaults to false. Indicates whether the comp_root can be modified on this interpreter between requests. Mason can perform a few optimizations with a fixed component root, so you should only set this to true if you actually need it.</dd> 
<dt>escape_flags</dt> 
<dd>A hash reference of escape flags to set for this object. See the section on the set_escape method for more details.</dd> 
<dt>ignore_warnings_expr</dt> 
<dd>Regular expression indicating which warnings to ignore when loading components. Any warning that is not ignored will prevent the component from being loaded and executed. For example:  <pre>    ignore_warnings_expr =&gt;
        'Global symbol.*requires explicit package'
    </pre> <p>If set to undef, all warnings are heeded. If set to '.', warnings are turned off completely as a specially optimized case.</p> <p>By default, this is set to 'Subroutine .* redefined'. This allows you to declare global subroutines inside &lt;%once&gt; sections and not receive an error when the component is reloaded.</p> </dd> 
<dt>object_file_extension</dt> 
<dd>Extension to add to the end of object files. Default is &quot;.obj&quot;.</dd> 
<dt>preloads</dt> 
<dd>A list of component paths, optionally with glob wildcards, to load when the interpreter initializes. e.g.  <pre>    preloads =&gt; ['/foo/index.html','/bar/*.pl']
    </pre> <p>Default is the empty list. For maximum performance, this should only be used for components that are frequently viewed and rarely updated. See the preloading components section of the administrator's manual for further details.</p> <p>As mentioned in the developer's manual, a component's &quot;&lt;%once&gt;&quot; section is executed when it is loaded. For preloaded components, this means that this section will be executed before a Mason or Apache request exist, so preloading a component that uses $m or $r in a &quot;&lt;%once&gt;&quot; section will fail.</p> </dd> 
<dt>request_class</dt> 
<dd>The class to use when creating requests. Defaults to HTML::Mason::Request.</dd> 
<dt>resolver</dt> 
<dd>The Resolver object to associate with this Compiler. By default a new object of class resolver_class will be created.</dd> 
<dt>resolver_class</dt> 
<dd>The class to use when creating a resolver. Defaults to HTML::Mason::Resolver::File.</dd> 
<dt>static_source</dt> 
<dd>True or false, default is false. When false, Mason checks the timestamp of the component source file each time the component is used to see if it has changed. This provides the instant feedback for source changes that is expected for development. However it does entail a file stat for each component executed. <p>When true, Mason assumes that the component source tree is unchanging: it will not check component source files to determine if the memory cache or object file has expired. This can save many file stats per request. However, in order to get Mason to recognize a component source change, you must flush the memory cache and remove object files. See static_source_touch_file for one easy way to arrange this.</p> <p>We recommend turning this mode on in your production sites if possible, if performance is of any concern.</p> </dd> 
<dt>static_source_touch_file</dt> 
<dd>Specifies a filename that Mason will check once at the beginning of of every request. When the file timestamp changes, Mason will (1) clear its in-memory component cache, and (2) remove object files if they have not already been deleted by another process. <p>This provides a convenient way to implement static_source mode. All you need to do is make sure that a single file gets touched whenever components change. For Mason's part, checking a single file at the beginning of a request is much cheaper than checking every component file when static_source=0.</p> </dd> 
<dt>use_object_files</dt> 
<dd>True or false, default is true. Specifies whether Mason creates object files to save the results of component parsing. You may want to turn off object files for disk space reasons, but otherwise this should be left alone.</dd>
</dl> <h2>ACCESSOR METHODS</h2>
<p>All of the above properties have standard accessor methods of the same name. Only comp_root and ignore_warnings_expr can be modified in an existing interpreter; the rest are read-only.</p> <h2>ESCAPE FLAG METHODS</h2>
<dl> 
<dt>apply_escapes ($text, $flags, [more flags...])</dt> 
<dd>This method applies a one or more escapes to a piece of text. The escapes are specified by giving their flag. Each escape is applied to the text in turn, after which the now-modified text is returned.</dd> 
<dt>remove_escape ($name)</dt> 
<dd>Given an escape name, this removes that escape from the interpreter's known escapes. If the name is not recognized, it is simply ignored.</dd> 
<dt>set_escape ($name =&gt; see below])</dt> 
<dd>This method is called to add an escape flag to the list of known escapes for the interpreter. The flag may only consist of the characters matching &quot;\w&quot; and the dash (-). It must start with an alpha character or an underscore (_). <p>The right hand side may be one of several things. It can be a subroutine reference. It can also be a string match &quot;/^\w+$/&quot;, in which case it is assumed to be the name of a subroutine in the &quot;HTML::Mason::Escapes&quot; module. Finally, if it is a string that does not match the above regex, then it is assumed to be &quot;eval&quot;able code, which will return a subroutine reference.</p> <p>When setting these with &quot;PerlSetVar&quot; directives in an Apache configuration file, you can set them like this:</p>  <pre>  PerlSetVar  MasonEscapeFlags  &quot;h =&gt; \&amp;HTML::Mason::Escapes::basic_html_escape&quot;
  PerlSetVar  MasonEscapeFlags  &quot;flag  =&gt; \&amp;subroutine&quot;
  PerlSetVar  MasonEscapeFlags  &quot;uc    =&gt; sub { ${$_[0]} = uc ${$_[0]}; }&quot;
  PerlAddVar  MasonEscapeFlags  &quot;thing =&gt; other_thing&quot;
    </pre> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>comp_exists (path)</dt> 
<dd>Given an <i>absolute</i> component path, this method returns a boolean value indicating whether or not a component exists for that path.</dd> 
<dt>exec (comp, args...)</dt> 
<dd>Creates a new HTML::Mason::Request object for the given <i>comp</i> and <i>args</i>, and executes it. The return value is the return value of <i>comp</i>, if any. <p>This is useful for running Mason outside of a web environment. See &quot;using Mason from a standalone script&quot; in HTML::Mason::Admin for examples.</p> <p>This method isn't generally useful in a mod_perl environment; see subrequests instead.</p> </dd> 
<dt>flush_code_cache</dt> 
<dd>Empties the component cache. When using Perl 5.00503 or earlier, you should call this when finished with an interpreter, in order to remove circular references that would prevent the interpreter from being destroyed.</dd> 
<dt>load (path)</dt> 
<dd>Returns the component object corresponding to an absolute component &quot;path&quot;, or undef if none exists. Dies with an error if the component fails to load because of a syntax error.</dd> 
<dt>make_component (comp_source =&gt; ... )</dt> 
 
<dt>make_component (comp_file =&gt; ... )</dt> 
<dd>This method compiles Mason component source code and returns a Component object. The source may be passed in as a string in &quot;comp_source&quot;, or as a filename in &quot;comp_file&quot;. When using &quot;comp_file&quot;, the filename is specified as a path on the file system, not as a path relative to Mason's component root (see $m-&gt;fetch_comp for that). <p>If Mason encounters an error during processing, an exception will be thrown.</p> <p>Example of usage:</p>  <pre>    # Make an anonymous component
    my $anon_comp =
      eval { $interp-&gt;make_component
               ( comp_source =&gt; '&lt;%perl&gt;my $name = &quot;World&quot;;&lt;/%perl&gt;Hello &lt;% $name %&gt;!' ) };
    die $@ if $@;
    $m-&gt;comp($anon_comp);
    </pre> </dd> 
<dt>make_request (@request_params)</dt> 
<dd>This method creates a Mason request object. The arguments to be passed are the same as those for the &quot;HTML::Mason::Request-&gt;new&quot; constructor or its relevant subclass. This method will likely only be of interest to those attempting to write new handlers or to subclass &quot;HTML::Mason::Interp&quot;. If you want to create a <i>subrequest</i>, see subrequests instead.</dd> 
<dt>purge_code_cache ()</dt> 
<dd>Called during request execution in order to clear out the code cache. Mainly useful to subclasses that may want to take some custom action upon clearing the cache.</dd> 
<dt>set_global ($varname, [values...])</dt> 
<dd>This method sets a global to be used in components. &quot;varname&quot; is a variable name, optionally preceded with a prefix (&quot;$&quot;, &quot;@&quot;, or &quot;%&quot;); if the prefix is omitted then &quot;$&quot; is assumed. &quot;varname&quot; is followed by a value, in the case of a scalar, or by one or more values in the case of a list or hash. For example:  <pre>    # Set a global variable $dbh containing the database handle
    $interp-&gt;set_global(dbh =&gt; DBI-&gt;connect(...));
    # Set a global hash %session from a local hash
    $interp-&gt;set_global('%session', %s);
    </pre> <p>The global is set in the package that components run in: usually &quot;HTML::Mason::Commands&quot;, although this can be overridden via the in_package parameter. The lines above, for example, are equivalent to:</p>  <pre>    $HTML::Mason::Commands::dbh = DBI-&gt;connect(...);
    %HTML::Mason::Commands::session = %s;
    </pre> <p>assuming that in_package has not been changed.</p> <p>Any global that you set should also be registered with the allow_globals parameter; otherwise you'll get warnings from &quot;strict&quot;.</p> </dd>
</dl>

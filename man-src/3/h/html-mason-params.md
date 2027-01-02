---
title: "HTML::Mason::Params(3)"
name: "html-mason-params"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-params/"
description: "HTML::Mason::Params – Mason configuration parameters"
---

<p>HTML::Mason::Params – Mason configuration parameters</p> <h2>DESCRIPTION</h2>
<p>This document lists all of the Mason configuration parameters that are intended to be used by end users.</p> <h2>PERL AND APACHE NAMES</h2>
<p>Each parameter has two names: a Perl version and an Apache version. The Perl version uses &quot;lowercase_with_underscores&quot;, while the Apache version uses &quot;StudlyCaps&quot; with a &quot;Mason&quot; prefix. The conversion from one version to the other is otherwise very predictable. For example,</p>
<ul> <li>&quot;autohandler_name&quot; &quot;&lt;--&gt;&quot; &quot;MasonAutohandlerName&quot;</li> <li>&quot;comp_root&quot; &quot;&lt;--&gt;&quot; &quot;MasonCompRoot&quot;</li> <li>&quot;data_cache_defaults&quot; &quot;&lt;--&gt;&quot; &quot;MasonDataCacheDefaults&quot;</li>
</ul> <h3>Where Apache Names Are Used</h3>
<p>The Apache parameter names are used in the Apache configuration file in an httpd-based configuration.</p> <h3>Where Perl Names Are Used</h3>
<p>The Perl parameter names are used from Perl code, i.e. anywhere other than the Apache configuration file. For example,</p>
<ul> <li>In an custom wrapper-based configuration, you can pass most of these parameters to the ApacheHandler constructor.</li> <li>In a standalone Mason script, you can pass most of these parameters to the Interp constructor.</li> <li>When launching a subrequest, you can pass any of the &quot;HTML::Mason::Request&quot; parameters to make_subrequest.</li>
</ul> <h2>PARAMETERS</h2> <h3>allow_globals</h3>
<ul> <li>Perl name: allow_globals</li> <li>Apache name: MasonAllowGlobals</li> <li>Type in httpd.conf: list</li> <li>Default: []</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>List of variable names, complete with prefix (&quot;$@%&quot;), that you intend to use as globals in components. Normally global variables are forbidden by &quot;strict&quot;, but any variable mentioned in this list is granted a reprieve via a &quot;use vars&quot; statement. For example:</p>

<pre>    allow_globals =&gt; [qw($DBH %session)]
</pre>
<p>In a mod_perl environment, $r (the request object) is automatically added to this list.</p> <h3>apache_status_title</h3>
<ul> <li>Perl name: apache_status_title</li> <li>Apache name: MasonApacheStatusTitle</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason status</li> <li>Belongs to: &quot;HTML::Mason::ApacheHandler&quot;</li>
</ul>
<p>Title that you want this ApacheHandler to appear as under Apache::Status. Default is &quot;HTML::Mason status&quot;. This is useful if you create more than one ApacheHandler object and want them all visible via Apache::Status.</p> <h3>args_method</h3>
<ul> <li>Perl name: args_method</li> <li>Apache name: MasonArgsMethod</li> <li>Type in httpd.conf: string</li> <li>Default: mod_perl</li> <li>Belongs to: &quot;HTML::Mason::ApacheHandler&quot;</li>
</ul>
<p>Method to use for unpacking GET and POST arguments. The valid options are 'CGI' and 'mod_perl'; these indicate that a &quot;CGI.pm&quot; or &quot;Apache::Request&quot; object (respectively) will be created for the purposes of argument handling.</p>
<p>'mod_perl' is the default under mod_perl-1 and requires that you have installed the &quot;Apache::Request&quot; package. Under mod_perl-2, the default is 'CGI' because &quot;Apache2::Request&quot; is still in development.</p>
<p>If args_method is 'mod_perl', the $r global is upgraded to an Apache::Request object. This object inherits all Apache methods and adds a few of its own, dealing with parameters and file uploads. See &quot;Apache::Request&quot; for more information.</p>
<p>If the args_method is 'CGI', the Mason request object ($m) will have a method called &quot;cgi_object&quot; available. This method returns the CGI object used for argument processing.</p>
<p>While Mason will load &quot;Apache::Request&quot; or &quot;CGI&quot; as needed at runtime, it is recommended that you preload the relevant module either in your <i>httpd.conf</i> or <i>handler.pl</i> file, as this will save some memory.</p> <h3>auto_send_headers</h3>
<ul> <li>Perl name: auto_send_headers</li> <li>Apache name: MasonAutoSendHeaders</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Request::ApacheHandler&quot;</li>
</ul>
<p>True or false, default is true. Indicates whether Mason should automatically send HTTP headers before sending content back to the client. If you set to false, you should call &quot;$r-&gt;send_http_header&quot; manually.</p>
<p>See the sending HTTP headers section of the developer's manual for more details about the automatic header feature.</p>
<p>NOTE: This parameter has no effect under mod_perl-2, since calling &quot;$r-&gt;send_http_header&quot; is no longer needed.</p> <h3>autoflush</h3>
<ul> <li>Perl name: autoflush</li> <li>Apache name: MasonAutoflush</li> <li>Type in httpd.conf: boolean</li> <li>Default: 0</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>True or false, default is false. Indicates whether to flush the output buffer (&quot;$m-&gt;flush_buffer&quot;) after every string is output. Turn on autoflush if you need to send partial output to the client, for example in a progress meter.</p>
<p>As of Mason 1.3, autoflush will only work if enable_autoflush has been set. Components can be compiled more efficiently if they don't have to check for autoflush. Before using autoflush you might consider whether a few manual &quot;$m-&gt;flush_buffer&quot; calls would work nearly as well.</p> <h3>autohandler_name</h3>
<ul> <li>Perl name: autohandler_name</li> <li>Apache name: MasonAutohandlerName</li> <li>Type in httpd.conf: string</li> <li>Default: autohandler</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>File name used for autohandlers. Default is &quot;autohandler&quot;. If this is set to an empty string (&quot;&quot;) then autohandlers are turned off entirely.</p> <h3>buffer_preallocate_size</h3>
<ul> <li>Perl name: buffer_preallocate_size</li> <li>Apache name: MasonBufferPreallocateSize</li> <li>Type in httpd.conf: string</li> <li>Default: 0</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>Number of bytes to preallocate in the output buffer for each request. Defaults to 0. Setting this to, say, your maximum page size (or close to it) can reduce the number of reallocations Perl performs as components add to the output buffer.</p> <h3>code_cache_max_size</h3>
<ul> <li>Perl name: code_cache_max_size</li> <li>Apache name: MasonCodeCacheMaxSize</li> <li>Type in httpd.conf: string</li> <li>Default: unlimited</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>Specifies the maximum number of components that should be held in the in-memory code cache. The default is 'unlimited', meaning no components will ever be discarded; Mason can perform certain optimizations in this mode. Setting this to zero disables the code cache entirely. See the code cache section of the administrator's manual for further details.</p> <h3>comp_class</h3>
<ul> <li>Perl name: comp_class</li> <li>Apache name: MasonCompClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Component</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>The class into which component objects are blessed. This defaults to HTML::Mason::Component.</p> <h3>comp_root</h3>
<ul> <li>Perl name: comp_root</li> <li>Apache name: MasonCompRoot</li> <li>Type in httpd.conf: list</li> <li>Default: Varies</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>The component root marks the top of your component hierarchy and defines how component paths are translated into real file paths. For example, if your component root is <i>/usr/local/httpd/docs</i>, a component path of <i>/products/index.html</i> translates to the file <i>/usr/local/httpd/docs/products/index.html</i>.</p>
<p>Under Apache and CGI, comp_root defaults to the server's document root. In standalone mode comp_root defaults to the current working directory.</p>
<p>This parameter may be either a scalar or an array reference. If it is a scalar, it should be a filesystem path indicating the component root. If it is an array reference, it should be of the following form:</p>

<pre> [ [ foo =&gt; '/usr/local/foo' ],
   [ bar =&gt; '/usr/local/bar' ] ]
</pre>
<p>This is an array of two-element array references, not a hash. The &quot;keys&quot; for each path must be unique and their &quot;values&quot; must be filesystem paths. These paths will be searched in the provided order whenever a component path is resolved. For example, given the above component roots and a component path of <i>/products/index.html</i>, Mason would search first for <i>/usr/local/foo/products/index.html</i>, then for <i>/usr/local/bar/products/index.html</i>.</p>
<p>The keys are used in several ways. They help to distinguish component caches and object files between different component roots, and they appear in the title() of a component.</p>
<p>When you specify a single path for a component root, this is actually translated into</p>

<pre>  [ [ MAIN =&gt; path ] ]
</pre>
<p>If you have turned on dynamic_comp_root, you may modify the component root(s) of an interpreter between requests by calling &quot;$interp-&gt;comp_root&quot; with a value. However, the path associated with any given key may not change between requests. For example, if the initial component root is</p>

<pre> [ [ foo =&gt; '/usr/local/foo' ],
   [ bar =&gt; '/usr/local/bar' ], ]
</pre>
<p>then it may not be changed to</p>

<pre> [ [ foo =&gt; '/usr/local/bar' ],
   [ bar =&gt; '/usr/local/baz' ],
</pre>
<p>but it may be changed to</p>

<pre> [ [ foo   =&gt; '/usr/local/foo' ],
   [ blarg =&gt; '/usr/local/blarg' ] ]
</pre>
<p>In other words, you may add or remove key/path pairs but not modify an already-used key/path pair. The reason for this restriction is that the interpreter maintains a component cache per key that would become invalid if the associated paths were to change.</p> <h3>compiler_class</h3>
<ul> <li>Perl name: compiler_class</li> <li>Apache name: MasonCompilerClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Compiler::ToObject</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>The class to use when creating a compiler. Defaults to HTML::Mason::Compiler::ToObject.</p> <h3>component_error_handler</h3>
<ul> <li>Perl name: component_error_handler</li> <li>Apache name: MasonComponentErrorHandler</li> <li>Type in httpd.conf: code</li> <li>Default: sub { package HTML::Mason::Exceptions; use warnings; use strict 'refs'; my($err) = @_; return unless $err; if (UNIVERSAL::can($err, 'rethrow')) { $err-&gt;rethrow; } elsif (ref $err) { die $err; } 'HTML::Mason::Exception'-&gt;throw('error', $err); }</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>A code reference used to handle errors thrown during component compilation or runtime. By default, this is a subroutine that turns non-exception object errors in components into exceptions. If this parameter is set to a false value, these errors are simply rethrown as-is.</p>
<p>Turning exceptions into objects can be expensive, since this will cause the generation of a stack trace for each error. If you are using strings or unblessed references as exceptions in your code, you may want to turn this off as a performance boost.</p> <h3>data_cache_api</h3>
<ul> <li>Perl name: data_cache_api</li> <li>Apache name: MasonDataCacheApi</li> <li>Type in httpd.conf: string</li> <li>Default: 1.1</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>The &quot;$m-&gt;cache&quot; API to use:</p>
<ul> <li>'1.1', the default, indicates a &quot;Cache::Cache&quot; based API.</li> <li>'chi' indicates a &quot;CHI&quot; based API.</li> <li>'1.0' indicates the custom cache API used in Mason 1.0x and earlier. This compatibility layer is provided as a convenience for users upgrading from older versions of Mason, but will not be supported indefinitely.</li>
</ul> <h3>data_cache_defaults</h3>
<ul> <li>Perl name: data_cache_defaults</li> <li>Apache name: MasonDataCacheDefaults</li> <li>Type in httpd.conf: hash_list</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>A hash reference of default options to use for the &quot;$m-&gt;cache&quot; command. For example, to use Cache::Cache's &quot;MemoryCache&quot; implementation by default:</p>

<pre>    data_cache_defaults =&gt; {cache_class =&gt; 'MemoryCache'}
</pre>
<p>To use the CHI &quot;FastMmap&quot; driver by default:</p>

<pre>    data_cache_api      =&gt; 'CHI',
    data_cache_defaults =&gt; {driver =&gt; 'FastMmap'},
</pre>
<p>These settings are overridden by options given to particular &quot;$m-&gt;cache&quot; calls.</p> <h3>data_dir</h3>
<ul> <li>Perl name: data_dir</li> <li>Apache name: MasonDataDir</li> <li>Type in httpd.conf: string</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>The data directory is a writable directory that Mason uses for various features and optimizations: for example, component object files and data cache files. Mason will create the directory on startup, if necessary, and set its permissions according to the web server User/Group.</p>
<p>Under Apache, data_dir defaults to a directory called &quot;mason&quot; under the Apache server root. You will need to change this on certain systems that assign a high-level server root such as <i>/usr</i>!</p>
<p>In non-Apache environments, data_dir has no default. If it is left unspecified, Mason will not use object files, and the default data cache class will be &quot;MemoryCache&quot; instead of &quot;FileCache&quot;.</p> <h3>decline_dirs</h3>
<ul> <li>Perl name: decline_dirs</li> <li>Apache name: MasonDeclineDirs</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::ApacheHandler&quot;</li>
</ul>
<p>True or false, default is true. Indicates whether Mason should decline directory requests, leaving Apache to serve up a directory index or a &quot;FORBIDDEN&quot; error as appropriate. See the allowing directory requests section of the administrator's manual for more information about handling directories with Mason.</p> <h3>default_escape_flags</h3>
<ul> <li>Perl name: default_escape_flags</li> <li>Apache name: MasonDefaultEscapeFlags</li> <li>Type in httpd.conf: string</li> <li>Default: []</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>Escape flags to apply to all &lt;% %&gt; expressions by default. The current valid flags are</p>

<pre>    h - escape for HTML ('&lt;' =&gt; '&amp;lt;', etc.)
    u - escape for URL (':' =&gt; '%3A', etc.)
</pre>
<p>The developer can override default escape flags on a per-expression basis; see the escaping expressions section of the developer's manual.</p>
<p>If you want to set <i>multiple</i> flags as the default, this should be given as a reference to an array of flags.</p> <h3>define_args_hash</h3>
<ul> <li>Perl name: define_args_hash</li> <li>Apache name: MasonDefineArgsHash</li> <li>Type in httpd.conf: string</li> <li>Default: auto</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>One of &quot;always&quot;, &quot;auto&quot;, or &quot;never&quot;. This determines whether or not an %ARGS hash is created in components. If it is set to &quot;always&quot;, one is always defined. If set to &quot;never&quot;, it is never defined.</p>
<p>The default, &quot;auto&quot;, will cause the hash to be defined only if some part of the component contains the string &quot;ARGS&quot;. This is somewhat crude, and may result in some false positives, but this is preferable to false negatives.</p>
<p>Not defining the args hash means that we can avoid copying component arguments, which can save memory and slightly improve execution speed.</p> <h3>dhandler_name</h3>
<ul> <li>Perl name: dhandler_name</li> <li>Apache name: MasonDhandlerName</li> <li>Type in httpd.conf: string</li> <li>Default: dhandler</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>File name used for dhandlers. Default is &quot;dhandler&quot;. If this is set to an empty string (&quot;&quot;) then dhandlers are turned off entirely.</p> <h3>dynamic_comp_root</h3>
<ul> <li>Perl name: dynamic_comp_root</li> <li>Apache name: MasonDynamicCompRoot</li> <li>Type in httpd.conf: boolean</li> <li>Default: 0</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>True or false, defaults to false. Indicates whether the comp_root can be modified on this interpreter between requests. Mason can perform a few optimizations with a fixed component root, so you should only set this to true if you actually need it.</p> <h3>enable_autoflush</h3>
<ul> <li>Perl name: enable_autoflush</li> <li>Apache name: MasonEnableAutoflush</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>True or false, default is true. Indicates whether components are compiled with support for autoflush. The component can be compiled to a more efficient form if it does not have to check for autoflush mode, so you should set this to 0 if you can.</p> <h3>error_format</h3>
<ul> <li>Perl name: error_format</li> <li>Apache name: MasonErrorFormat</li> <li>Type in httpd.conf: string</li> <li>Default: Varies</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>Indicates how errors are formatted. The built-in choices are</p>
<ul> <li><i>brief</i> - just the error message with no trace information</li> <li><i>text</i> - a multi-line text format</li> <li><i>line</i> - a single-line text format, with different pieces of information separated by tabs (useful for log files)</li> <li><i>html</i> - a fancy html format</li>
</ul>
<p>The default format under Apache and CGI is either <i>line</i> or <i>html</i> depending on whether the error mode is <i>fatal</i> or <i>output</i>, respectively. The default for standalone mode is <i>text</i>.</p>
<p>The formats correspond to &quot;HTML::Mason::Exception&quot; methods named as_<i>format</i>. You can define your own format by creating an appropriately named method; for example, to define an &quot;xml&quot; format, create a method &quot;HTML::Mason::Exception::as_xml&quot; patterned after one of the built-in methods.</p> <h3>error_mode</h3>
<ul> <li>Perl name: error_mode</li> <li>Apache name: MasonErrorMode</li> <li>Type in httpd.conf: string</li> <li>Default: Varies</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>Indicates how errors are returned to the caller. The choices are <i>fatal</i>, meaning die with the error, and <i>output</i>, meaning output the error just like regular output.</p>
<p>The default under Apache and CGI is <i>output</i>, causing the error to be displayed in the browser. The default for standalone mode is <i>fatal</i>.</p> <h3>escape_flags</h3>
<ul> <li>Perl name: escape_flags</li> <li>Apache name: MasonEscapeFlags</li> <li>Type in httpd.conf: hash_list</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>A hash reference of escape flags to set for this object. See the section on the set_escape method for more details.</p> <h3>ignore_warnings_expr</h3>
<ul> <li>Perl name: ignore_warnings_expr</li> <li>Apache name: MasonIgnoreWarningsExpr</li> <li>Type in httpd.conf: regex</li> <li>Default: qr/Subroutine .* redefined/i</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>Regular expression indicating which warnings to ignore when loading components. Any warning that is not ignored will prevent the component from being loaded and executed. For example:</p>

<pre>    ignore_warnings_expr =&gt;
        'Global symbol.*requires explicit package'
</pre>
<p>If set to undef, all warnings are heeded. If set to '.', warnings are turned off completely as a specially optimized case.</p>
<p>By default, this is set to 'Subroutine .* redefined'. This allows you to declare global subroutines inside &lt;%once&gt; sections and not receive an error when the component is reloaded.</p> <h3>in_package</h3>
<ul> <li>Perl name: in_package</li> <li>Apache name: MasonInPackage</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Commands</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>This is the package in which a component's code is executed. For historical reasons, this defaults to &quot;HTML::Mason::Commands&quot;.</p> <h3>interp_class</h3>
<ul> <li>Perl name: interp_class</li> <li>Apache name: MasonInterpClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Interp</li> <li>Belongs to: &quot;HTML::Mason::ApacheHandler&quot;</li>
</ul>
<p>The class to use when creating a interpreter. Defaults to HTML::Mason::Interp.</p> <h3>lexer_class</h3>
<ul> <li>Perl name: lexer_class</li> <li>Apache name: MasonLexerClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Lexer</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>The class to use when creating a lexer. Defaults to HTML::Mason::Lexer.</p> <h3>max_recurse</h3>
<ul> <li>Perl name: max_recurse</li> <li>Apache name: MasonMaxRecurse</li> <li>Type in httpd.conf: string</li> <li>Default: 32</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>The maximum recursion depth for the component stack, for the request stack, and for the inheritance stack. An error is signalled if the maximum is exceeded. Default is 32.</p> <h3>named_component_subs</h3>
<ul> <li>Perl name: named_component_subs</li> <li>Apache name: MasonNamedComponentSubs</li> <li>Type in httpd.conf: boolean</li> <li>Default: 0</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>When compiling a component, use uniquely named subroutines for the a component's body, subcomponents, and methods. Doing this allows you to effectively profile Mason components. Without this, all components simply show up as __ANON__ or something similar in the profiler.</p> <h3>object_file_extension</h3>
<ul> <li>Perl name: object_file_extension</li> <li>Apache name: MasonObjectFileExtension</li> <li>Type in httpd.conf: string</li> <li>Default: .obj</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>Extension to add to the end of object files. Default is &quot;.obj&quot;.</p> <h3>out_method</h3>
<ul> <li>Perl name: out_method</li> <li>Apache name: MasonOutMethod</li> <li>Type in httpd.conf: code</li> <li>Default: Print to STDOUT</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>Indicates where to send output. If out_method is a reference to a scalar, output is appended to the scalar. If out_method is a reference to a subroutine, the subroutine is called with each output string. For example, to send output to a file called &quot;mason.out&quot;:</p>

<pre>    my $fh = new IO::File &quot;&gt;mason.out&quot;;
    ...
    out_method =&gt; sub { $fh-&gt;print($_[0]) }
</pre>
<p>By default, out_method prints to standard output. Under Apache, standard output is redirected to &quot;$r-&gt;print&quot;.</p> <h3>plugins</h3>
<ul> <li>Perl name: plugins</li> <li>Apache name: MasonPlugins</li> <li>Type in httpd.conf: list</li> <li>Default: []</li> <li>Belongs to: &quot;HTML::Mason::Request&quot;</li>
</ul>
<p>An array of plugins that will be called at various stages of request processing. Please see HTML::Mason::Plugin for details.</p> <h3>postamble</h3>
<ul> <li>Perl name: postamble</li> <li>Apache name: MasonPostamble</li> <li>Type in httpd.conf: string</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>Text given for this parameter is placed at the end of each component. See also preamble. The request will be available as $m in postamble code.</p> <h3>postprocess_perl</h3>
<ul> <li>Perl name: postprocess_perl</li> <li>Apache name: MasonPostprocessPerl</li> <li>Type in httpd.conf: code</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>Sub reference that is called to postprocess the Perl portion of a compiled component, just before it is assembled into its final subroutine form. The sub is called with a single parameter, a scalar reference to the Perl portion of the component. The sub is expected to process the string in-place. See also preprocess and postprocess_text.</p> <h3>postprocess_text</h3>
<ul> <li>Perl name: postprocess_text</li> <li>Apache name: MasonPostprocessText</li> <li>Type in httpd.conf: code</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>Sub reference that is called to postprocess the text portion of a compiled component, just before it is assembled into its final subroutine form. The sub is called with a single parameter, a scalar reference to the text portion of the component. The sub is expected to process the string in-place. See also preprocess and postprocess_perl.</p> <h3>preamble</h3>
<ul> <li>Perl name: preamble</li> <li>Apache name: MasonPreamble</li> <li>Type in httpd.conf: string</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>Text given for this parameter is placed at the beginning of each component, but after the execution of any &quot;&lt;%once&gt;&quot; block. See also postamble. The request will be available as $m in preamble code.</p> <h3>preloads</h3>
<ul> <li>Perl name: preloads</li> <li>Apache name: MasonPreloads</li> <li>Type in httpd.conf: list</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>A list of component paths, optionally with glob wildcards, to load when the interpreter initializes. e.g.</p>

<pre>    preloads =&gt; ['/foo/index.html','/bar/*.pl']
</pre>
<p>Default is the empty list. For maximum performance, this should only be used for components that are frequently viewed and rarely updated. See the preloading components section of the administrator's manual for further details.</p>
<p>As mentioned in the developer's manual, a component's &quot;&lt;%once&gt;&quot; section is executed when it is loaded. For preloaded components, this means that this section will be executed before a Mason or Apache request exist, so preloading a component that uses $m or $r in a &quot;&lt;%once&gt;&quot; section will fail.</p> <h3>preprocess</h3>
<ul> <li>Perl name: preprocess</li> <li>Apache name: MasonPreprocess</li> <li>Type in httpd.conf: code</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>Sub reference that is called to preprocess each component before the compiler does it's magic. The sub is called with a single parameter, a scalar reference to the script. The sub is expected to process the script in-place. This is one way to extend the HTML::Mason syntax with new tags, etc., although a much more flexible way is to subclass the Lexer or Compiler class. See also postprocess_text and postprocess_perl.</p> <h3>request_class</h3>
<ul> <li>Perl name: request_class</li> <li>Apache name: MasonRequestClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Request</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>The class to use when creating requests. Defaults to HTML::Mason::Request.</p> <h3>resolver_class</h3>
<ul> <li>Perl name: resolver_class</li> <li>Apache name: MasonResolverClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Resolver::File</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>The class to use when creating a resolver. Defaults to HTML::Mason::Resolver::File.</p> <h3>static_source</h3>
<ul> <li>Perl name: static_source</li> <li>Apache name: MasonStaticSource</li> <li>Type in httpd.conf: boolean</li> <li>Default: 0</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>True or false, default is false. When false, Mason checks the timestamp of the component source file each time the component is used to see if it has changed. This provides the instant feedback for source changes that is expected for development. However it does entail a file stat for each component executed.</p>
<p>When true, Mason assumes that the component source tree is unchanging: it will not check component source files to determine if the memory cache or object file has expired. This can save many file stats per request. However, in order to get Mason to recognize a component source change, you must flush the memory cache and remove object files. See static_source_touch_file for one easy way to arrange this.</p>
<p>We recommend turning this mode on in your production sites if possible, if performance is of any concern.</p> <h3>static_source_touch_file</h3>
<ul> <li>Perl name: static_source_touch_file</li> <li>Apache name: MasonStaticSourceTouchFile</li> <li>Type in httpd.conf: string</li> <li>Default: None</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>Specifies a filename that Mason will check once at the beginning of of every request. When the file timestamp changes, Mason will (1) clear its in-memory component cache, and (2) remove object files if they have not already been deleted by another process.</p>
<p>This provides a convenient way to implement static_source mode. All you need to do is make sure that a single file gets touched whenever components change. For Mason's part, checking a single file at the beginning of a request is much cheaper than checking every component file when static_source=0.</p> <h3>subcomp_class</h3>
<ul> <li>Perl name: subcomp_class</li> <li>Apache name: MasonSubcompClass</li> <li>Type in httpd.conf: string</li> <li>Default: HTML::Mason::Component::Subcomponent</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>The class into which subcomponent objects are blessed. This defaults to HTML::Mason::Component::Subcomponent.</p> <h3>use_object_files</h3>
<ul> <li>Perl name: use_object_files</li> <li>Apache name: MasonUseObjectFiles</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Interp&quot;</li>
</ul>
<p>True or false, default is true. Specifies whether Mason creates object files to save the results of component parsing. You may want to turn off object files for disk space reasons, but otherwise this should be left alone.</p> <h3>use_source_line_numbers</h3>
<ul> <li>Perl name: use_source_line_numbers</li> <li>Apache name: MasonUseSourceLineNumbers</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Compiler&quot;</li>
</ul>
<p>True or false, default is true. Indicates whether component line numbers that appear in error messages, stack traces, etc. are in terms of the source file instead of the object file. Mason does this by inserting '#line' directives into compiled components. While source line numbers are more immediately helpful, object file line numbers may be more appropriate for in-depth debugging sessions.</p> <h3>use_strict</h3>
<ul> <li>Perl name: use_strict</li> <li>Apache name: MasonUseStrict</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>True or false, default is true. Indicates whether or not a given component should &quot;use strict&quot;.</p> <h3>use_warnings</h3>
<ul> <li>Perl name: use_warnings</li> <li>Apache name: MasonUseWarnings</li> <li>Type in httpd.conf: boolean</li> <li>Default: 1</li> <li>Belongs to: &quot;HTML::Mason::Compiler::ToObject&quot;</li>
</ul>
<p>True or false, default is false. Indicates whether or not a given component should &quot;use warnings&quot;.</p>

---
title: "HTML::Mason::Request(3)"
name: "html-mason-request"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-request/"
description: "HTML::Mason::Request – Mason Request Class"
---

<p>HTML::Mason::Request – Mason Request Class</p> <h2>SYNOPSIS</h2>
<pre><code>    $m-&gt;abort (...)
    $m-&gt;comp (...)
    etc.</code></pre><h2>DESCRIPTION</h2>
<p>The Request API is your gateway to all Mason features not provided by syntactic tags. Mason creates a new Request object for every web request. Inside a component you access the current request object via the global $m. Outside of a component, you can use the class method &quot;instance&quot;.</p> <h2>COMPONENT PATHS</h2>
<p>The methods Request-&gt;comp, Request-&gt;comp_exists, and Request-&gt;fetch_comp take a component path argument. Component paths are like URL paths, and always use a forward slash (/) as the separator, regardless of what your operating system uses.</p>
<ul> <li>If the path is absolute (starting with a '/'), then the component is found relative to the component root.</li> <li>If the path is relative (no leading '/'), then the component is found relative to the current component directory.</li> <li>If the path matches both a subcomponent and file-based component, the subcomponent takes precedence.</li>
</ul> <h2>PARAMETERS TO THE <b>new()</b> CONSTRUCTOR</h2>
<dl> 
<dt>autoflush</dt> 
<dd>True or false, default is false. Indicates whether to flush the output buffer (&quot;$m-&gt;flush_buffer&quot;) after every string is output. Turn on autoflush if you need to send partial output to the client, for example in a progress meter. <p>As of Mason 1.3, autoflush will only work if enable_autoflush has been set. Components can be compiled more efficiently if they don't have to check for autoflush. Before using autoflush you might consider whether a few manual &quot;$m-&gt;flush_buffer&quot; calls would work nearly as well.</p> </dd> 
<dt>data_cache_api</dt> 
<dd>The &quot;$m-&gt;cache&quot; API to use:</dd>
</dl> <ul> <li>'1.1', the default, indicates a &quot;Cache::Cache&quot; based API.</li> <li>'chi' indicates a &quot;CHI&quot; based API.</li> <li>'1.0' indicates the custom cache API used in Mason 1.0x and earlier. This compatibility layer is provided as a convenience for users upgrading from older versions of Mason, but will not be supported indefinitely.</li>
</ul> 
<dl> 
<dt>data_cache_defaults</dt> 
<dd>A hash reference of default options to use for the &quot;$m-&gt;cache&quot; command. For example, to use Cache::Cache's &quot;MemoryCache&quot; implementation by default:  <pre>    data_cache_defaults =&gt; {cache_class =&gt; 'MemoryCache'}
    </pre> <p>To use the CHI &quot;FastMmap&quot; driver by default:</p>  <pre>    data_cache_api      =&gt; 'CHI',
    data_cache_defaults =&gt; {driver =&gt; 'FastMmap'},
    </pre> <p>These settings are overridden by options given to particular &quot;$m-&gt;cache&quot; calls.</p> </dd> 
<dt>dhandler_name</dt> 
<dd>File name used for dhandlers. Default is &quot;dhandler&quot;. If this is set to an empty string (&quot;&quot;) then dhandlers are turned off entirely.</dd> 
<dt>error_format</dt> 
<dd>Indicates how errors are formatted. The built-in choices are</dd>
</dl> <ul> <li><i>brief</i> - just the error message with no trace information</li> <li><i>text</i> - a multi-line text format</li> <li><i>line</i> - a single-line text format, with different pieces of information separated by tabs (useful for log files)</li> <li><i>html</i> - a fancy html format</li>
</ul> <p>The default format under Apache and CGI is either <i>line</i> or <i>html</i> depending on whether the error mode is <i>fatal</i> or <i>output</i>, respectively. The default for standalone mode is <i>text</i>.</p>
<p>The formats correspond to &quot;HTML::Mason::Exception&quot; methods named as_<i>format</i>. You can define your own format by creating an appropriately named method; for example, to define an &quot;xml&quot; format, create a method &quot;HTML::Mason::Exception::as_xml&quot; patterned after one of the built-in methods.</p> <dl> 
<dt>error_mode</dt> 
<dd>Indicates how errors are returned to the caller. The choices are <i>fatal</i>, meaning die with the error, and <i>output</i>, meaning output the error just like regular output. <p>The default under Apache and CGI is <i>output</i>, causing the error to be displayed in the browser. The default for standalone mode is <i>fatal</i>.</p> </dd> 
<dt>component_error_handler</dt> 
<dd>A code reference used to handle errors thrown during component compilation or runtime. By default, this is a subroutine that turns non-exception object errors in components into exceptions. If this parameter is set to a false value, these errors are simply rethrown as-is. <p>Turning exceptions into objects can be expensive, since this will cause the generation of a stack trace for each error. If you are using strings or unblessed references as exceptions in your code, you may want to turn this off as a performance boost.</p> </dd> 
<dt>max_recurse</dt> 
<dd>The maximum recursion depth for the component stack, for the request stack, and for the inheritance stack. An error is signalled if the maximum is exceeded. Default is 32.</dd> 
<dt>out_method</dt> 
<dd>Indicates where to send output. If out_method is a reference to a scalar, output is appended to the scalar. If out_method is a reference to a subroutine, the subroutine is called with each output string. For example, to send output to a file called &quot;mason.out&quot;:  <pre>    my $fh = new IO::File &quot;&gt;mason.out&quot;;
    ...
    out_method =&gt; sub { $fh-&gt;print($_[0]) }
    </pre> <p>By default, out_method prints to standard output. Under Apache, standard output is redirected to &quot;$r-&gt;print&quot;.</p> </dd> 
<dt>plugins</dt> 
<dd>An array of plugins that will be called at various stages of request processing. Please see HTML::Mason::Plugin for details.</dd>
</dl> <h2>ACCESSOR METHODS</h2>
<p>All of the above properties have standard accessor methods of the same name. In general, no arguments retrieves the value, and one argument sets and returns the value. For example:</p>

<pre>    my $max_recurse_level = $m-&gt;max_recurse;
    $m-&gt;autoflush(1);
</pre> <h2>OTHER METHODS</h2>
<dl> 
<dt>abort ([return value])</dt> 
<dd>Ends the current request, finishing the page without returning through components. The optional argument specifies the return value from &quot;Interp::exec&quot;; in a web environment, this ultimately becomes the HTTP status code. <p>&quot;abort&quot; is implemented by throwing an HTML::Mason::Exception::Abort object and can thus be caught by <b>eval()</b>. The &quot;aborted&quot; method is a shortcut for determining whether a caught error was generated by &quot;abort&quot;.</p> <p>If &quot;abort&quot; is called from a component that has a &quot;&lt;%filter&gt;&quot;, than any output generated up to that point is filtered, <i>unless</i> &quot;abort&quot; is called from a &quot;&lt;%shared&gt;&quot; block.</p> </dd> 
<dt>clear_and_abort ([return value])</dt> 
<dd>This method is syntactic sugar for calling clear_buffer() and then abort(). If you are aborting the request because of an error, you will often want to clear the buffer first so that any output generated up to that point is not sent to the client.</dd> 
<dt>aborted ([$err])</dt> 
<dd>Returns true or undef indicating whether the specified $err was generated by &quot;abort&quot;. If no $err was passed, uses $@. <p>In this code, we catch and process fatal errors while letting &quot;abort&quot; exceptions pass through:</p>  <pre>    eval { code_that_may_fail_or_abort() };
    if ($@) {
        die $@ if $m-&gt;aborted;
        # handle fatal errors...
    </pre> <p>$@ can lose its value quickly, so if you are planning to call $m-&gt;aborted more than a few lines after the eval, you should save $@ to a temporary variable.</p> </dd> 
<dt>base_comp</dt> 
<dd>Returns the current base component. <p>Here are the rules that determine base_comp as you move from component to component.</p> </dd>
</dl> <ul> <li>At the beginning of a request, the base component is initialized to the requested component (&quot;$m-&gt;request_comp()&quot;).</li> <li>When you call a regular component via a path, the base component changes to the called component.</li> <li>When you call a component method via a path (/foo/bar:baz), the base component changes to the method's owner.</li> <li>The base component does not change when:</li>
</ul> <ul> <li>a component call is made to a component object</li> <li>a component call is made to SELF:x or PARENT:x or REQUEST:x</li> <li>a component call is made to a subcomponent (&lt;%def&gt;)</li>
</ul>  <p>This may return nothing if the base component is not yet known, for example inside a plugin's start_request_hook() method, where we have created a request but it does not yet know anything about the component being called.</p> <dl> 
<dt>cache</dt> 
<dd>&quot;$m-&gt;cache&quot; returns a new cache object with a namespace specific to this component. The parameters to and return value from &quot;$m-&gt;cache&quot; differ depending on which data_cache_api you are using.</dd>
</dl> <dl> 
<dt>If data_cache_api = 1.1 (default)</dt> 
<dd><i>cache_class</i> specifies the class of cache object to create. It defaults to &quot;FileCache&quot; in most cases, or &quot;MemoryCache&quot; if the interpreter has no data directory, and must be a backend subclass of &quot;Cache::Cache&quot;. The prefix &quot;Cache::&quot; need not be included. See the &quot;Cache::Cache&quot; package for a full list of backend subclasses. <p>Beyond that, <i>cache_options</i> may include any valid options to the <b>new()</b> method of the cache class. e.g. for &quot;FileCache&quot;, valid options include &quot;default_expires_in&quot; and &quot;cache_depth&quot;.</p> <p>See HTML::Mason::Cache::BaseCache for information about the object returned from &quot;$m-&gt;cache&quot;.</p> </dd> 
<dt>If data_cache_api = CHI</dt> 
<dd><i>chi_root_class</i> specifies the factory class that will be called to create cache objects. The default is 'CHI'. <p><i>driver</i> specifies the driver to use, for example &quot;Memory&quot; or &quot;FastMmap&quot;. The default is &quot;File&quot; in most cases, or &quot;Memory&quot; if the interpreter has no data directory.</p> <p>Beyond that, <i>cache_options</i> may include any valid options to the <b>new()</b> method of the driver. e.g. for the &quot;File&quot; driver, valid options include &quot;expires_in&quot; and &quot;depth&quot;.</p> </dd>
</dl> 
<dl> 
<dt>cache_self ([expires_in =&gt; '...'], [key =&gt; '...'], [get_options], [cache_options])</dt> 
<dd>&quot;$m-&gt;cache_self&quot; caches the entire output and return result of a component. <p>&quot;cache_self&quot; either returns undef, or a list containing the return value of the component followed by '1'. You should return immediately upon getting the latter result, as this indicates that you are inside the second invocation of the component.</p> <p>&quot;cache_self&quot; takes any of parameters to &quot;$m-&gt;cache&quot; (e.g. <i>cache_depth</i>), any of the optional parameters to &quot;$cache-&gt;get&quot; (<i>expire_if</i>, <i>busy_lock</i>), and two additional options:</p> </dd>
</dl> <ul> <li><i>expire_in</i> or <i>expires_in</i>: Indicates when the cache expires - it is passed as the third argument to &quot;$cache-&gt;set&quot;. e.g. '10 sec', '5 min', '2 hours'.</li> <li><i>key</i>: An identifier used to uniquely identify the cache results - it is passed as the first argument to &quot;$cache-&gt;get&quot; and &quot;$cache-&gt;set&quot;. The default key is '__mason_cache_self__'.</li>
</ul> <p>To cache the component's output:</p>

<pre>    &lt;%init&gt;
    return if $m-&gt;cache_self(expire_in =&gt; '10 sec'[, key =&gt; 'fookey']);
    ... &lt;rest of init&gt; ...
    &lt;/%init&gt;
</pre>
<p>To cache the component's scalar return value:</p>

<pre>    &lt;%init&gt;
    my ($result, $cached) = $m-&gt;cache_self(expire_in =&gt; '5 min'[, key =&gt; 'fookey']);
    return $result if $cached;
    ... &lt;rest of init&gt; ...
    &lt;/%init&gt;
</pre>
<p>To cache the component's list return value:</p>

<pre>    &lt;%init&gt;
    my (@retval) = $m-&gt;cache_self(expire_in =&gt; '3 hours'[, key =&gt; 'fookey']);
    return @retval if pop @retval;
    ... &lt;rest of init&gt; ...
    &lt;/%init&gt;
</pre>
<p>We call &quot;pop&quot; on @retval to remove the mandatory '1' at the end of the list.</p>
<p>If a component has a &quot;&lt;%filter&gt;&quot; block, then the <i>filtered</i> output is cached.</p>
<p>Note: users upgrading from 1.0x and earlier can continue to use the old &quot;$m-&gt;cache_self&quot; API by setting data_cache_api to '1.0'. This support will be removed at a later date.</p>
<p>See the the DATA CACHING section of the developer's manual section for more details on how to exercise finer control over caching.</p> <dl> 
<dt>caller_args</dt> 
<dd>Returns the arguments passed by the component at the specified stack level. Use a positive argument to count from the current component and a negative argument to count from the component at the bottom of the stack. e.g.  <pre>    $m-&gt;caller_args(0)   # arguments passed to current component
    $m-&gt;caller_args(1)   # arguments passed to component that called us
    $m-&gt;caller_args(-1)  # arguments passed to first component executed
    </pre> <p>When called in scalar context, a hash reference is returned. When called in list context, a list of arguments (which may be assigned to a hash) is returned. Returns undef or an empty list, depending on context, if the specified stack level does not exist.</p> </dd> 
<dt>callers</dt> 
<dd>With no arguments, returns the current component stack as a list of component objects, starting with the current component and ending with the top-level component. With one numeric argument, returns the component object at that index in the list. Use a positive argument to count from the current component and a negative argument to count from the component at the bottom of the stack. e.g.  <pre>    my @comps = $m-&gt;callers   # all components
    $m-&gt;callers(0)            # current component
    $m-&gt;callers(1)            # component that called us
    $m-&gt;callers(-1)           # first component executed
    </pre> <p>Returns undef or an empty list, depending on context, if the specified stack level does not exist.</p> </dd> 
<dt>caller</dt> 
<dd>A synonym for &quot;$m-&gt;callers(1)&quot;, i.e. the component that called the currently executing component.</dd> 
<dt>call_next ([args...])</dt> 
<dd>Calls the next component in the content wrapping chain; usually called from an autohandler. With no arguments, the original arguments are passed to the component. Any arguments specified here serve to augment and override (in case of conflict) the original arguments. Works like &quot;$m-&gt;comp&quot; in terms of return value and scalar/list context. See the autohandlers section of the developer's manual for examples.</dd> 
<dt>call_self (output, return, error, tag)</dt> 
<dd>This method allows a component to call itself so that it can filter both its output and return values. It is fairly advanced; for most purposes the &quot;&lt;%filter&gt;&quot; tag will be sufficient and simpler. <p>&quot;$m-&gt;call_self&quot; takes four arguments, all of them optional.</p> </dd>
</dl> <dl> 
<dt>output - scalar reference that will be populated with the component output.</dt> 
 
<dt>return - scalar reference that will be populated with the component return value.</dt> 
 
<dt>error - scalar reference that will be populated with the error thrown by the component, if any. If this parameter is not defined, then call_self will not catch errors.</dt> 
 
<dt>tag - a name for this call_self invocation; can almost always be omitted.</dt> 

</dl> <p>&quot;$m-&gt;call_self&quot; acts like a fork() in the sense that it will return twice with different values. When it returns 0, you allow control to pass through to the rest of your component. When it returns 1, that means the component has finished and you can examine the output, return value and error. (Don't worry, it doesn't really do a fork! See next section for explanation.)</p>
<p>The following examples would generally appear at the top of a &quot;&lt;%init&gt;&quot; section. Here is a no-op &quot;$m-&gt;call_self&quot; that leaves the output and return value untouched:</p>

<pre>    &lt;%init&gt;
    my ($output, $retval);
    if ($m-&gt;call_self(\$output, \$retval)) {
        $m-&gt;print($output);
        return $retval;
    }
    ...
</pre>
<p>Here is a simple output filter that makes the output all uppercase. Note that we ignore both the original and the final return value.</p>

<pre>    &lt;%init&gt;
    my ($output, $error);
    if ($m-&gt;call_self(\$output, undef)) {
        $m-&gt;print(uc $output);
        return;
    }
    ...
</pre>
<p>Here is a piece of code that traps all errors occurring anywhere in a component or its children, e.g. for the purpose of handling application-specific exceptions. This is difficult to do with a manual &quot;eval&quot; because it would have to span multiple code sections and the main component body.</p>

<pre>    &lt;%init&gt;
    my ($output, undef, $error);
    if ($m-&gt;call_self(\$output, undef, \$error)) {
        if ($error) {
            # check $error and do something with it
        }
        $m-&gt;print($output);
        return;
    }
    ...
</pre> <dl> 
<dt>clear_buffer</dt> 
<dd>Clears the Mason output buffer. Any output sent before this line is discarded. Useful for handling error conditions that can only be detected in the middle of a request. <p>clear_buffer is, of course, thwarted by &quot;flush_buffer&quot;.</p> </dd> 
<dt>comp (comp, args...)</dt> 
<dd>Calls the component designated by <i>comp</i> with the specified option/value pairs. <i>comp</i> may be a component path or a component object. <p>Components work exactly like Perl subroutines in terms of return values and context. A component can return any type of value, which is then returned from the &quot;$m-&gt;comp&quot; call.</p> <p>The &lt;&amp; &amp;&gt; tag provides a convenient shortcut for &quot;$m-&gt;comp&quot;.</p> <p>As of 1.10, component calls can accept an initial hash reference of <i>modifiers</i>. The only currently supported modifier is &quot;store&quot;, which stores the component's output in a scalar reference. For example:</p>  <pre>  my $buf;
  my $return = $m-&gt;comp( { store =&gt; \$buf }, '/some/comp', type =&gt; 'big' );
    </pre> <p>This mostly duplicates the behavior of <i>scomp</i>, but can be useful in rare cases where you need to capture both a component's output and return value.</p> <p>This modifier can be used with the &lt;&amp; &amp;&gt; tag as well, for example:</p>  <pre>  &lt;&amp; { store =&gt; \$buf }, '/some/comp', size =&gt; 'medium' &amp;&gt;
    </pre> </dd> 
<dt>comp_exists (comp_path)</dt> 
<dd>Returns 1 if <i>comp_path</i> is the path of an existing component, 0 otherwise. <i>comp_path</i> may be any path accepted by comp or fetch_comp, including method or subcomponent paths. <p>Depending on implementation, &lt;comp_exists&gt; may try to load the component referred to by the path, and may throw an error if the component contains a syntax error.</p> </dd> 
<dt>content</dt> 
<dd>Evaluates the content (passed between &lt;&amp;| comp &amp;&gt; and &lt;/&amp;&gt; tags) of the current component, and returns the resulting text. <p>Returns undef if there is no content.</p> </dd> 
<dt>has_content</dt> 
<dd>Returns true if the component was called with content (i.e. with &lt;&amp;| comp &amp;&gt; and &lt;/&amp;&gt; tags instead of a single &lt;&amp; comp &amp;&gt; tag). This is generally better than checking the defined'ness of &quot;$m-&gt;content&quot; because it will not try to evaluate the content.</dd> 
<dt>count</dt> 
<dd>Returns the number of this request, which is unique for a given request and interpreter.</dd> 
<dt>current_args</dt> 
<dd>Returns the arguments passed to the current component. When called in scalar context, a hash reference is returned. When called in list context, a list of arguments (which may be assigned to a hash) is returned.</dd> 
<dt>current_comp</dt> 
<dd>Returns the current component object.</dd> 
<dt>decline</dt> 
<dd>Used from a top-level component or dhandler, this method clears the output buffer, aborts the current request and restarts with the next applicable dhandler up the tree. If no dhandler is available, a not-found error occurs. <p>This method bears no relation to the Apache DECLINED status except in name.</p> </dd> 
<dt>declined ([$err])</dt> 
<dd>Returns true or undef indicating whether the specified $err was generated by &quot;decline&quot;. If no $err was passed, uses $@.</dd> 
<dt>depth</dt> 
<dd>Returns the current size of the component stack. The lowest possible value is 1, which indicates we are in the top-level component.</dd> 
<dt>dhandler_arg</dt> 
<dd>If the request has been handled by a dhandler, this method returns the remainder of the URI or &quot;Interp::exec&quot; path when the dhandler directory is removed. Otherwise returns undef. <p>&quot;dhandler_arg&quot; may be called from any component in the request, not just the dhandler.</p> </dd> 
<dt>exec (comp, args...)</dt> 
<dd>Starts the request by executing the top-level component and arguments. This is normally called for you on the main request, but you can use it to execute subrequests. <p>A request can only be executed once; e.g. it is an error to call this recursively on the same request.</p> </dd> 
<dt>fetch_comp (comp_path)</dt> 
<dd>Given a <i>comp_path</i>, returns the corresponding component object or undef if no such component exists.</dd> 
<dt>fetch_next</dt> 
<dd>Returns the next component in the content wrapping chain, or undef if there is no next component. Usually called from an autohandler. See the autohandlers section of the developer's manual for usage and examples.</dd> 
<dt>fetch_next_all</dt> 
<dd>Returns a list of the remaining components in the content wrapping chain. Usually called from an autohandler. See the autohandlers section of the developer's manual for usage and examples.</dd> 
<dt>file (filename)</dt> 
<dd>Returns the contents of <i>filename</i> as a string. If <i>filename</i> is a relative path, Mason prepends the current component directory.</dd> 
<dt>flush_buffer</dt> 
<dd>Flushes the Mason output buffer. Under mod_perl, also sends HTTP headers if they haven't been sent and calls &quot;$r-&gt;rflush&quot; to flush the Apache buffer. Flushing the initial bytes of output can make your servers appear more responsive. <p>Attempts to flush the buffers are ignored within the context of a call to &quot;$m-&gt;scomp&quot; or when output is being stored in a scalar reference, as with the &quot; { store =&gt; \$out } &quot; component call modifier.</p> <p>&quot;&lt;%filter&gt;&quot; blocks will process the output whenever the buffers are flushed. If &quot;autoflush&quot; is on, your data may be filtered in small pieces.</p> </dd> 
<dt>instance</dt> 
<dd>This class method returns the &quot;HTML::Mason::Request&quot; currently in use. If called when no Mason request is active it will return &quot;undef&quot;. <p>If called inside a subrequest, it returns the subrequest object.</p> </dd> 
<dt>interp</dt> 
<dd>Returns the Interp object associated with this request.</dd> 
<dt>make_subrequest (comp =&gt; path, args =&gt; arrayref, other parameters)</dt> 
<dd>This method creates a new Request object which inherits its parent's settable properties, such as autoflush and out_method. These values may be overridden by passing parameters to this method. <p>The &quot;comp&quot; parameter is required, while all other parameters are optional. It may be specified as an absolute path or as a path relative to the current component.</p> <p>See the subrequests section of the developer's manual for more information about subrequests.</p> </dd> 
<dt>log</dt> 
<dd>Returns a &quot;Log::Any&quot; logger with a log category specific to the current component. The category for a component &quot;/foo/bar&quot; would be &quot;HTML::Mason::Component::foo::bar&quot;.</dd> 
<dt>notes (key, value)</dt> 
<dd>The notes() method provides a place to store application data, giving developers a way to share data among multiple components. Any data stored here persists for the duration of the request, i.e. the same lifetime as the Request object. <p>Conceptually, notes() contains a hash of key-value pairs. &quot;notes($key, $value)&quot; stores a new entry in this hash. notes($key) returns a previously stored value. notes() without any arguments returns a reference to the entire hash of key-value pairs.</p> <p>notes() is similar to the mod_perl method &quot;$r-&gt;pnotes()&quot;. The main differences are that this notes() can be used in a non-mod_perl environment, and that its lifetime is tied to the <i>Mason</i> request object, not the <i>Apache</i> request object. In particular, a Mason subrequest has its own notes() structure, but would access the same &quot;$r-&gt;pnotes()&quot; structure.</p> </dd> 
<dt>out (string)</dt> 
<dd>A synonym for &quot;$m-&gt;print&quot;.</dd> 
<dt>print (string)</dt> 
<dd>Print the given <i>string</i>. Rarely needed, since normally all text is just placed in the component body and output implicitly. &quot;$m-&gt;print&quot; is useful if you need to output something in the middle of a Perl block. <p>In 1.1 and on, &quot;print&quot; and &quot;$r-&gt;print&quot; are remapped to &quot;$m-&gt;print&quot;, so they may be used interchangeably. Before 1.1, one should only use &quot;$m-&gt;print&quot;.</p> </dd> 
<dt>request_args</dt> 
<dd>Returns the arguments originally passed to the top level component (see request_comp for definition). When called in scalar context, a hash reference is returned. When called in list context, a list of arguments (which may be assigned to a hash) is returned.</dd> 
<dt>request_comp</dt> 
<dd>Returns the component originally called in the request. Without autohandlers, this is the same as the first component executed. With autohandlers, this is the component at the end of the &quot;$m-&gt;call_next&quot; chain.</dd> 
<dt>request_depth</dt> 
<dd>Returns the current size of the request/subrequest stack. The lowest possible value is 1, which indicates we are in the top-level request. A value of 2 indicates we are inside a subrequest of the top-level request, and so on.</dd> 
<dt>scomp (comp, args...)</dt> 
<dd>Like comp, but returns the component output as a string instead of printing it. (Think sprintf versus printf.) The component's return value is discarded.</dd> 
<dt>subexec (comp, args...)</dt> 
<dd>This method creates a new subrequest with the specified top-level component and arguments, and executes it. This is most often used to perform an &quot;internal redirect&quot; to a new component such that autohandlers and dhandlers take effect.</dd> 
<dt>time</dt> 
<dd>Returns the interpreter's notion of the current time (deprecated).</dd>
</dl> <h2>APACHE-ONLY METHODS</h2>
<p>These additional methods are available when running Mason with mod_perl and the ApacheHandler.</p>
<dl> 
<dt>ah</dt> 
<dd>Returns the ApacheHandler object associated with this request.</dd> 
<dt>apache_req</dt> 
<dd>Returns the Apache request object. This is also available in the global $r.</dd> 
<dt>auto_send_headers</dt> 
<dd>True or false, default is true. Indicates whether Mason should automatically send HTTP headers before sending content back to the client. If you set to false, you should call &quot;$r-&gt;send_http_header&quot; manually. <p>See the sending HTTP headers section of the developer's manual for more details about the automatic header feature.</p> <p>NOTE: This parameter has no effect under mod_perl-2, since calling &quot;$r-&gt;send_http_header&quot; is no longer needed.</p> </dd>
</dl> <h2>CGI-ONLY METHODS</h2>
<p>This additional method is available when running Mason with the CGIHandler module.</p>
<dl> 
<dt>cgi_request</dt> 
<dd>Returns the Apache request emulation object, which is available as $r inside components. <p>See the CGIHandler docs for more details.</p> </dd>
</dl> <h2>APACHE- OR CGI-ONLY METHODS</h2>
<p>This method is available when Mason is running under either the ApacheHandler or CGIHandler modules.</p>
<dl> 
<dt>cgi_object</dt> 
<dd>Returns the CGI object used to parse any CGI parameters submitted to the component, assuming that you have not changed the default value of the ApacheHandler args_method parameter. If you are using the 'mod_perl' args method, then calling this method is a fatal error. See the ApacheHandler and CGIHandler documentation for more details.</dd> 
<dt>redirect ($url, [$status])</dt> 
<dd>Given a url, this generates a proper HTTP redirect for that URL. It uses &quot;$m-&gt;clear_and_abort&quot; to clear out any previous output, and abort the request. By default, the status code used is 302, but this can be overridden by the user. <p>Since this is implemented using &quot;$m-&gt;abort&quot;, it will be trapped by an &quot; eval {} &quot; block. If you are using an &quot; eval {} &quot; block in your code to trap errors, you need to make sure to rethrow these exceptions, like this:</p>  <pre>  eval {
      ...
  };
  die $@ if $m-&gt;aborted;
  # handle other exceptions
    </pre> </dd>
</dl>

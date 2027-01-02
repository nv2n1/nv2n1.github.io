---
title: "HTML::Mason::Plugin(3)"
name: "html-mason-plugin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-plugin/"
description: "HTML::Mason::Plugin – Plugin Base class for Mason"
---

<p>HTML::Mason::Plugin – Plugin Base class for Mason</p> <h2>SYNOPIS</h2>
<pre>   package MasonX::Plugin::Timer;
   use base qw(HTML::Mason::Plugin);
   use Time::HiRes;
   sub start_component_hook {
       my ($self, $context) = @_;
       push @{$self-&gt;{ timers }}, Time::HiRes::time;
   }
   sub end_component_hook {
       my ($self, $context) = @_;
       my $elapsed = Time::HiRes::time - pop @{$self-&gt;{ timers }};
       printf STDERR &quot;Component '%s' took %.1f seconds\n&quot;,
           $context-&gt;comp-&gt;title, $elapsed;
   }
   1;
</pre> <h2>DESCRIPTION</h2>
<p>Use a Mason plugin to have actions occur at the beginning or end of requests or components. Plugins are activated by passing plugins in the interpreter or request object. Each plugin in the list can be specified as a class name (in which case the plugin object is created once for each request) or as an actual object of the plugin class.</p>
<p>If your plugin can be configured, place the configuration in class variables - for example,</p>

<pre>    $MasonX::Plugin::Timer::Units = 'seconds';
</pre>
<p>These can be set either from httpd.conf via PerlSetVar directives, or in perl directly from a handler.pl file.</p> <h2>PLUGIN HOOKS</h2>
<p>A plugin class defines one or more of the following hooks (methods): <i>start_request_hook</i>, <i>end_request_hook</i>, <i>start_component_hook</i>, and <i>end_component_hook</i>.</p>
<p>Every hook receives two arguments: the plugin object itself, and a context object with various methods.</p>
<dl> 
<dt>start_request_hook</dt> 
<dd>&quot;start_request_hook&quot; is called before the Mason request begins execution. Its context has the following read-only methods:  <pre>    request # the current request ($m)
    args    # arguments the request was called with
    </pre> <p>When called in scalar context, <i>args</i> returns a list reference which may be modified to change or add to the arguments passed to the first component. When called in list context, <i>args</i> returns a list (which may be assigned to a hash).</p> <p>Note that subrequests (see HTML::Mason::Request will create a new plugin object and execute this code again; you can skip your code for subrequests by checking &quot;is_subrequest&quot; on <i>request</i>. e.g.</p>  <pre>   sub start_request_hook {
       my ($self, $context) = @_;
       unless ($context-&gt;request-&gt;is_subrequest()) {
           # perform hook action
       }
   }
    </pre> <p>Currently, this hook is called before any information about the requested component is available, so you cannot call methods like base_comp() or request_args() on the Request object.</p> </dd> 
<dt>end_request_hook</dt> 
<dd>&quot;end_request_hook&quot; is called before the Mason request exits. Its context has the following read-only methods:  <pre>    request     # the current request ($m)
    args        # arguments the request was called with
    output      # reference to the contents of the output buffer
    wantarray   # value of wantarray the request was called with
    result      # arrayref of value(s) that the request is about to return
    error       # reference to error, if any, that the request is about to throw
    </pre> <p>When called in scalar context, <i>args</i> returns a list reference; when called in list context, it returns a list (which may be assigned to a hash).</p> <p><i>result</i> always contains an array ref; if <i>wantarray</i> is 0, the return value is the the first element of that array. The plugin may modify <i>output</i> to affect what the request outputs, and <i>result</i> and <i>error</i> to affect what the request returns.</p> </dd> 
<dt>start_component_hook</dt> 
<dd>&quot;start_component_hook&quot; is called before a component begins executing. Its context has the following read-only methods:  <pre>    request     # the current request ($m)
    comp        # the component object
    args        # arrayref of arguments the component was called with
    </pre> <p>The plugin may NOT modify <i>args</i> currently.</p> </dd> 
<dt>end_component_hook</dt> 
<dd>end_component_hook() is called after a component has completed. Its context has the following read-only methods:  <pre>    request     # the current request ($m)
    comp        # the component object
    args        # arrayref of arguments the component was called with
    wantarray   # value of wantarray the component was called with
    result      # arrayref of value(s) that the component is about to return
    error       # reference to error, if any, that the component is about to throw
    </pre> <p><i>result</i> always contains an array ref; if <i>wantarray</i> is 0, the return value is the first element of that array. The plugin may modify both <i>result</i> and <i>error</i> to affect how the request returns.</p> <p>It would be desirable for this hook to have access to the component's output as well as its return value, but this is currently impossible because output from multiple components combine into a single buffer.</p> </dd>
</dl> <h2>WARNINGS</h2>
<p>Do not keep an unweakened reference to a request or component object in your plugin object, or you will create a nasty circular reference.</p>

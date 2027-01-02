---
title: "Web::MREST::Dispatch(3)"
name: "web-mrest-dispatch"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-dispatch/"
description: "App::MREST::Dispatch – Resource handlers"
---

<p>App::MREST::Dispatch – Resource handlers</p> <h2>DESCRIPTION</h2>
<p>Your application should not call any of the routines in this module directly. They are called by Web::MREST::Resource during the course of request processing. What your application can do is provide its own resource handlers.</p>
<p>The resource handlers are called as ordinary functions with a sole argument: the MREST context.</p> <h2>INITIALIZATION/RESOURCE DEFINITIONS</h2>
<p>In this section we provide definitions of all resources handled by this module. These are picked up by Web::MREST::InitRouter.</p>
<p>This resource is the parent of all resources that do not specify a parent in their resource definition. EOH <br/> },</p>

<pre>        # bugreport
        'bugreport' =&gt; 
        {
            parent =&gt; '/',
            handler =&gt; {
                GET =&gt; 'handler_bugreport',
            },
            cli =&gt; 'bugreport',
            description =&gt; 'Display instructions for reporting bugs in Web::MREST',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>Returns a JSON structure containing instructions for reporting bugs. EOH <br/> },</p>

<pre>        # configinfo
        'configinfo' =&gt;
        {
            parent =&gt; '/',
            handler =&gt; {
                GET =&gt; 'handler_configinfo',
            },
            cli =&gt; 'configinfo',
            description =&gt; 'Display information about Web::MREST configuration',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>Returns a list of directories that were scanned for configuration files. EOH <br/> },</p>

<pre>        # docu
        'docu' =&gt; 
        { 
            parent =&gt; '/',
            handler =&gt; 'handler_noop',
            cli =&gt; 'docu',
            description =&gt; 'Access on-line documentation (via POST to appropriate subresource)',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource provides access to on-line documentation through its subresources: 'docu/pod', 'docu/html', and 'docu/text'.</p>
<p>To get documentation on a resource, send a POST reqeuest for one of these subresources, including the resource name in the request entity as a bare JSON string (i.e. in double quotes). EOH <br/> },</p>

<pre>        # docu/pod
        'docu/pod' =&gt; 
        {
            parent =&gt; 'docu',
            handler =&gt; {
                POST =&gt; 'handler_docu', 
            },
            cli =&gt; 'docu pod $RESOURCE',
            description =&gt; 'Display POD documentation of a resource',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource provides access to on-line help documentation in POD format. It expects to find a resource name (e.g. &quot;employee/eid/:eid&quot; including the double-quotes, and without leading or trailing slash) in the request body. It returns a string containing the POD source code of the resource documentation. EOH <br/> },</p>

<pre>        # docu/html
        'docu/html' =&gt; 
        { 
            parent =&gt; 'docu',
            handler =&gt; {
                POST =&gt; 'handler_docu', 
            },
            cli =&gt; 'docu html $RESOURCE',
            description =&gt; 'Display HTML documentation of a resource',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource provides access to on-line help documentation. It expects to find a resource name (e.g. &quot;employee/eid/:eid&quot; including the double-quotes, and without leading or trailing slash) in the request body. It generates HTML from the resource documentation's POD source code. EOH <br/> },</p>

<pre>        # docu/text
        'docu/text' =&gt;
        { 
            parent =&gt; 'docu',
            handler =&gt; {
                POST =&gt; 'handler_docu', 
            },
            cli =&gt; 'docu text $RESOURCE',
            description =&gt; 'Display resource documentation in plain text',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource provides access to on-line help documentation. It expects to find a resource name (e.g. &quot;employee/eid/:eid&quot; including the double-quotes, and without leading or trailing slash) in the request body. It returns a plain text rendering of the POD source of the resource documentation. EOH <br/> },</p>

<pre>        # echo
        'echo' =&gt; 
        {
            parent =&gt; '/',
            handler =&gt; {
                POST =&gt; 'handler_echo', 
            },
            cli =&gt; 'echo [$JSON]',
            description =&gt; 'Echo the request body',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource simply takes whatever content body was sent and echoes it back in the response body. EOH <br/> },</p>

<pre>        # noop
        'noop' =&gt;
        { 
            parent =&gt; '/',
            handler =&gt; 'handler_noop', 
            cli =&gt; 'noop',
            description =&gt; 'A resource that does nothing',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>Regardless of anything, this resource does nothing at all. EOH <br/> },</p>

<pre>        # param/:type/:param
        'param/:type/:param' =&gt; 
        {
            parent =&gt; '/',
            handler =&gt; {
                'GET' =&gt; 'handler_param',
                'PUT' =&gt; 'handler_param',
                'DELETE' =&gt; 'handler_param',
            },
            cli =&gt; {
                'GET' =&gt; 'param $TYPE $PARAM',
                'PUT' =&gt; 'param $TYPE $PARAM $VALUE',
                'DELETE' =&gt; 'param $TYPE $PARAM', 
            },
            description =&gt; {
                'GET' =&gt; 'Display value of a meta/core/site parameter',
                'PUT' =&gt; 'Set value of a parameter (meta only)',
                'DELETE' =&gt; 'Delete a parameter (meta only)',
            },
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>This resource can be used to look up (GET) meta, core, and site parameters, as well as to set (PUT) and delete (DELETE) meta parameters. EOH <br/> validations =&gt; { <br/> 'type' =&gt; qr/^(meta)|(core)|(site)$/, <br/> 'param' =&gt; qr/^[[:alnum:]_][[:alnum:]_-]+$/, <br/> }, <br/> },</p>

<pre>        # test/?:specs
        'test/?:specs' =&gt;
        {
            parent =&gt; '/',
            handler =&gt; 'handler_test',
            cli =&gt; 'test [$SPECS]',
            description =&gt; &quot;Resources for testing resource handling semantics&quot;,
        },
    
        # version
        'version' =&gt;
        { 
            parent =&gt; '/',
            handler =&gt; {
                GET =&gt; 'handler_version', 
            },
            cli =&gt; 'version',
            description =&gt; 'Display application name and version',
            documentation =&gt; &lt;&lt;'EOH',
=pod
</pre>
<p>Shows the software version running on the present instance. The version displayed is taken from the $VERSION package variable of the package specified in the &quot;MREST_APPLICATION_MODULE&quot; site parameter. EOH <br/> },</p>

<pre>    };
</pre> <h2>FUNCTIONS</h2> <h3>init_router</h3>
<p>Initialize (populate) the router. Called from Resource.pm when the first request comes waltzing in.</p> <h3>_first_pass_always_exists</h3>
<p>Boilerplate code for use in handlers of resources that always exist</p> <h3>handler_bugreport</h3>
<p>Handler for the &quot;bugreport&quot; resource.</p> <h3>handler_configinfo</h3>
<p>Handler for the &quot;configinfo&quot; resource.</p> <h3>handler_docu</h3>
<p>The definition of resource $docu_resource lacks a 'documentation' property EOH <br/> # if they want POD, give them POD; if they want HTML, give them HTML, etc. <br/> if ( $resource_name eq 'docu/pod' ) { <br/> $pl-&gt;{'format'} = 'POD'; <br/> $pl-&gt;{'documentation'} = $docs; <br/> } elsif ( $resource_name eq 'docu/html' ) { <br/> $pl-&gt;{'format'} = 'HTML'; <br/> $pl-&gt;{'documentation'} = pod_to_html( $docs ); <br/> } else { <br/> # fall back to plain text <br/> $pl-&gt;{'format'} = 'text'; <br/> $pl-&gt;{'documentation'} = pod_to_text( $docs ); <br/> } <br/> return $CELL-&gt;status_ok( 'MREST_DISPATCH_ONLINE_DOCUMENTATION', payload =&gt; $pl ); }</p> <h3>handler_echo</h3>
<p>Echo request body back in the response</p> <h3>handler_param</h3>
<p>Handler for 'param/:type/:param' resource.</p> <h3>handler_noop</h3>
<p>Generalized handler for resources that don't do anything.</p> <h3>handler_test</h3>
<p>The only purpose of this resource is testing/demonstration of request handling.</p> <h3>handler_version</h3>
<p>Handler for the &quot;version&quot; resource.</p>

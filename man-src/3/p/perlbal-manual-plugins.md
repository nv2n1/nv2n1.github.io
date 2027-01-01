---
title: "Perlbal::Manual::Plugins(3)"
name: "perlbal-manual-plugins"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-plugins/"
description: "Perlbal::Manual::Plugins – Creating and using plugins"
---

<p>Perlbal::Manual::Plugins – Creating and using plugins</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to create and use Perlbal plugins.</p> <h3>How to use a plugin</h3>
<p>Perlbal supports plugins through modules under &quot;Perlbal::Plugin::*&quot; that implement a set of functions described further down this document.</p>
<p>Some of these plugins are shipped with Perlbal itself, while others can be found on CPAN (you can also create your own plugin and have it available only locally).</p>
<p>In order to use a plugin you first have to load it; on your Perlbal's configuration file add something like:</p>

<pre>    Load MyPlugin
</pre>
<p>This loads plugin &quot;Perlbal::Plugin::MyPlugin&quot;.</p>
<p>Each plugin will have its own way of being configured (some don't require any configuration at all), so you'll have to refer to their documentation (or code).</p>
<p>Typically (but not always), a plugin will allow you to set additional parameters to a service; for instance:</p>

<pre>    LOAD MaxContentLength
    CREATE SERVICE example
        SET max_content_length  = 100000
        SET plugins             = MaxContentLength
</pre>
<p>&quot;max_content_length&quot; is a parameter of Perlbal::Plugin::MaxContentLength.</p>
<p>If you're worried that two plugins may have the same parameter, of if you simply want to define those variables all in the same spot and thus will be doing it outside of the plugin's context, you can use the more verbose syntax:</p>

<pre>    SET my_service.my_plugin.my_variable = my_value
</pre>
<p>Notice that some plugins need to be stated service by service; hence, this line:</p>

<pre>        SET plugins             = MaxContentLength
</pre>
<p>The &quot;plugins&quot; parameter (a list of strings separated by commas or spaces) defines which plugins are acceptable for a service.</p>
<p><i>Troubleshooting</i></p>
<p>If you try to load a plugin and receive the following error message:</p>

<pre>    ERROR: Can't locate Perlbal/Plugin/MyPlugin.pm in @INC
</pre>
<p>That means that either the plugin isn't installed or perlbal couldn't find it. (perhaps it is installed in a different version of perl other than the one used to run perlbal?)</p> <h3>How to create a plugin</h3>
<p>A Perlbal plugin consists in a package under the &quot;Perlbal::Plugin&quot; namespace that implements a number of functions: &quot;register&quot;, &quot;unregister&quot;, &quot;load&quot; and &quot;unload&quot;.</p>
<p>These steps and functions (plus some helper functions you can define or use) are described below.</p>
<p>PLEASE KEEP IN MIND: Perlbal is a single-process, asynchronous web server. You must not do things in plugins which will cause it to block, or no other requests can be served at the same time.</p>
<p><i>Creating a package</i></p>
<p>While there are many ways of creating a package, we'd recommend that you use something to do it for you. A good option is Module::Starter.</p>
<p>(note: if you really want to, you can just create a file with your package and use it; by using something like Module::Starter you're making sure that several pitfalls are avoided, lots of basic rules are followed and that your package can easily be made available as a distribution that you can deploy on any machine - or, if you feel so inclined, upload to CPAN - in a simple way)</p>
<p>Let's assume you want to create a plugin that checks requests for a &quot;X-Magic&quot; header and, if present, add an header &quot;X-Color&quot; to the response when serving a file. Let's assume your plugin will be called &quot;Perlbal::Plugin::ColorOfMagic&quot;.</p>
<p>Having installed Module::Starter, here's a command you can run that will create your package for you:</p>

<pre>    $ module-starter --module=Perlbal::Plugin::ColorOfMagic --author=&quot;My name&quot; --email=my@email.address
</pre>
<p>That should create a file tree that you can get better acquainted with by reading Module::Starter's fine documentation. For this example, the file you really need should now reside in &quot;lib/Perlbal/Plugin/ColorOfMagic.pm&quot;.</p>
<p>This file probably starts with something like the following:</p>

<pre>    package Perlbal::Plugin::ColorOfMagic;
    use warnings;
    use strict;
</pre>
<p>You'll have to add a few functions to this file. These are described below.</p>
<p>(note: upon creating this package, some boilerplate documentation will also be present on the file; you should revise it and even remove bits that don't feel right for your plugin)</p>
<p><i>register</i></p>
<p>&quot;register&quot; is called when the plugin is being added to a service. This is where you register your plugin's hooks, if required (see Perlbal::Manual::Hooks for the list of existing hooks and further documentation on how they work).</p>
<p>For the sake of our example (&quot;Perlbal::Plugin::ColorOfMagic&quot;, see above), what we want to do is register a hook that modifies the response headers; that means we want a &quot;modify_response_headers&quot; hook.</p>
<p>Here's what you'd do:</p>

<pre>    sub register {
        my ($class, $service) = @_;
        my $my_hook_code = sub {
            my Perlbal::ClientHTTPBase $cp = shift;
            if ( $cp-&gt;{req_headers}-&gt;header('X-Magic') ) {
                $cp-&gt;{res_headers}-&gt;header( 'X-Color', 'Octarine' );
            }
            return 0;
        };
        $service-&gt;register_hook('ColorOfMagic','modify_response_headers', $my_hook_code);
    }
</pre>
<p>Inside &quot;register&quot;, we're calling &quot;register_hook&quot; to register our &quot;ColorOfMagic&quot; &quot;modify_response_headers&quot; hook. Its code, that will run &quot;when we've set all the headers, and are about to serve a file&quot; (see Perlbal::Manual::Hooks), receives a Perlbal::ClientHTTPBase object (you can see what kind of object your hook will receive on Perlbal::Manual::Hooks). We're checking to see if &quot;X-Magic&quot; is defined on the request and, if so, we're setting header &quot;X-Color&quot; on the response to &quot;Octarine&quot;.</p>
<p>Notice that the hook ends with &quot;return 0&quot;. This is because returning a true value means that you want to cancel the connection to the backend and send the response to the client yourself.</p>
<p><i>unregister</i></p>
<p>&quot;unregister&quot; is called when the plugin is removed from a service. It's a standard good practice to unregister your plugin's hooks here, like so:</p>

<pre>    sub unregister {
        my ($class, $service) = @_;
        $service-&gt;unregister_hooks('ColorOfMagic');
        return 1;
    }
</pre>
<p>You can also use &quot;unregister_hook&quot; to unregister one single hook:</p>

<pre>    $service-&gt;unregister_hook('ColorOfMagic', 'modify_response_headers');
</pre>
<p><i>load</i></p>
<p>&quot;load&quot; is called when your plugin is loaded (or reloaded).</p>
<p>This is where you should perform your plugin's initialization, which can go from setting up some variables to registering a management command (to register commands see the documentation for &quot;manage_command&quot; further down this document).</p>

<pre>    my $color;
    sub load {
        my $class = shift;
        $color = 'Octarine';
        return 1;
    }
</pre>
<p>&quot;load&quot; must always be defined, but if you really don't need it you can have it simply returning a true value:</p>

<pre>    sub load { return 1; }
</pre>
<p><i>unload</i></p>
<p>&quot;unload&quot; is called when your plugin is unloaded. This is where you should perform any clean up tasks.</p>
<p>&quot;unload&quot; must always be defined, but if you really don't need it you can have it simply returning a true value:</p>

<pre>    sub unload { return 1; }
</pre>
<p>Don't forget to call &quot;unregister_global_hook&quot; if you have registered any (see the documentation for &quot;manage_command&quot; further down this document and you'll see what we're talking about).</p>
<p><i>register vs. load</i></p>
<p>&quot;load&quot; is called when the plugin is loaded, while &quot;register&quot; is called whenever the plugin is set for a service.</p>
<p>This means that you should use &quot;load&quot; for anything that is global, such as registering a global hook, and you should use &quot;register&quot; for things that are specific to a service, such as registering service hooks.</p>
<p><i>dumpconfig</i></p>
<p>&quot;dumpconfig&quot; is not required.</p>
<p>When managing Perlbal (see Perlbal::Manual::Management) you can send a &quot;dumpconfig&quot; command that will result in a configuration dump.</p>
<p>Apart from the global configuration, each plugin that implements a &quot;dumpconfig&quot; function will also have that function called.</p>
<p>&quot;dumpconfig&quot; should return an array of messages to be displayed.</p>

<pre>    sub dumpconfig {
        my ($class, $service) = @_;
        my @messages;
        push @messages, &quot;COLOROFMAGIC is $color&quot;;
        return @messages;
    }
</pre>
<p>Again, &quot;dumpconfig&quot; is not required, so implement it only if it makes sense for your plugin.</p>
<p><i>Helper functions</i></p>
<p>add_tunable</p>
<p>Adding a tunable will allow you to set its value within each plugin:</p>

<pre>    LOAD MyPlugin
    CREATE SERVICE my_service
        SET my_new_parameter    = 42
        SET plugins             = MyPlugin
    ENABLE my_service
</pre>
<p>&quot;add_tunable&quot; can be used by plugins that want to add tunables so that the config file can have more options for service settings.</p>

<pre>    sub load {
        Perlbal::Service::add_tunable(
            my_new_parameter =&gt; {
                check_role =&gt; '*',
                check_type =&gt; 'int',
                des =&gt; &quot;description of my new parameter&quot;,
                default =&gt; 0,
            },
        );
        return 1;
    }
</pre>
<p>&quot;check_role&quot; defines for which roles the value can be set (&quot;reverse_proxy&quot;, &quot;web_server&quot;, etc). A value of &quot;*&quot; mean that the value can be set for any role.</p>
<p>The acceptable values for &quot;check_type&quot; are &quot;enum&quot;, &quot;regexp&quot;, &quot;bool&quot;, &quot;int&quot;, &quot;size&quot;, &quot;file&quot;, &quot;file_or_none&quot; and &quot;directory_or_none&quot;. An <b>Unknown check_type</b> error message will be displayed whenever you try to set a value that has an unknown &quot;check_type&quot;.</p>
<p>&quot;check_type&quot; can also contain a code reference that will be used to validate the type.</p>

<pre>    check_type =&gt; sub {
        my $self  = shift;
        my $val   = shift;
        my $emesg = shift;
        ...
    },
</pre>
<p>This code reference should return a true or false value. If returning false, the contents of $emesg (which is passed as a reference to the function) will be used as the error message.</p>
<p>Here's a better explanation of the acceptable values for &quot;check_type&quot;:</p>
<dl> 
<dt>bool</dt> 
<dd>Boolean value. Must be defined and will be checked as a Perl value.</dd> 
<dt>directory_or_none</dt> 
<dd>The value needs to be defined and the content must be an existing directory (validated against perl's <b>-d</b> switch).</dd> 
<dt>enum</dt> 
<dd>An array reference containing the acceptable values:  <pre>    check_type =&gt; [enum =&gt; [&quot;yellow&quot;, &quot;blue&quot;, &quot;green&quot;]],
    </pre> </dd> 
<dt>file</dt> 
<dd>A filename, validated against perl's <b>-f</b> switch.</dd> 
<dt>file_or_none</dt> 
<dd>A filename, validated against perl's <b>-f</b> switch, or the default value.</dd> 
<dt>int</dt> 
<dd>An integer value, validated against &quot;/^\d+$/&quot;.</dd> 
<dt>regexp</dt> 
<dd>Regular expression. <p>The correct form of setting a regexp tunable is by setting it as an array reference containing the type (&quot;regexp&quot;), the regular expression and a message that can explain it:</p>  <pre>    check_type =&gt; [&quot;regexp&quot;, qr/^\d+\.\d+\.\d+\.\d+:\d+$/, &quot;Expecting IP:port of form a.b.c.d:port.&quot;],
    </pre> </dd> 
<dt>size</dt> 
<dd>A size, validated against &quot;/^(\d+)[bkm]$/&quot;.</dd>
</dl>
<p>manage_command</p>
<p>Perlbal catches unknown configuration commands and tries to match them against hooks in the form of &quot;manage_command.*&quot;.</p>
<p>Let's say that you want to set a management command &quot;time&quot; that will allow you to see what time it is on the server.</p>

<pre>    sub load {
        Perlbal::register_global_hook('manage_command.time', sub {
            my $time = localtime time;
            return [ &quot;It is now:&quot;, $time ];
        });
        return 1;
    }
</pre>
<p>If you want to display a text message you should return an array reference; each of the values will be printed with a trailing newline character:</p>

<pre>    time
    It is now:
    Wed Dec  1 19:08:58 2010
</pre>
<p>If you need to parse additional parameters on your hook, you can use &quot;parse&quot; and &quot;args&quot; on the Perlbal::ManageCommand object that your function will receive:</p>

<pre>    my $mc = shift;
    $mc-&gt;parse(qr/^time\s+(today|tomorrow)$/, &quot;usage: TIME [today|tomorrow]&quot;);
    my ($cmd, $choice) = $mc-&gt;args;
</pre>
<p>This would allow you to call your command with an argument that would have to be one of &quot;today&quot; or &quot;tomorrow&quot;.</p>
<p>register_setter</p>
<p>&quot;register_setter&quot; allows you to define parameters that can be set for your plugin, using a syntax such as:</p>

<pre>    SET my_service.my_plugin.my_variable = my_value
</pre>
<p>For instance:</p>

<pre>    SET discworld.colorofmagic.color = 'Orange'
</pre>
<p>Here's how you'd configure a new setter, by using &quot;register_setter&quot; inside &quot;load&quot;:</p>

<pre>    my $color;
    sub load {
        $color = 'Octarine';
        $svc-&gt;register_setter('ColorOfMagic', 'color', sub {
            my ($out, $what, $val) = @_;
            return 0 unless $what &amp;&amp; $val;
            $color = $val;
            $out-&gt;(&quot;OK&quot;) if $out;
            return 1;
        });
        return 1;
    }
</pre>
<p>selector</p>
<p>For plugins that will work with a &quot;selector&quot; service, sometimes you'll want to override the &quot;selector&quot; itself.</p>
<p>You can do this in &quot;register&quot;:</p>

<pre>    sub register {
        my ($class, $svc) = @_;
        $svc-&gt;selector(\&amp;my_selector_function);
</pre>
<p>Don't forget to unregister your function on the way out:</p>

<pre>    sub unregister {
        my ($class, $svc) = @_;
        $svc-&gt;selector(undef);
        return 1;
    }
</pre>
<p>Your &quot;selector&quot; function receives a Perlbal::ClientHTTPBase object.</p>

<pre>    my Perlbal::ClientHTTPBase $cb = shift;
</pre>
<p>Inside your &quot;selector&quot; function you can set which service to forward the request to like this:</p>

<pre>    my $service = Perlbal-&gt;service($service_name);
    $service-&gt;adopt_base_client($cb);
    return 1;
</pre>
<p>See Perlbal::Plugin::Vhosts or Perlbal::Plugin::Vpaths for examples on how to do this.</p> <h3>Known plugins</h3>
<p>The following is a list of known plugins:</p>
<ul> <li>Perlbal::Plugin::AccessControl (Perlbal core) <p>Basic access control based on IPs and Netmasks.</p> </li> <li>Perlbal::Plugin::Addheader <p>Add Headers to Perlbal webserver responses.</p> </li> <li>Perlbal::Plugin::AutoRemoveLeadingDir (Perlbal core) <p>Auto-removal of leading directory path components in the URL.</p> </li> <li>Perlbal::Plugin::BackendHeaders <p>See which backend served the request.</p> </li> <li>Perlbal::Plugin::Cgilike (Perlbal core) <p>Handle Perlbal requests with a Perl subroutine.</p> </li> <li>Perlbal::Plugin::EchoService (Perlbal core) <p>Simple plugin demonstrating how to create an add-on service for Perlbal using the plugin infrastructure.</p> </li> <li>Perlbal::Plugin::ExpandSSL <p>Add a custom header according to the SSL of a service.</p> </li> <li>Perlbal::Plugin::FlvStreaming (Perlbal core) <p>Enable FLV streaming with reverse proxy.</p> </li> <li>Perlbal::Plugin::ForwardedFor <p>Rename the X-Forwarded-For header in Perlbal.</p> </li> <li>Perlbal::Plugin::Highpri (Perlbal core) <p>Makes some requests high priority.</p> </li> <li>Perlbal::Plugin::Include (Perlbal core) <p>Allows multiple, nesting configuration files.</p> </li> <li>Perlbal::Plugin::LazyCDN (Perlbal core) <p>Support for Content Delivery Networks.</p> </li> <li>Perlbal::Plugin::MaxContentLength (Perlbal core) <p>Reject large requests.</p> </li> <li>Perlbal::Plugin::NotModified (Perlbal core) <p>Automatic 304 Not Modified responses when clients send a &quot;If-Modified-Since&quot; header.</p> </li> <li>Perlbal::Plugin::PSGI <p>PSGI web server on Perlbal.</p> </li> <li>Perlbal::Plugin::Palimg (Perlbal core) <p>Plugin that allows Perlbal to serve palette altered images.</p> </li> <li>Perlbal::Plugin::Queues (Perlbal core) <p>Simple queue length header inclusion plugin.</p> </li> <li>Perlbal::Plugin::Redirect (Perlbal core) <p>Plugin to do redirecting in Perlbal land.</p> </li> <li>Perlbal::Plugin::Stats (Perlbal core) <p>Basic Perlbal statistics gatherer.</p> </li> <li>Perlbal::Plugin::StickySessions <p>Session affinity for Perlbal.</p> </li> <li>Perlbal::Plugin::Throttle (Perlbal core) <p>Throttle connections from hosts that connect too frequently.</p> </li> <li>Perlbal::Plugin::TrustHeader <p>Remove untrusted headers.</p> </li> <li>Perlbal::Plugin::UrlGroup <p>Let URL match it in regular expression.</p> </li> <li>Perlbal::Plugin::Vhosts (Perlbal core) <p>Name-based virtual hosts.</p> </li> <li>Perlbal::Plugin::Vpaths (Perlbal core) <p>Select by path (selector role only).</p> </li> <li>Perlbal::Plugin::XFFExtras (Perlbal core) <p>Perlbal plugin that can optionally add an X-Forwarded-Port and/or X-Forwarded-Proto header to reverse proxied requests.</p> </li>
</ul> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Hooks, Perlbal::Manual::Internals.</p>
<p>There are sample configuration files under <i>conf/</i>; some of these are examples on how to use and configure existing plugins: <i>echoservice.conf</i> for Perlbal::Plugin::EchoService, <i>virtual-hosts.conf</i> for Perlbal::Plugin::VHosts, etc.</p>

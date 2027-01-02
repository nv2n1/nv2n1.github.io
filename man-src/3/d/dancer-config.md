---
title: "Dancer::Config(3)"
name: "dancer-config"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-config/"
description: "Dancer::Config – how to configure Dancer to suit your needs"
---

<p>Dancer::Config – how to configure Dancer to suit your needs</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Dancer::Config handles reading and changing the configuration of your Dancer apps. The documentation for this module aims to describe how to change settings, and which settings are available.</p> <h2>SETTINGS</h2>
<p>You can change a setting with the keyword <b>set</b>, like the following:</p>

<pre>    use Dancer;
    # changing default settings
    set port         =&gt; 8080;
    set content_type =&gt; 'text/plain';
    set startup_info =&gt; 0;
</pre>
<p>A better way of defining settings exists: using YAML file. For this to be possible, you have to install the YAML module. If a file named <b>config.yml</b> exists in the application directory it will be loaded as a setting group.</p>
<p>The same is done for the environment file located in the <b>environments</b> directory.</p>
<p>To fetch the available configuration values use the <b>config</b> keyword that returns a reference to a hash:</p>

<pre>    my $port   = config-&gt;{port};
    my $appdir = config-&gt;{appdir};
</pre>
<p>By default, the module YAML will be used to parse the configuration files. If desired, it is possible to use YAML::XS instead by changing the YAML engine configuration in the application code:</p>

<pre>    config-&gt;{engines}{YAML}{module} = 'YAML::XS';
</pre>
<p>See Dancer::Serializer::YAML for more details.</p> <h2>SUPPORTED SETTINGS</h2> <h3>Run mode and listening interface/port</h3>
<p><i>server (string)</i></p>
<p>The IP address that the Dancer app should bind to. Default is 0.0.0.0, i.e. bind to all available interfaces.</p>
<p>Can also be set with environment variable DANCER_SERVER</p>
<p><i>port (int)</i></p>
<p>The port Dancer will listen to.</p>
<p>Default value is 3000. This setting can be changed on the command-line with the <b>--port</b> switch.</p>
<p>Can also be set with environment variable DANCER_PORT</p>
<p><i>daemon (boolean)</i></p>
<p>If set to true, runs the standalone webserver in the background. This setting can be changed on the command-line with the <b>--daemon</b> flag.</p>
<p>Can also be enabled by setting environment variable DANCER_DAEMON to a true value.</p>
<p><i>behind_proxy (boolean)</i></p>
<p>If set to true, Dancer will look to &quot;X-Forwarded-Protocol&quot; and &quot;X-Forwarded-host&quot; when constructing URLs (for example, when using &quot;redirect&quot;. This is useful if your application is behind a proxy.</p>
<p>It will also cause Dancer::Request-&gt;address to return what Dancer::Request-&gt;forwarded_for_address would return, namely the content of the `HTTP_X_FORWARDED_FOR` env var/header, so that requests will appear to have come from the end user's IP and not the proxy's.</p>
<p>Because of the above, you should *not* turn this on if your app isn't behind a proxy which will pass this information on appropriately, otherwise a malicious user could supply false information.</p> <h3>Content type / character set</h3>
<p><i>content_type (string)</i></p>
<p>The default content type of outgoing content. Default value is 'text/html'.</p>
<p>Can also be set with environment variable DANCER_CONTENT_TYPE</p>
<p><i>charset (string)</i></p>
<p>This setting has multiple effects:</p>
<ul> <li>It sets the default charset of outgoing content. &quot;charset=&quot; item will be added to Content-Type response header.</li> <li>It makes Unicode bodies in HTTP responses of &quot;text/*&quot; types to be encoded to this charset.</li> <li>It also indicates to Dancer in which charset the static files and templates are encoded.</li> <li>If you're using Dancer::Plugin::Database, UTF-8 support will automatically be enabled for your database - see &quot;AUTOMATIC UTF-8 SUPPORT&quot; in Dancer::Plugin::Database</li>
</ul>
<p>Default value is empty which means don't do anything. HTTP responses without charset will be interpreted as ISO-8859-1 by most clients.</p>
<p>You can cancel any charset processing by specifying your own charset in Content-Type header or by ensuring that response body leaves your handler without Unicode flag set (by encoding it into some 8bit charset, for example).</p>
<p>Also, since automatically serialized JSON responses have &quot;application/json&quot; Content-Type, you should always encode them by hand.</p>
<p>Can also be set with environment variable DANCER_CHARSET</p>
<p><i>default_mime_type (string)</i></p>
<p>Dancer's Dancer::MIME module uses &quot;application/data&quot; as a default mime type. This setting lets the user change it. For example, if you have a lot of files being served in the <b>public</b> folder that do not have an extension, and are text files, set the &quot;default_mime_type&quot; to &quot;text/plain&quot;.</p> <h3>File / directory locations</h3>
<p><i>environment (string)</i></p>
<p>This is the name of the environment that should be used. Standard Dancer applications have an &quot;environments&quot; folder with specific configuration files for different environments (usually development and production environments). They specify different kinds of error reporting, deployment details, etc. These files are read after the generic &quot;config.yml&quot; configuration file.</p>
<p>The running environment can be set with:</p>

<pre>   set environment =&gt; &quot;production&quot;;
</pre>
<p>Note that this variable is also used as a default value if other values are not defined.</p>
<p>Can also be set with environment variable DANCER_ENVIRONMENT</p>
<p><i>appdir (directory)</i></p>
<p>This is the path where your application will live. It's where Dancer will look by default for your config files, templates and static content.</p>
<p>It is typically set by &quot;use Dancer&quot; to use the same directory as your script.</p>
<p>Can also be set with environment variable DANCER_APPDIR</p>
<p><i>public (directory)</i></p>
<p>This is the directory, where static files are stored. Any existing file in that directory will be served as a static file, before matching any route.</p>
<p>By default it points to $appdir/public.</p>
<p><i>views (directory)</i></p>
<p>This is the directory where your templates and layouts live. It's the &quot;view&quot; part of MVC (model, view, controller).</p>
<p>This defaults to $appdir/views.</p> <h3>Templating &amp; layouts</h3>
<p><i>template</i></p>
<p>Allows you to configure which template engine should be used. For instance, to use Template Toolkit, add the following to &quot;config.yml&quot;:</p>

<pre>    template: template_toolkit
</pre>
<p><i>layout (string)</i></p>
<p>The name of the layout to use when rendering view. Dancer will look for a matching template in the directory $views/layouts.</p>
<p>Your can override the default layout using the third argument of the &quot;template&quot; keyword. Check &quot;Dancer&quot; manpage for details.</p> <h3>Logging, debugging and error handling</h3>
<p><i>strict_config (boolean, default: false)</i></p>
<p>If true, &quot;config&quot; will return an object instead of a hash reference. See Dancer::Config::Object for more information.</p>
<p><i>global_warnings (boolean, default: false)</i></p>
<p>If true, &quot;use warnings&quot; will be in effect for all modules and scripts loaded by your Dancer application. Default is false.</p>
<p>Can also be enabled by setting the environment variable DANCER_WARNINGS to a true value.</p>
<p><i>startup_info (boolean)</i></p>
<p>If set to true (the default), prints a banner at server startup with information such as versions and the environment (or &quot;dancefloor&quot;).</p>
<p>Can also be disabled by setting the environment variable DANCER_NO_STARTUP_INFO to a true value.</p>
<p><i>warnings (boolean)</i></p>
<p>If set to true, tells Dancer to consider all warnings as blocking errors. Default is false.</p>
<p><i>traces (boolean)</i></p>
<p>If set to true, Dancer will display full stack traces when a warning or a die occurs. (Internally sets Carp::Verbose). Default is false.</p>
<p>Can also be enabled by setting environment variable DANCER_TRACES to a true value.</p>
<p><i>require_environment (boolean)</i></p>
<p>If set to true, Dancer will fail during startup if your environment file is missing or can't be read. This is especially useful in production when you have things like memcached settings that need to be set per-environment. Defaults to false.</p>
<p><i>server_tokens (boolean)</i></p>
<p>If set to true (the default), Dancer will add an &quot;X-Powered-By&quot; header and also append the Dancer version to the &quot;Server&quot; header.</p>
<p>Can also be disabled by setting the environment variable DANCER_NO_SERVER_TOKENS to a true value.</p>
<p><i>log_path (string)</i></p>
<p>Folder where the ``file &quot;logger&quot;'' saves log files.</p>
<p><i>log_file (string)</i></p>
<p>Name of the file to create when ``file &quot;logger&quot;'' is active. It defaults to the &quot;environment&quot; setting contents.</p>
<p><i>logger (enum)</i></p>
<p>Select which logger to use. For example, to write to log files in &quot;log_path&quot;:</p>

<pre>    logger: file
</pre>
<p>Or to direct log messages to the console from which you started your Dancer app in standalone mode,</p>

<pre>    logger: console
</pre>
<p>Various other logger backends are available on CPAN, including Dancer::Logger::Syslog, Dancer::Logger::Log4perl, Dancer::Logger::PSGI (which can, with the aid of Plack middlewares, send log messages to a browser's console window) and others.</p>
<p>Can also be set with environment variable DANCER_LOGGER</p>
<p><i>log (enum)</i></p>
<p>Tells which log messages should be actually logged. Possible values are <b>core</b>, <b>debug</b>, <b>warning</b> or <b>error</b>.</p>
<dl> 
<dt><b>core</b> : all messages are logged, including some from Dancer itself</dt> 
 
<dt><b>debug</b> : all messages are logged</dt> 
 
<dt><b>info</b> : only info, warning and error messages are logged</dt> 
 
<dt><b>warning</b> : only warning and error messages are logged</dt> 
 
<dt><b>error</b> : only error messages are logged</dt> 

</dl>
<p>During development, you'll probably want to use &quot;debug&quot; to see your own debug messages, and &quot;core&quot; if you need to see what Dancer is doing. In production, you'll likely want &quot;error&quot; or &quot;warning&quot; only, for less-chatty logs.</p>
<p><i>show_errors (boolean)</i></p>
<p>If set to true, Dancer will render a detailed debug screen whenever an error is caught. If set to false, Dancer will render the default error page, using $public/$error_code.html if it exists or the template specified by the &quot;error_template&quot; setting.</p>
<p>The error screen attempts to sanitise sensitive looking information (passwords / card numbers in the request, etc) but you still should not have show_errors enabled whilst in production, as there is still a risk of divulging details.</p>
<p><i>error_template (template path)</i></p>
<p>This setting lets you specify a template to be used in case of runtime error. At the present moment the template can use three variables:</p>
<dl> 
<dt><b>title</b></dt> 
<dd>The error title.</dd> 
<dt><b>message</b></dt> 
<dd>The error message.</dd> 
<dt><b>code</b></dt> 
<dd>The code throwing that error.</dd>
</dl> <h3>Session engine</h3>
<p><i>session (enum)</i></p>
<p>This setting lets you enable a session engine for your web application. By default sessions are disabled in Dancer. You must choose a session engine to use them.</p>
<p>See Dancer::Session for supported engines and their respective configuration.</p>
<p><i>session_expires</i></p>
<p>The session expiry time in seconds, or as e.g. &quot;2 hours&quot; (see &quot;expires&quot; in Dancer::Cookie. By default there is no specific expiry time.</p>
<p><i>session_name</i></p>
<p>The name of the cookie to store the session ID in. Defaults to &quot;dancer.session&quot;. This can be overridden by certain session engines.</p>
<p><i>session_secure</i></p>
<p>The user's session ID is stored in a cookie. If the &quot;session_secure&quot; setting is set to a true value, the cookie will be marked as secure, meaning it should only be sent over HTTPS connections.</p>
<p><i>session_is_http_only</i></p>
<p>This setting defaults to 1 and instructs the session cookie to be created with the &quot;HttpOnly&quot; option active, meaning that JavaScript will not be able to access its value.</p>
<p><i>session_domain</i></p>
<p>Allows you to set the domain property on the cookie, which will override the default. This is useful for setting the session cookie's domain to something like &quot;.domain.com&quot; so that the same cookie will be applicable and usable across subdomains of a base domain.</p>
<p><i>session_same_site</i></p>
<p>If set, session cookies will have the SameSite attribute set to the specified value to control cross-site request cookie handling. If set, the value must be one of the values described in RFC6265bis - 'Strict', 'Lax' or 'None'.</p>
<dl> 
<dt>&quot;Strict&quot; - Cookies will only be sent in a first-party context and not be sent along with requests initiated by third party websites.</dt> 
 
<dt>&quot;Lax&quot; - Cookies are allowed to be sent with top-level navigations and will be sent along with GET request initiated by third party website. This is the default value in modern browsers.</dt> 
 
<dt>&quot;None&quot; - Cookies will be sent in all contexts, i.e sending cross-origin is allowed.</dt> 

</dl> <h3>auto_page (boolean)</h3>
<p>For simple pages where you're not doing anything dynamic, but still want to use the template engine to provide headers etc, you can use the auto_page feature to avoid the need to create a route for each page.</p>
<p>With &quot;auto_page&quot; enabled, if the requested path does not match any specific route, Dancer will check in the views directory for a matching template, and use it to satisfy the request if found.</p>
<p>Simply enable auto_page in your config:</p>

<pre>    auto_page: 1
</pre>
<p>Then, if you request &quot;/foo/bar&quot;, Dancer will look in the views dir for &quot;/foo/bar.tt&quot;.</p>
<p>Dancer will honor your &quot;before_template_render&quot; code, and all default variables. They will be accessible and interpolated on automaticly-served pages.</p>
<p>The pages served this way will have &quot;Content-Type&quot; set to &quot;text/html&quot;, so don't use the feature for anything else.</p> <h3>Route caching</h3>
<p><i>route_cache (boolean)</i></p>
<p>If true, enables route caching (for quicker route resolution on larger apps - not caching of responses). See Dancer::Route::Cache for details. Default is false.</p>
<p><i>route_cache_size_limit (bytes)</i></p>
<p>Maximum size of route cache (e.g. 1024, 2M). Defaults to 10M (10MB) - see Dancer::Route::Cache</p>
<p><i>route_cache_path_limit (number)</i></p>
<p>Maximum number of routes to cache. Defaults to 600 - see Dancer::Route::Cache</p> <h3>DANCER_CONFDIR and DANCER_ENVDIR</h3>
<p>It's possible to set the configuration directory and environment directory using these two environment variables. Setting `DANCER_CONFDIR` will have the same effect as doing</p>

<pre>    set confdir =&gt; '/path/to/confdir'
</pre>
<p>and setting `DANCER_ENVDIR` will be similar to:</p>

<pre>    set envdir =&gt; '/path/to/environments'
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<p>Some settings can be provided via environment variables at runtime, as detailed above; a full list of environment variables you can use follows.</p>
<p>DANCER_APPDIR</p>
<p>DANCER_APPHANDLER a Dancer::Handler::* by default Dancer::Handler::Standalone</p>
<p>DANCER_AUTO_RELOAD</p>
<p>DANCER_CHARSET</p>
<p>DANCER_CONFDIR</p>
<p>DANCER_CONTENT_TYPE</p>
<p>DANCER_DAEMON</p>
<p>DANCER_ENVDIR</p>
<p>DANCER_ENVIRONMENT</p>
<p>DANCER_NO_SERVER_TOKENS</p>
<p>DANCER_NO_STARTUP_INFO</p>
<p>DANCER_LOGGER</p>
<p>DANCER_PORT</p>
<p>DANCER_SERVER</p>
<p>DANCER_TRACES</p>
<p>DANCER_WARNINGS</p> <h2>AUTHOR</h2>
<p>This module has been written by Alexis Sukrieh &lt;sukria@cpan.org&gt; and others, see the AUTHORS file that comes with this distribution for details.</p> <h2>LICENSE</h2>
<p>This module is free software and is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Dancer</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Dancer2::Manual::Config(3)"
name: "dancer2-manual-config"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-config/"
description: "Dancer2::Config – Dancer2 Configuration Reference"
---

<p>Dancer2::Config – Dancer2 Configuration Reference</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>The Dancer2 default configuration system (as implemented by Dancer2::ConfigReader::Config::Any) handles reading and changing the configuration of your Dancer2 apps. This document describes how to manipulate Dancer2's configuration settings (through code or by file), and to document the various settings that are available in Dancer2.</p> <h2>MANIPULATING SETTINGS VIA CODE</h2>
<p>You can change a setting with the keyword &quot;set&quot;:</p>

<pre>    use Dancer2;
    # changing default settings
    set port         =&gt; 8080;
    set content_type =&gt; 'text/plain';
    set startup_info =&gt; 0;
</pre> <h2>MANIPULATING SETTINGS VIA CONFIGURATION FILES</h2>
<p>There's nothing wrong with using &quot;set&quot; to configure your application. In fact you might have some great reasons for doing so. For greater flexibility, ease of deployment, etc., you should also consider extracting those settings into a configuration file.</p> <h3>Configuration file path and file names</h3>
<p>Dancer2 will first look for the file <i>config.EXT</i> (where <i>EXT</i> is the type of configuration file you are using; e.g. <i>ini</i> or <i>json</i> or <i>yml</i>) in the root directory of your application. This is considered your global Dancer2 config file. If you do not care to have separate settings for production and development environments (<b>not</b> a recommended practice!), then this file is all you need.</p>
<p>Next, Dancer2 will look for a file called <i>config_local.EXT</i>. This file is typically useful for deployment-specific configuration that should not be checked into source control. For instance, database credentials could be stored in this file. Any settings in this file are merged into the existing configuration such that those with the same name in your local configuration file will take precedence over those settings in the global file.</p>
<p>Next, Dancer2 will look in the <i>environments</i> directory for a configuration file specific to the platform you are deploying to (<i>production.EXT</i> or <i>development.EXT</i>, for example). Again, the configuration from the environment is merged with the existing configuration with the deployment config taking precedence.</p>
<p>Finally, Dancer2 will look in the <i>environments</i> directory for a local configuration for the specific platform you are deploying to (e.g. <i>production_local.EXT</i> or <i>development_local.EXT</i>) The configuration in this file is merged as before.</p>
<p>Much like <i>config_local.EXT</i>, this file would be useful for environment- specific configuration that would not be checked into source control. For instance, when developing an application that talks to multiple services, each developer could have their own URLs to those services stored within their <i>environments/development_local.yaml</i> file.</p>
<p>Note, if there is no <i>config.EXT</i>, Dancer2 will not look for a <i>config_local.EXT</i>. The same is true for the local environment configuration.</p> <h3>Supported configuration file formats</h3>
<p>Dancer2 supports any configuration file format that is supported by Config::Any. At the time of this writing, that includes YAML (.yml and .yaml), JSON (.jsn and .json), INI (.ini), Apache-style configurations (.cnf and .conf), XML (.xml), and Perl-style hashes (.pl and .perl).</p>
<p>Dancer2 iterates over these file extensions in the order provided by Config::Any and loads any config files that it finds with later configuration information overriding earlier config information. To restrict which file extension Dancer2 looks for, you may set the &quot;DANCER_CONFIG_EXT&quot; envinroment variable to a specific extension and Dancer2 will only look for config files with that extension.</p>
<p>Make sure you pick the appropriate extension for your configuration file name, as Dancer2 guesses the type of format based on the file extension.</p> <h3>Sample configuration files</h3>
<p>Note: Not all possibilities are covered here, only the most common options.</p>
<p>If you prefer YAML, a sample YAML based config file might look like this:</p>

<pre>    appname: &quot;Hello&quot;
    charset: &quot;UTF-8&quot;
    auto_page: 1
    session: &quot;YAML&quot;
    serializer: &quot;JSON&quot;
    plugins:
      DBIC:
        default:
          dsn: dbi:SQLite:db/mydata.db
          schema_class: Hello::Schema
</pre>
<p>If JSON is more your thing, your file might look more like this:</p>

<pre>    {
        &quot;appname&quot;: &quot;Hello&quot;,
        &quot;charset&quot;: &quot;UTF-8&quot;,
        &quot;auto_page&quot;: &quot;1&quot;,
        &quot;session&quot;: &quot;YAML&quot;,
        &quot;serializer&quot;: &quot;JSON&quot;,
        &quot;plugins&quot;: {
            &quot;DBIC&quot;: {
                &quot;default&quot;: {
                    &quot;dsn&quot;: &quot;dbi:SQLite:db/mydata.db&quot;,
                    &quot;schema_class&quot;: &quot;Hello::Schema&quot;
                }
            }
        }
    }
</pre>
<p>If you like Apache configuration files, try something similar to:</p>

<pre>        appname = Hello
        charset = UTF-8
        auto_page = 1
        session = YAML
        serializer = JSON
        &lt;plugins&gt;
            &lt;DBIC&gt;
                &lt;default&gt;
                    dsn = dbi =SQLite =db/mydata.db
                    schema_class = Hello = =Schema
                &lt;/default&gt;
            &lt;/DBIC&gt;
        &lt;/plugins&gt;
</pre>
<p>INI-style files are deliberately simplistic and not recommended for use in your Dancer2 applications.</p> <h2>USING ALTERNATE CONFIG READERS</h2>
<p>Dancer2 allows you to use your own configuration system too. See the Dancer2::ConfigReader documentation for more information.</p> <h3>Bootstrapping other config readers</h3>
<p>You can use the default Dancer2 configuration reader to load additional configuration/configuration readers:</p>

<pre>    additional_config_readers:
        - Dancer2::ConfigReader::SQLite:
            path: /path/to/sqlite.db
            table: config
</pre>
<p>See the Dancer2::ConfigReader documentation for more information and examples.</p> <h2>SUPPORTED SETTINGS</h2> <h3>Run mode and listening interface/port</h3>
<p><i>host (string)</i></p>
<p>The IP address that the Dancer2 app should bind to. Default is 0.0.0.0, i.e. bind to all available interfaces.</p>
<p><i>port (int)</i></p>
<p>The port Dancer2 will listen to.</p>
<p>Default value is 3000. This setting can be changed on the command-line with the <b>--port</b> switch.</p>
<p><i>behind_proxy (boolean)</i></p>
<p>If set to true, Dancer2 will look to &quot;X-Forwarded-Protocol&quot; and &quot;X-Forwarded-host&quot; when constructing URLs (for example, when using &quot;redirect&quot; or &quot;host&quot;). This is useful if your application is behind a proxy.</p>
<p><b>Note</b>: If either of these are missing, the values of the proxy server will be used instead. For example, if the client sends a HTTP/1.0 request to a proxy that is hosted locally, then &quot;host&quot; will return the value &quot;localhost&quot;. In a similar vein, if the client makes a secure connection to the proxy, but the proxy does not pass &quot;X-Forwarded-Protocol&quot;, then &quot;base&quot; will return &quot;http://...&quot;. For these reasons, it is recommended that the values are hard-configured in the proxy if possible. For Apache this would be:</p>

<pre>    RequestHeader set X_FORWARDED_PROTO &quot;https&quot;
    RequestHeader set X_FORWARDED_HOST &quot;www.example.com&quot;
</pre>
<p><i>no_default_middleware (boolean)</i></p>
<p>If set to true, your Dancer2 application will <b>NOT</b> be wrapped with the default PSGI middleware. The default middleware wrappers are:</p>
<ul> <li>Plack::Middleware::FixMissingBodyInRedirect</li> <li>Plack::Middleware::Head</li>
</ul>
<p><i>additional_config_readers</i></p>
<p>Dancer2::ConfigReader instances to bootstrap the application's configuration. See the ConfigReader's POD for more information.</p> <h3>Content type / character set</h3>
<p><i>content_type (string)</i></p>
<p>The default content type of outgoing content. Default value is 'text/html'.</p>
<p><i>charset (string)</i></p>
<p>This setting has multiple effects:</p>
<ul> <li>It sets the default charset of outgoing content. &quot;charset=&quot; item will be added to Content-Type response header.</li> <li>It makes Unicode bodies in HTTP responses of &quot;text/*&quot; types to be encoded to this charset.</li> <li>It also indicates to Dancer2 in which charset the static files and templates are encoded.</li> <li>If you're using Dancer2::Plugin::Database, UTF-8 support will automatically be enabled for your database - see &quot;AUTOMATIC UTF-8 SUPPORT&quot; in Dancer2::Plugin::Database</li>
</ul>
<p>Default value is &quot;UTF-8&quot;. HTTP responses without charset will be interpreted as ISO-8859-1 by most clients.</p>
<p>If &quot;charset&quot; is empty, Dancer2 will not encode response bodies. Handlers should return already-encoded byte strings.</p>
<p>You can cancel any charset processing by specifying your own charset in Content-Type header or by ensuring that response body leaves your handler without Unicode flag set (by encoding it into some 8bit charset, for example).</p>
<p>Serialized JSON responses are UTF-8 encoded by the JSON serializer. Pass character strings to the serializer so it can do the encoding once.</p>
<p><i>strict_utf8 (boolean)</i></p>
<p>Controls how invalid UTF-8 bytes are handled at decoding boundaries (request path/parameters) and in JSON serialization.</p>
<ul> <li>If false (default), invalid UTF-8 is left as bytes and a warning is emitted.</li> <li>If true, invalid UTF-8 causes an immediate error.</li>
</ul>
<p><i>default_mime_type (string)</i></p>
<p>Dancer2's Dancer2::Core::MIME module uses &quot;application/data&quot; as a default mime type. This setting lets the user change it. For example, if you have a lot of files being served in the <b>public</b> folder that do not have an extension, and are text files, set the &quot;default_mime_type&quot; to &quot;text/plain&quot;.</p> <h3>Serializing responses</h3>
<p><i>serializer (string)</i></p>
<p>When writing a webservice, data serialization/deserialization is a common issue to deal with. Dancer2 can automatically handle that for you, via a serializer.</p>
<p><i>Available serializer engines</i></p>
<p>The following serializers are available, be aware they dynamically depend on Perl modules you may not have on your system.</p>
<ul> <li><b>JSON</b> <p>Requires JSON.</p> </li> <li><b>YAML</b> <p>Requires YAML,</p> </li> <li><b>XML</b> <p>Requires XML::Simple.</p> </li> <li><b>Mutable</b> <p>Will try to find the appropriate serializer using the <b>Content-Type</b> and <b>Accept-type</b> header of the request.</p> </li>
</ul> <h3>Serializer engine</h3>
<p>The serializer can be configured in a separate &quot;engines&quot; section, like so:</p>

<pre>   serializer: &quot;JSON&quot;
   engines:
     serializer:
       JSON:
         pretty: 1
</pre>
<p>See documentation for a particular serializer for supported options.</p> <h3>File / directory locations</h3>
<p><i>environment (string)</i></p>
<p>This is the name of the environment that should be used. Standard Dancer2 applications have a &quot;environments&quot; folder with specific configuration files for different environments (usually development and production environments). They specify different kind of error reporting, deployment details, etc. These files are read after the generic &quot;config.yml&quot; configuration file.</p>
<p><i>appdir (directory)</i></p>
<p>This is the path where your application will live. It's where Dancer2 will look by default for your config files, templates and static content.</p>
<p>It is typically set by &quot;use Dancer2&quot; to use the same directory as your script.</p>
<p><i>public_dir (directory)</i></p>
<p>This is the directory, where static files are stored. Any existing file in that directory will be served as a static file, before matching any route.</p>
<p>See also <b>static_handler</b>.</p>
<p>Default: <b>&quot;$appdir/public&quot;</b><b></b>.</p>
<p><i>static_handler (boolean)</i></p>
<p>This setting have to be declared and set to true if you modify standard &quot;public_dir&quot; location.</p>
<p>Default: true if $ENV{DANCER_PUBLIC} is set or &quot;public_dir&quot; is set to <b>&quot;$appdir/public&quot;</b><b></b>.</p>
<p><i>views (directory)</i></p>
<p>This is the directory where your templates and layouts live. It's the &quot;view&quot; part of MVC (model, view, controller).</p>
<p>Default: <b>&quot;$appdir/views&quot;</b><b></b>.</p>
<p>&quot;views&quot; can only be set once, preferably via config. Once the template engine is initialized, changing the views setting has no effect.</p> <h3>Templating &amp; layouts</h3>
<p><i>template</i></p>
<p>Allows you to configure which template engine should be used. For instance, to use Template Toolkit, add the following to &quot;config.yml&quot;:</p>

<pre>    template: template_toolkit
</pre>
<p><i>layout (string)</i></p>
<p>The name of the layout to use when rendering view. Dancer2 will look for a matching template in the directory &quot;$views/layouts&quot;.</p>
<p>Your can override the default layout using the third argument of the &quot;template&quot; keyword. Check &quot;Dancer2&quot; manpage for details.</p>
<p><i>layout_dir (string)</i></p>
<p>A relative path where the layouts reside inside the &quot;views&quot; directory.</p>

<pre>    layout_dir: actual_layouts
</pre>
<p>Default: <b>layouts</b>.</p> <h3>Logging, debugging and error handling</h3>
<p><i>startup_info (boolean)</i></p>
<p>If set to true, prints a banner at the server start with information such as versions and the environment (or &quot;dancefloor&quot;).</p>
<p>Conforms to the environment variable &quot;DANCER_STARTUP_INFO&quot;.</p>
<p><i>traces (boolean)</i></p>
<p>If set to true, Dancer2 will display full stack traces when a warning or a die occurs. (Internally sets Carp::Verbose). Default to false.</p>
<p><i>strict_config (boolean)</i></p>
<p>If set to true, Dancer2 will warn about unknown configuration keys at the top level and about unknown keys in built-in engine sections where the options are known. Set this to false if you intentionally store application-specific settings at the top level or use custom engines with additional configuration keys.</p>
<p><i>strict_config_allow (array)</i></p>
<p>List of top-level configuration keys that should be ignored by strict config warnings. This allows you to keep &quot;strict_config&quot; enabled while permitting application-specific keys.</p>

<pre>    strict_config: 1
    strict_config_allow:
      - my_custom_key
      - feature_flags
</pre>
<p><i>no_server_tokens (boolean)</i></p>
<p>If set to true, Dancer2 will <b>not</b> add an &quot;X-Powered-By&quot; header, and it will avoid setting the &quot;Server&quot; header when using Dancer2's standalone server.</p>
<p>Default to <b>false</b>.</p>
<p>You can also use the environment variable &quot;DANCER_NO_SERVER_TOKENS&quot;.</p>
<p><i>logger (enum)</i></p>
<p>Select which logger to use. For example, to write to log files with Dancer2::Logger::File:</p>

<pre>    logger: File
</pre>
<p>Or to direct log messages to the console from which you started your Dancer2 app with Dancer2::Logger::Console:</p>

<pre>    logger: Console
</pre>
<p>Loggers are configured with a corresponding &quot;Logger engine&quot; section, as shown below.</p>
<p><i>session (enum)</i></p>
<p>This setting lets you enable a session engine for your web application. By default, sessions are disabled in Dancer2, you must choose a session engine to use them.</p>
<p>Sessions are configured with a corresponding &quot;Session engine&quot; section, as shown below.</p>
<p><i>show_errors (boolean)</i></p>
<p>Deprecated configuration.</p>
<p>Use &quot;show_stacktrace&quot; described below instead.</p>
<p><i>show_stacktrace (boolean)</i></p>
<p>If set to true, Dancer2 will render a detailed debug screen whenever an error is caught. If set to false, Dancer2 will render the default error page, using &quot;$public/$error_code.html&quot; if it exists, &quot;$views/$error_code.tt&quot; or the template specified by the &quot;error_template&quot; setting.</p>
<p>The error screen attempts to sanitise sensitive looking information (passwords / card numbers in the request, etc) but you still should not have show_stacktrace enabled whilst in production, as there is still a risk of divulging details.</p>
<p><i>error_template (template path)</i></p>
<p>This setting lets you specify a template to be used in case of runtime error. At the present moment the template (as well as &quot;$views/$error_code.tt&quot; templates) can use four variables:</p>
<dl> 
<dt><b>title</b></dt> 
<dd>The error title.</dd> 
<dt><b>content</b></dt> 
<dd>The error specific content (if any).</dd> 
<dt><b>status</b></dt> 
<dd>The HTTP status code throwing that error.</dd> 
<dt><b>exception</b></dt> 
<dd>The stringified exception (e.g. $@) if any.</dd>
</dl>
<p>Keep in mind that 'content' and 'exception' can vary depending on the problem.</p>
<p>For example:</p>
<p>A 404 has an empty 'exception' and 'content' contains the URI that was not found. Unless you do the 404 yourself via &quot;send_error(&quot;You chose ... poorly!&quot;, 404);&quot;, then 'content' is 'You chose ... poorly!'.</p>
<p>A 500 because of, say, dividing 0 by 0 will have an empty 'content' and 'exception like 'Illegal division by zero at ...'.</p>
<p>A 401 from &quot;send_error(&quot;You can not know the secret until you sign in grasshopper!&quot;, 401);&quot; will have an empty 'exception' and 'content' will contain 'You can not know the secret until you sign in grasshopper!'.</p> <h3>Logger engine</h3>
<p>The logger must be configured in a separate &quot;engines&quot; section, like so:</p>

<pre>   logger: Console
   engines:
     logger:
       Console:
         log_level: core
</pre>
<p>All loggers support the configuration options below. See documentation for a particular logger for other supported options.</p>
<p><i>log_level</i></p>
<p>This option tells which log messages should be actually logged. Possible values are <b>core</b>, <b>info</b>, <b>debug</b>, <b>warning</b> or <b>error</b>.</p>
<dl> 
<dt><b>core</b> : all messages are logged, including some from Dancer2 itself</dt> 
 
<dt><b>debug</b> : all messages are logged</dt> 
 
<dt><b>info</b> : only info, warning and error messages are logged</dt> 
 
<dt><b>warning</b> : only warning and error messages are logged</dt> 
 
<dt><b>error</b> : only error messages are logged</dt> 

</dl>
<p>During development, you'll probably want to use &quot;debug&quot; to see your own debug messages, and &quot;core&quot; if you need to see what Dancer2 is doing. In production, you'll likely want &quot;error&quot; or &quot;warning&quot; only, for less-chatty logs.</p> <h3>Session engine</h3>
<p>The session engine is configured in the &quot;engines&quot; section.</p>

<pre>   session: Simple
   engines:
     session:
       Simple:
         cookie_name: dance.set
         cookie_duration: '24 hours'
         cookie_same_site: Lax
         is_secure: 1
         is_http_only: 1
</pre>
<p>See Dancer2::Core::Role::SessionFactory for more detailed documentation for these options, or the particular session engine for other supported options.</p>
<p><i>cookie_name</i></p>
<p>The name of the cookie to store the session ID in. Defaults to &quot;dancer.session&quot;. This can be overridden by certain session engines.</p>
<p><i>cookie_domain</i></p>
<p>The domain of the cookie. By default there is no domain defined for the cookie.</p>
<p><i>cookie_path</i></p>
<p>The path of the cookie. By default there is no path defined for the cookie.</p>
<p><i>cookie_duration</i></p>
<p>The session expiry time in seconds, or as e.g. &quot;2 hours&quot; (see &quot;expires&quot; in Dancer2::Core::Cookie. By default, there is no specific expiry time.</p>
<p><i>cookie_same_site</i></p>
<p>Restricts the session cookie to a first-party or same-site context. Valid values are &quot;Strict&quot;, &quot;Lax&quot;, or &quot;None&quot;.</p>
<p>Refer to RFC6265bis &lt;https://tools.ietf.org/html/draft-ietf-httpbis-cookie-same-site&gt; for further details regarding same-site context.</p>
<p><i>is_secure</i></p>
<p>The user's session ID is stored in a cookie. If the &quot;is_secure&quot; setting is set to a true value, the cookie will be marked as secure, meaning it should only be sent over HTTPS connections.</p>
<p><i>is_http_only</i></p>
<p>This setting defaults to 1 and instructs the session cookie to be created with the &quot;HttpOnly&quot; option active, meaning that JavaScript will not be able to access to its value.</p> <h3>auto_page (boolean)</h3>
<p>For simple pages where you're not doing anything dynamic, but still want to use the template engine to provide headers etc, you can use the auto_page feature to avoid the need to create a route for each page.</p>
<p>With &quot;auto_page&quot; enabled, if the requested path does not match any specific route, Dancer2 will check in the views directory for a matching template, and use it to satisfy the request if found.</p>
<p>Simply enable auto_page in your config:</p>

<pre>    auto_page: 1
</pre>
<p>Then, if you request &quot;/foo/bar&quot;, Dancer2 will look in the views dir for &quot;/foo/bar.tt&quot;.</p>
<p>Dancer2 will honor your &quot;before_template_render&quot; code, and all default variables. They will be accessible and interpolated on automatic served pages.</p> <h3>dsl_class</h3>
<p>For complex applications that require extended DSL keywords or other functionality the DSL class used can be specified at import time or in the config settings.</p>

<pre>    dsl_class: 'My::DSL'
</pre>
<p>This is the same as specifying</p>

<pre>    use Dancer2 dsl =&gt; 'My::DSL'
</pre>
<p>in your module. dsl_class defaults to Dancer2::Core::DSL if not specified</p> <h3>Environment variables</h3>
<p><i>DANCER_CONFIG_READERS</i></p>
<p>Specifies which configuration reader classes can be used to load Dancer2 configuration.</p>
<p><i>DANCER_CONFDIR</i></p>
<p>Sets the configuration directory. This is only guaranteed to work with the default config reader.</p>
<p><i>DANCER_CONFIG_VERBOSE</i></p>
<p>Outputs a lot of debugging information when reading the configuration of the application. This is only guaranteed to work with the default config reader.</p>
<p><i>DANCER_ENVDIR</i></p>
<p>Sets the environment directory.</p>
<p>This correlates to the &quot;envdir&quot; config option. This is only guaranteed to work with the default config reader.</p>
<p><i>PLACK_ENV</i></p>
<p>Sets the given environment. This can be overridden by &quot;DANCER_ENVIRONMENT&quot;.</p>
<p><i>DANCER_ENVIRONMENT</i></p>
<p>Sets the given environment. This takes higher precedence over &quot;PLACK_ENV&quot;.</p>
<p>If neither &quot;PLACK_ENV&quot; or &quot;DANCER_ENVIRONMENT&quot; is set, the environment defaults to <b>development</b>.</p>
<p><i>DANCER_APPHANDLER</i></p>
<p>The &quot;DANCER_APPHANDLER&quot; configuration controls what the &quot;dance&quot; keyword does.</p>
<p>If is set to &quot;PSGI&quot; (which will automatically be set if &quot;PLACK_ENV&quot; is set), &quot;dance&quot; will return the PSGI application coderef.</p>
<p>Otherwise (which is the default is - &quot;Standalone&quot;), it runs the Plack standalone server with the application.</p>
<p><i>DANCER_PORT</i></p>
<p>Sets the port which will be used by the development server (if not run by plackup).</p>
<p><i>DANCER_SERVER</i></p>
<p>Sets the host the development server will be used by the development server (if not run by plackup).</p>
<p><b>Note</b>: this might change in the future.</p>
<p><i>DANCER_STARTUP_INFO</i></p>
<p>Controls whether to display start up info.</p>
<p><i>DANCER_NO_SERVER_TOKENS</i></p>
<p>Controls whether to display the server tokens.</p>
<p><i>DANCER_PUBLIC</i></p>
<p>Sets the public directory location.</p>
<p><i>DANCER_TRACES</i></p>
<p>Sets the tracing flag which sets Carp's $Verbose flag.</p>
<p><i>DANCER_VIEWS</i></p>
<p>Sets the views (templates) directory.</p>
<p><i>DANCER_LOGGER</i></p>
<p>Sets the logger engine.</p>
<p><i>DANCER_CHARSET</i></p>
<p>Sets the default charset.</p>
<p><i>DANCER_CONTENT_TYPE</i></p>
<p>Sets the default content type.</p>
<p>If not set, defaults to <b>text/html</b>.</p> <h2>SEE ALSO</h2>
<p>Dancer2</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

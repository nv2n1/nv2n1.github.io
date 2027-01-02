---
title: "Catalyst::Plugin::Static::Simple(3)"
name: "catalyst-plugin-static-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-static-simple/"
description: "Catalyst::Plugin::Static::Simple – Make serving static pages painless."
---

<p>Catalyst::Plugin::Static::Simple – Make serving static pages painless.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp;
    use Catalyst qw/ Static::Simple /;
    MyApp-&gt;setup;
    # that's it; static content is automatically served by Catalyst
    # from the application's root directory, though you can configure
    # things or bypass Catalyst entirely in a production environment
    #
    # one caveat: the files must be served from an absolute path
    # (i.e. /images/foo.png)</code></pre><h2>DESCRIPTION</h2>
<p>The Static::Simple plugin is designed to make serving static content in your application during development quick and easy, without requiring a single line of code from you.</p>
<p>This plugin detects static files by looking at the file extension in the URL (such as <b>.css</b> or <b>.png</b> or <b>.js</b>). The plugin uses the lightweight MIME::Types module to map file extensions to IANA-registered MIME types, and will serve your static files with the correct MIME type directly to the browser, without being processed through Catalyst.</p>
<p>Note that actions mapped to paths using periods (.) will still operate properly.</p>
<p>If the plugin can not find the file, the request is dispatched to your application instead. This means you are responsible for generating a 404 error if your application can not process the request:</p>

<pre>   # handled by static::simple, not dispatched to your application
   /images/exists.png
   # static::simple will not find the file and let your application
   # handle the request. You are responsible for generating a file
   # or returning a 404 error
   /images/does_not_exist.png
</pre>
<p>Though Static::Simple is designed to work out-of-the-box, you can tweak the operation by adding various configuration options. In a production environment, you will probably want to use your webserver to deliver static content; for an example see &quot;USING WITH APACHE&quot;, below.</p> <h2>DEFAULT BEHAVIOUR</h2>
<p>By default, Static::Simple will deliver all files having extensions (that is, bits of text following a period (&quot;.&quot;)), <i>except</i> files having the extensions &quot;tmpl&quot;, &quot;tt&quot;, &quot;tt2&quot;, &quot;html&quot;, and &quot;xhtml&quot;. These files, and all files without extensions, will be processed through Catalyst. If MIME::Types doesn't recognize an extension, it will be served as &quot;text/plain&quot;.</p>
<p>To restate: files having the extensions &quot;tmpl&quot;, &quot;tt&quot;, &quot;tt2&quot;, &quot;html&quot;, and &quot;xhtml&quot; <i>will not</i> be served statically by default, they will be processed by Catalyst. Thus if you want to use &quot;.html&quot; files from within a Catalyst app as static files, you need to change the configuration of Static::Simple. Note also that files having any other extension <i>will</i> be served statically, so if you're using any other extension for template files, you should also change the configuration.</p>
<p>Logging of static files is turned off by default.</p> <h2>ADVANCED CONFIGURATION</h2>
<p>Configuration is completely optional and is specified within &quot;MyApp-&gt;config-&gt;{Plugin::Static::Simple}&quot;. If you use any of these options, this module will probably feel less &quot;simple&quot; to you!</p> <h3>Enabling request logging</h3>
<p>Since Catalyst 5.50, logging of static requests is turned off by default; static requests tend to clutter the log output and rarely reveal anything useful. However, if you want to enable logging of static requests, you can do so by setting &quot;MyApp-&gt;config-&gt;{Plugin::Static::Simple}-&gt;{logging}&quot; to 1.</p> <h3>Forcing directories into static mode</h3>
<p>Define a list of top-level directories beneath your 'root' directory that should always be served in static mode. Regular expressions may be specified using &quot;qr//&quot;.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            dirs =&gt; [
                'static',
                qr/^(images|css)/,
            ],
        }
    );
</pre> <h3>Including additional directories</h3>
<p>You may specify a list of directories in which to search for your static files. The directories will be searched in order and will return the first file found. Note that your root directory is <b>not</b> automatically added to the search path when you specify an &quot;include_path&quot;. You should use &quot;MyApp-&gt;config-&gt;{root}&quot; to add it.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            include_path =&gt; [
                '/path/to/overlay',
                \&amp;incpath_generator,
                MyApp-&gt;config-&gt;{root},
            ],
        },
    );
</pre>
<p>With the above setting, a request for the file &quot;/images/logo.jpg&quot; will search for the following files, returning the first one found:</p>

<pre>    /path/to/overlay/images/logo.jpg
    /dynamic/path/images/logo.jpg
    /your/app/home/root/images/logo.jpg
</pre>
<p>The include path can contain a subroutine reference to dynamically return a list of available directories. This method will receive the $c object as a parameter and should return a reference to a list of directories. Errors can be reported using die(). This method will be called every time a file is requested that appears to be a static file (i.e. it has an extension).</p>
<p>For example:</p>

<pre>    sub incpath_generator {
        my $c = shift;
        if ( $c-&gt;session-&gt;{customer_dir} ) {
            return [ $c-&gt;session-&gt;{customer_dir} ];
        } else {
            die &quot;No customer dir defined.&quot;;
        }
    }
</pre> <h3>Ignoring certain types of files</h3>
<p>There are some file types you may not wish to serve as static files. Most important in this category are your raw template files. By default, files with the extensions &quot;tmpl&quot;, &quot;tt&quot;, &quot;tt2&quot;, &quot;html&quot;, and &quot;xhtml&quot; will be ignored by Static::Simple in the interest of security. If you wish to define your own extensions to ignore, use the &quot;ignore_extensions&quot; option:</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            ignore_extensions =&gt; [ qw/html asp php/ ],
        },
    );
</pre> <h3>Ignoring entire directories</h3>
<p>To prevent an entire directory from being served statically, you can use the &quot;ignore_dirs&quot; option. This option contains a list of relative directory paths to ignore. If using &quot;include_path&quot;, the path will be checked against every included path.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            ignore_dirs =&gt; [ qw/tmpl css/ ],
        },
    );
</pre>
<p>For example, if combined with the above &quot;include_path&quot; setting, this &quot;ignore_dirs&quot; value will ignore the following directories if they exist:</p>

<pre>    /path/to/overlay/tmpl
    /path/to/overlay/css
    /dynamic/path/tmpl
    /dynamic/path/css
    /your/app/home/root/tmpl
    /your/app/home/root/css
</pre> <h3>Custom MIME types</h3>
<p>To override or add to the default MIME types set by the MIME::Types module, you may enter your own extension to MIME type mapping.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            mime_types =&gt; {
                jpg =&gt; 'image/jpg',
                png =&gt; 'image/png',
            },
        },
    );
</pre> <h3>Controlling caching with the Cache-Control header</h3>
<p>By default, the Cache-Control header will be set to &quot;public&quot;. That can be changed:</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            cache_control =&gt; 'private',
        },
    );
</pre> <h3>Controlling caching with Expires header</h3>
<p>The files served by Static::Simple will have a Last-Modified header set, which allows some browsers to cache them for a while. However if you want to explicitly set an Expires header, such as to allow proxies to cache your static content, then you can do so by setting the &quot;expires&quot; config option.</p>
<p>The value indicates the number of seconds after access time to allow caching. So a value of zero really means &quot;don't cache at all&quot;, and any higher values will keep the file around for that long.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            expires =&gt; 3600, # Caching allowed for one hour.
        },
    );
</pre> <h3>Compatibility with other plugins</h3>
<p>Since version 0.12, Static::Simple plays nice with other plugins. It no longer short-circuits the &quot;prepare_action&quot; stage as it was causing too many compatibility issues with other plugins.</p> <h3>Debugging information</h3>
<p>Enable additional debugging information printed in the Catalyst log. This is automatically enabled when running Catalyst in -Debug mode.</p>

<pre>    MyApp-&gt;config(
        'Plugin::Static::Simple' =&gt; {
            debug =&gt; 1,
        },
    );
</pre> <h2>USING WITH APACHE</h2>
<p>While Static::Simple will work just fine serving files through Catalyst in mod_perl, for increased performance you may wish to have Apache handle the serving of your static files directly. To do this, simply use a dedicated directory for your static files and configure an Apache Location block for that directory This approach is recommended for production installations.</p>

<pre>    &lt;Location /myapp/static&gt;
        SetHandler default-handler
    &lt;/Location&gt;
</pre>
<p>Using this approach Apache will bypass any handling of these directories through Catalyst. You can leave Static::Simple as part of your application, and it will continue to function on a development server, or using Catalyst's built-in server.</p>
<p>In practice, your Catalyst application is probably (i.e. should be) structured in the recommended way (i.e., that generated by bootstrapping the application with the &quot;catalyst.pl&quot; script, with a main directory under which is a &quot;lib/&quot; directory for module files and a &quot;root/&quot; directory for templates and static files). Thus, unless you break up this structure when deploying your app by moving the static files to a different location in your filesystem, you will need to use an Alias directive in Apache to point to the right place. You will then need to add a Directory block to give permission for Apache to serve these files. The final configuration will look something like this:</p>

<pre>    Alias /myapp/static /filesystem/path/to/MyApp/root/static
    &lt;Directory /filesystem/path/to/MyApp/root/static&gt;
        allow from all
    &lt;/Directory&gt;
    &lt;Location /myapp/static&gt;
        SetHandler default-handler
    &lt;/Location&gt;
</pre>
<p>If you are running in a VirtualHost, you can just set the DocumentRoot location to the location of your root directory; see Catalyst::Engine::Apache2::MP20.</p> <h2>PUBLIC METHODS</h2> <h3>serve_static_file $file_path $cache_control</h3>
<p>Will serve the file located in $file_path statically. This is useful when you need to autogenerate them if they don't exist, or they are stored in a model.</p>

<pre>    package MyApp::Controller::User;
    sub curr_user_thumb : PathPart(&quot;my_thumbnail.png&quot;) {
        my ( $self, $c ) = @_;
        my $file_path = $c-&gt;user-&gt;picture_thumbnail_path;
        $c-&gt;serve_static_file($file_path);
    }
</pre>
<p>The $cache_control option will default to what is configured (or to &quot;public&quot; if not configured). It can be overridden for specific files:</p>

<pre>    $c-&gt;serve_static_file( $file_path, &quot;private&quot; );
</pre> <h2>INTERNAL EXTENDED METHODS</h2>
<p>Static::Simple extends the following steps in the Catalyst process.</p> <h3>prepare_action</h3>
<p>&quot;prepare_action&quot; is used to first check if the request path is a static file. If so, we skip all other &quot;prepare_action&quot; steps to improve performance.</p> <h3>dispatch</h3>
<p>&quot;dispatch&quot; takes the file found during &quot;prepare_action&quot; and writes it to the output.</p> <h3>finalize</h3>
<p>&quot;finalize&quot; serves up final header information and displays any log messages.</p> <h3>setup</h3>
<p>&quot;setup&quot; initializes all default values.</p> <h2>DEPRECATIONS</h2>
<p>The old style of configuration using the 'static' config key was deprecated in version 0.30. A warning will be issued if this is used, and the contents of the config at this key will be merged with the newer 'Plugin::Static::Simple' key.</p>
<p>Be aware that if the 'include_path' key under 'static' exists at all, it will be merged with any content of the same key under 'Plugin::Static::Simple'. Be careful not to set this to a non-arrayref, therefore.</p> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Plugin::Static, &lt;http://www.iana.org/assignments/media-types/&gt;</p> <h2>AUTHOR</h2>
<p>Andy Grundman, &lt;andy@hybridized.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Marcus Ramberg, &lt;mramberg@cpan.org&gt;</p>
<p>Jesse Sheidlower, &lt;jester@panix.com&gt;</p>
<p>Guillermo Roditi, &lt;groditi@cpan.org&gt;</p>
<p>Florian Ragwitz, &lt;rafl@debian.org&gt;</p>
<p>Tomas Doran, &lt;bobtfish@bobtfish.net&gt;</p>
<p>Justin Wheeler (dnm)</p>
<p>Matt S Trout, &lt;mst@shadowcat.co.uk&gt;</p>
<p>Toby Corkindale, &lt;tjc@wintrmute.net&gt;</p> <h2>THANKS</h2>
<p>The authors of Catalyst::Plugin::Static:</p>

<pre>    Sebastian Riedel
    Christian Hansen
    Marcus Ramberg
</pre>
<p>For the include_path code from Template Toolkit:</p>

<pre>    Andy Wardley
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2011 the Catalyst::Plugin::Static::Simple &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>

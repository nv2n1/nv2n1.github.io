---
title: "Dancer2::Manual::Migration(3)"
name: "dancer2-manual-migration"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-migration/"
description: "Dancer2::Manual::Migration – Migrating from Dancer to Dancer2"
---

<p>Dancer2::Manual::Migration – Migrating from Dancer to Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Migration from Dancer 1 to Dancer2</h2>
<p>This document covers some changes that users will need to be aware of while upgrading from Dancer (version 1) to Dancer2.</p> <h3>Launcher script</h3>
<p>The default launcher script <i>bin/app.pl</i> in Dancer looked like this:</p>

<pre>    #!/usr/bin/env perl
    use Dancer;
    use MyApp;
    dance;
</pre>
<p>In Dancer2 it is available as <i>bin/app.psgi</i> and looks like this:</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use FindBin;
    use lib &quot;$FindBin::Bin/../lib&quot;;
    use MyApp;
    MyApp-&gt;to_app;
</pre>
<p>So you need to remove the &quot;use Dancer;&quot; part, replace the &quot;dance;&quot; command by &quot;MyApp-&gt;to_app;&quot; (where MyApp is the name of your application), and add the following lines:</p>

<pre>    use strict;
    use warnings;
    use FindBin;
    use lib &quot;$FindBin::Bin/../lib&quot;;
</pre>
<p>There is a Dancer Advent Calendar &lt;http://advent.perldancer.org&gt; article covering the &quot;to_app&quot; keyword &lt;http://advent.perldancer.org/2014/9&gt; and its usage.</p> <h3>Configuration</h3>
<p>You specify a different location to the directory used for serving static (public) content by setting the &quot;public_dir&quot; option. In that case, you have to set &quot;static_handler&quot; option also.</p> <h3>Apps</h3>
<p>1. In Dancer2, each module is a <b>separate application</b> with its own namespace and variables. You can set the application name in each of your Dancer2 application modules. Different modules can be tied into the same app by setting the application name to the same value.</p>
<p>For example, to set the appname directive explicitly:</p>
<p>&quot;MyApp&quot;:</p>

<pre>    package MyApp;
    use Dancer2;
    use MyApp::Admin
    hook before =&gt; sub {
        var db =&gt; 'Users';
    };
    get '/' =&gt; sub {...};
    1;
</pre>
<p>&quot;MyApp::Admin&quot;:</p>

<pre>    package MyApp::Admin;
    use Dancer2 appname =&gt; 'MyApp';
    # use a lexical prefix so we don't override it globally
    prefix '/admin' =&gt; sub {
        get '/' =&gt; sub {...};
    };
    1;
</pre>
<p>Without the appname directive, &quot;MyApp::Admin&quot; would not have access to variable &quot;db&quot;. In fact, when accessing &quot;/admin&quot;, the before hook would not be executed.</p>
<p>See Dancer2::Cookbook &lt;https://metacpan.org/pod/Dancer2::Cookbook#Using-the-prefix-feature-to-split-your-application&gt; for details.</p>
<p>2. To speed up an app in Dancer2, install the recommended modules listed in the &quot;Performance Improvements&quot; in Dancer2::Manual::Deployment section.</p> <h3>Request</h3>
<p>The request object (Dancer2::Core::Request) is now deferring much of its code to Plack::Request to be consistent with the known interface to PSGI requests.</p>
<p>Currently the following attributes pass directly to Plack::Request:</p>
<p>&quot;address&quot;, &quot;remote_host&quot;, &quot;protocol&quot;, &quot;port&quot;, &quot;method&quot;, &quot;user&quot;, &quot;request_uri&quot;, &quot;script_name&quot;, &quot;content_length&quot;, &quot;content_type&quot;, &quot;content_encoding&quot;, &quot;referer&quot;, and &quot;user_agent&quot;.</p>
<p>If previous attributes returned <i>undef</i> for no value beforehand, they will return whatever Plack::Request defines now, which just might be an empty list.</p>
<p>For example:</p>

<pre>    my %data = (
        referer    =&gt; request-&gt;referer,
        user_agent =&gt; request-&gt;user_agent,
    );
</pre>
<p>should be replaced by:</p>

<pre>    my %data = (
        referer    =&gt; request-&gt;referer    || '',
        user_agent =&gt; request-&gt;user_agent || '',
    );
</pre> <h3>Plugins: plugin_setting</h3>
<p>&quot;plugin_setting&quot; returns the configuration of the plugin. It can only be called in &quot;register&quot; or &quot;on_plugin_import&quot;.</p> <h3>Routes</h3>
<p>Dancer2 requires all routes defined via a string to begin with a leading slash &quot;/&quot;.</p>
<p>For example:</p>

<pre>    get '0' =&gt; sub {
        return &quot;not gonna fly&quot;;
    };
</pre>
<p>would return an error. The correct way to write this would be to use &quot;get '/0'&quot;</p> <h3>Route parameters</h3>
<p>The &quot;params&quot; keyword which provides merged parameters used to allow body parameters to override route parameters. Now route parameters take precedence over query parameters and body parameters.</p>
<p>We have introduced &quot;route_parameters&quot; to retrieve parameter values from the route matching. Please refer to Dancer2::Manual for more information.</p> <h3>Tests</h3>
<p>Dancer2 recommends the use of Plack::Test.</p>
<p>For example:</p>

<pre>    use strict;
    use warnings;
    use Test::More tests =&gt; 2;
    use Plack::Test;
    use HTTP::Request::Common;
    {
        package App::Test; # or whatever you want to call it
        get '/' =&gt; sub { template 'index' };
    }
    my $test = Plack::Test-&gt;create( App::Test-&gt;to_app );
    my $res  = $test-&gt;request( GET '/' );
    ok( $res-&gt;is_success, '[GET /] Successful' );
    like( $res-&gt;content, qr{&lt;title&gt;Test2&lt;/title&gt;}, 'Correct title' );
</pre>
<p>Other modules that could be used for testing are:</p>
<ul> <li>Test::TCP</li> <li>Test::WWW::Mechanize::PSGI</li>
</ul>
<p><i>Logs</i></p>
<p>The &quot;logger_format&quot; in the Logger role (Dancer2::Core::Role::Logger) is now &quot;log_format&quot;.</p>
<p>&quot;read_logs&quot; can no longer be used, as with Dancer2::Test. Instead, Dancer2::Logger::Capture could be used for testing, to capture all logs to an object.</p>
<p>For example:</p>

<pre>    use strict;
    use warnings;
    use Test::More import =&gt; ['!pass'];
    use Plack::Test;
    use HTTP::Request::Common;
    use Ref::Util qw&lt;is_coderef&gt;;
    {
        package App;
        use Dancer2;
        set log       =&gt; 'debug';
        set logger    =&gt; 'capture';
        get '/' =&gt; sub {
            debug 'this is my debug message';
            return 1;
        };
    }
    my $app = Dancer2-&gt;psgi_app;
    ok( is_coderef($app), 'Got app' );
    test_psgi $app, sub {
        my $cb = shift;
        my $res = $cb-&gt;( GET '/' );
        is $res-&gt;code, 200;
        my $trap = App-&gt;dancer_app-&gt;logger_engine-&gt;trapper;
        is_deeply $trap-&gt;read, [
            { level =&gt; 'debug', message =&gt; 'this is my debug message' }
        ];
    };
</pre> <h3>Exports: Tags</h3>
<p>The following tags are not needed in Dancer2:</p>

<pre> use Dancer2 qw(:syntax);
 use Dancer2 qw(:tests);
 use Dancer2 qw(:script);
</pre>
<p>The &quot;plackup&quot; command should be used instead. It provides a development server and reads the configuration options in your command line utilities.</p> <h3>Engines</h3>
<ul> <li>Engines receive a logging callback <p>Engines now receive a logging callback named &quot;log_cb&quot;. Engines can use it to log anything in run-time, without having to worry about what logging engine is used.</p> <p>This is provided as a callback because the logger might be changed in run-time and we want engines to be able to always reach the current one without having a reference back to the core application object.</p> <p>The logger engine doesn't have the attribute since it is the logger itself.</p> </li> <li>Engines handle encoding consistently <p>All engines are now expected to handle encoding on their own. User code is expected to be in internal Perl representation.</p> <p>Therefore, all serializers, for example, should deserialize to the Perl representation. Templates, in turn, encode to UTF-8 if requested by the user, or by default.</p> <p>One side-effect of this is that &quot;from_yaml&quot; will call YAML's &quot;Load&quot; function with decoded input.</p> </li>
</ul>
<p><i>Templating engine changes</i></p>
<p>If you are migrating from Dancer1 and are using an application based on Dancer::Template::Simple, the Dancer2::Template::Simple engine is no longer part of the core Dancer2 distribution. It is available to install as a separate distribution from CPAN.</p>
<p>In Dancer1, the following were equivalent for Template::Toolkit:</p>

<pre>    template 'foo/bar'
    template '/foo/bar'
</pre>
<p>In Dancer2, when using Dancer2::Template::TemplateToolkit, the version with the leading slash will try to locate &quot;/foo/bar&quot; relative to your filesystem root, not relative to your Dancer application directory.</p>
<p>The Dancer2::Template::Simple engine is unchanged in this respect.</p>
<p>Whereas in Dancer1, template engines have the methods:</p>

<pre>    $template_engine-&gt;view('foo.tt')
    $template_engine-&gt;view_exists('foo.tt')
</pre>
<p>In Dancer2, you should instead write:</p>

<pre>    $template_engine-&gt;view_pathname('foo.tt')
    $template_engine-&gt;pathname_exists($full_path)
</pre>
<p>You may not need these unless you are writing a templating engine.</p>
<p><i>Serializers</i></p>
<p>You no longer need to implement the &quot;loaded&quot; method. It is simply unnecessary.</p>
<p><i>Sessions</i></p>
<p>Now the Simple session engine is turned on by default, unless you specify a different one.</p> <h3>Configuration</h3>
<p><i>&quot;public_dir&quot;</i><i></i></p>
<p>You cannot set the public directory with &quot;setting&quot; now. Instead you will need to call &quot;config&quot;:</p>

<pre>    # before
    setting( 'public_dir', 'new_path/' );
    # after
    config-&gt;{'public_dir'} = 'new_path';
</pre>
<p><i>confdir</i></p>
<p>You cannot set the configuration directory (&quot;confdir&quot;) with &quot;setting&quot; now. You can use an environment variable, however:</p>

<pre>    export DANCER_CONFDIR=$PROJECT_ROOT/etc
</pre>
<p><i>warnings</i></p>
<p>The &quot;warnings&quot; configuration option, along with the environment variable &quot;DANCER_WARNINGS&quot;, have been removed and have no effect whatsoever.</p>
<p>They were added when someone requested to be able to load Dancer without the warnings pragma, which it adds, just like Moose, Moo, and other modules provide.</p>
<p>If you want this to happen now (which you probably shouldn't be doing), you can always control it lexically:</p>

<pre>    use Dancer2;
    no warnings;
</pre>
<p>You can also use Dancer2 within a narrower scope:</p>

<pre>    { use Dancer2 }
    use strict;
    # warnings are not turned on
</pre>
<p>However, having warnings turned it is very recommended.</p>
<p><i>server_tokens</i></p>
<p>The configuration &quot;server_tokens&quot; has been introduced in the reverse (but more sensible, and Plack-compatible) form as &quot;no_server_tokens&quot;.</p>
<p>&quot;DANCER_SERVER_TOKENS&quot; changed to &quot;DANCER_NO_SERVER_TOKENS&quot;.</p>
<p><i>engines</i></p>
<p>If you want to use Template::Toolkit instead of the built-in simple templating engine you used to enable the following line in the config.yml file.</p>

<pre>    template: &quot;template_toolkit&quot;
</pre>
<p>That was enough to get started. The start_tag and end_tag it used were the same as in the simple template &lt;% and %&gt; respectively.</p>
<p>If you wanted to further customize the Template::Toolkit you could also enable or add the following:</p>

<pre>    engines:
      template_toolkit:
         encoding:  'utf8'
         start_tag: '[%'
         end_tag:   '%]'
</pre>
<p>In Dancer 2 you can also enable Template::Toolkit with the same configuration option:</p>

<pre>    template: &quot;template_toolkit&quot;
</pre>
<p>But the default start_tag and end_tag are now [% and %], so if you used the default in Dancer 1 now you will have to explicitly change the start_tag and end_tag values. The configuration also got an extra level of depth. Under the &quot;engine&quot; key there is a &quot;template&quot; key and the &quot;template_toolkit&quot; key comes below that. As in this example:</p>

<pre>    engines:
      template:
        template_toolkit:
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
</pre>
<p>In a nutshell, if you used to have</p>

<pre>    template: &quot;template_toolkit&quot;
</pre>
<p>You need to replace it with</p>

<pre>    template: &quot;template_toolkit&quot;
    engines:
      template:
        template_toolkit:
          start_tag: '&lt;%'
          end_tag:   '%&gt;'
</pre>
<p>Session engine</p>
<p>The session engine is configured in the &quot;engine&quot; section.</p>
<ul> <li>&quot;session_name&quot; changed to &quot;cookie_name&quot;.</li> <li>&quot;session_domain&quot; changed to &quot;cookie_domain&quot;.</li> <li>&quot;session_expires&quot; changed to &quot;cookie_duration&quot;.</li> <li>&quot;session_secure&quot; changed to &quot;is_secure&quot;.</li> <li>&quot;session_is_http_only&quot; changed to &quot;is_http_only&quot;.</li>
</ul>
<p>Dancer2 also adds two attributes for session:</p>
<ul> <li>&quot;cookie_path&quot; The path of the cookie to create for storing the session key. Defaults to &quot;/&quot;.</li> <li>&quot;session_duration&quot; Duration in seconds before sessions should expire, regardless of cookie expiration. If set, then SessionFactories should use this to enforce a limit on session validity.</li>
</ul>
<p>See Dancer2::Core::Role::SessionFactory for more detailed documentation for these options, or the particular session engine for other supported options.</p>

<pre>  session: Simple
  engines:
    session:
      Simple:
        cookie_name: dance.set
        cookie_duration: '24 hours'
        is_secure: 1
        is_http_only: 1
</pre>
<p><i>Plack Middleware</i></p>
<p>In Dancer1 you could set up Plack Middleware using a &quot;plack_middlewares&quot; key in your &quot;config.yml&quot; file. Under Dancer2 you will instead need to invoke middleware using Plack::Builder, as demonstrated in Dancer2::Manual::Deployment.</p> <h3>Keywords</h3>
<p><i>Calling Keywords Explicitly</i></p>
<p>In Dancer1, keywords could be imported individually into a package:</p>

<pre>    package MyApp;
    use Dancer qw&lt; get post params session &gt;;
    get '/foo' { ... };
</pre>
<p>Any keywords you did't export could be called explicitly:</p>

<pre>    package MyApp;
    use Dancer qw&lt; get post params session &gt;;
    use List::Util qw&lt; any &gt;;
    Dancer::any sub { ... };
</pre>
<p>Dancer2's DSL is implemented differently. Keywords only exist in the namespace of the package which &quot;use&quot;s Dancer2, i.e. there is no &quot;Dancer2::any&quot;, only e.g. &quot;MyApp::any&quot;.</p>
<p>If you only want individual keywords, you can write a shim as follows:</p>

<pre>    package MyApp::DSL;
    use Dancer2 appname =&gt; 'MyApp';
    use Exporter qw&lt; import &gt;;
    our @EXPORT = qw&lt; get post ... &gt;
</pre>
<p>Then in other packages:</p>

<pre>    package MyApp;
    use MyApp::DSL qw&lt; get post &gt;;
    MyApp::DSL::any sub { ... };
</pre>
<p><i>appdir</i></p>
<p>This keyword does not exist in Dancer2. However, the same information can be found in &quot;config-&gt;{'appdir'}&quot;.</p>
<p><i>load</i></p>
<p>This keyword is no longer required. Dancer2 loads the environment automatically and will not reload any other environment when called with load. (It's a good thing.)</p>
<p><i>param_array</i></p>
<p>This keyword doesn't exist in Dancer2.</p>
<p><i>session</i></p>
<p>In Dancer a session was created and a cookie was sent just by rendering a page using the &quot;template&quot; function. In Dancer2 one needs to actually set a value in a session object using the &quot;session&quot; function in order to create the session and send the cookie.</p>
<p>The session keyword has multiple states:</p>
<ul> <li>No arguments <p>Without any arguments, the session keyword returns a Dancer2::Core::Session object, which has methods for read, write, and delete.</p>  <pre>    my $session = session;
    $session-&gt;read($key);
    $session-&gt;write( $key =&gt; $value );
    $session-&gt;delete($key);
    </pre> </li> <li>Single argument (key) <p>If a single argument is provided, it is treated as the key, and it will retrieve the value for it.</p>  <pre>    my $value = session $key;
    </pre> </li> <li>Two arguments (key, value) <p>If two arguments are provided, they are treated as a key and a value, in which case the session will assign the value to the key.</p>  <pre>    session $key =&gt; $value;
    </pre> </li> <li>Two arguments (key, undef) <p>If two arguments are provided, but the second is <b>undef</b>, the key will be deleted from the session.</p>  <pre>    session $key =&gt; undef;
    </pre> </li>
</ul>
<p>In Dancer 1 it wasn't possible to delete a key, but in Dancer2 we can finally delete:</p>

<pre>    # these two are equivalent
    session $key =&gt; undef;
    my $session = session;
    $session-&gt;delete($key);
</pre>
<p>You can retrieve the whole session hash with the &quot;data&quot; method:</p>

<pre>    $session-&gt;data;
</pre>
<p>To destroy a session, instead of writing:</p>

<pre>    session-&gt;destroy
</pre>
<p>In Dancer2, we write:</p>

<pre>    app-&gt;destroy_session if app-&gt;has_session
</pre>
<p>If you make changes to the session in an &quot;after&quot; hook, your changes will not be written to storage, because writing sessions to storage also takes place in an (earlier) &quot;after&quot; hook.</p> <h3>Hooks</h3>
<p>The following Dancer 1 hooks have been renamed in Dancer2:</p>
<ul> <li>&quot;before_error_init&quot; changed to &quot;init_error&quot;.</li> <li>&quot;before_error_render&quot; changed to &quot;before_error&quot;.</li> <li>&quot;after_error_render&quot; changed to &quot;after_error&quot;.</li>
</ul>
<p>The original names are still supported, but you should change these to new versions during your migration as the aliases may be removed in a newer version of Dancer2.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

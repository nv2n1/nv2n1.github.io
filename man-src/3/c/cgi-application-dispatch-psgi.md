---
title: "CGI::Application::Dispatch::PSGI(3)"
name: "cgi-application-dispatch-psgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-dispatch-psgi/"
description: "CGI::Application::Dispatch::PSGI – Dispatch requests to CGI::Application based objects using PSGI"
---

<p>CGI::Application::Dispatch::PSGI – Dispatch requests to CGI::Application based objects using PSGI</p> <h2>SYNOPSIS</h2>
<h3>Out of Box</h3><p>Under mod_perl:</p><pre><code>  # change "Apache1" to "Apache2" as needed.
  &lt;Location /&gt;
  SetHandler perl-script
  PerlHandler Plack::Handler::Apache1
  PerlSetVar psgi_app /path/to/app.psgi
  &lt;/Location&gt;
  &lt;Perl&gt;
  use Plack::Handler::Apache1;
  Plack::Handler::Apache1-&gt;preload("/path/to/app.psgi");
  &lt;/Perl&gt;</code></pre><p>Under CGI:</p><p>This would be the instance script for your application, such as /cgi-bin/dispatch.cgi:</p><pre><code>    ### in your dispatch.psgi:
    # ( in a persistent environment, use FindBin::Real instead. )
    use FindBin 'Bin';
    use lib "$Bin/../perllib';
    use Your::Application::Dispatch;
    Your::Application::Dispatch-&gt;as_psgi;
    ### In Your::Application::Dispatch;
    package Your::Application::Dispatch;
    use base 'CGI::Application::Dispatch::PSGI';</code></pre><h3>With a dispatch table</h3><pre><code>    package MyApp::Dispatch;
    use base 'CGI::Application::Dispatch::PSGI';
    sub dispatch_args {
        return {
            prefix  =&gt; 'MyApp',
            table   =&gt; [
                ''                =&gt; { app =&gt; 'Welcome', rm =&gt; 'start' },
                ':app/:rm'        =&gt; { },
                'admin/:app/:rm'  =&gt; { prefix   =&gt; 'MyApp::Admin' },
            ],
        };
    }</code></pre><p>The ".psgi" file is constructed as above.</p><h3>With a custom query object</h3><p>If you want to supply your own PSGI object, something like this in your .psgi file will work:</p><pre><code>    sub {
        my $env = shift;
        my $app = CGI::Application::Dispatch::PSGI-&gt;as_psgi(
            table =&gt; [
                '/:rm'    =&gt;    { app =&gt; 'TestApp' }
            ],
            args_to_new =&gt; {
                QUERY    =&gt; CGI::PSGI-&gt;new($env)
            }
        );
        return $app-&gt;($env);
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a way to look at the path (as returned by &quot;$env-&gt;{PATH_INFO}&quot;) of the incoming request, parse off the desired module and its run mode, create an instance of that module and run it.</p>
<p>It will translate a URI like this (in a persistent environment)</p>

<pre>    /app/module_name/run_mode
</pre>
<p>or this (vanilla CGI)</p>

<pre>    /app/index.cgi/module_name/run_mode
</pre>
<p>into something that will be functionally similar to this</p>

<pre>    my $app = Module::Name-&gt;new(..);
    $app-&gt;mode_param(sub {'run_mode'}); #this will set the run mode
</pre> <h2>METHODS</h2> <h3>as_psgi(%args)</h3>
<p>This is the primary method used during dispatch.</p>

<pre>    #!/usr/bin/perl
    use strict;
    use CGI::Application::Dispatch::PSGI;
    CGI::Application::Dispatch::PSGI-&gt;as_psgi(
        prefix  =&gt; 'MyApp',
        default =&gt; 'module_name',
    );
</pre>
<p>This method accepts the following name value pairs:</p>
<dl> 
<dt>default</dt> 
<dd>Specify a value to use for the path if one is not available. This could be the case if the default page is selected (eg: &quot;/&quot; ).</dd> 
<dt>prefix</dt> 
<dd>This option will set the string that will be prepended to the name of the application module before it is loaded and created. So to use our previous example request of  <pre>    /app/index.cgi/module_name/run_mode
    </pre> <p>This would by default load and create a module named 'Module::Name'. But let's say that you have all of your application specific modules under the 'My' namespace. If you set this option to 'My' then it would instead load the 'My::Module::Name' application module instead.</p> </dd> 
<dt>args_to_new</dt> 
<dd>This is a hash of arguments that are passed into the &quot;new()&quot; constructor of the application.</dd> 
<dt>table</dt> 
<dd>In most cases, simply using Dispatch with the &quot;default&quot; and &quot;prefix&quot; is enough to simplify your application and your URLs, but there are many cases where you want more power. Enter the dispatch table. Since this table can be slightly complicated, a whole section exists on its use. Please see the &quot;DISPATCH TABLE&quot; section.</dd> 
<dt>debug</dt> 
<dd>Set to a true value to send debugging output for this module to STDERR. Off by default.</dd> 
<dt>auto_rest</dt> 
<dd>This tells Dispatch that you are using REST by default and that you care about which HTTP method is being used. Dispatch will append the HTTP method name (upper case by default) to the run mode that is determined after finding the appropriate dispatch rule. So a GET request that translates into &quot;MyApp::Module-&gt;foo&quot; will become &quot;MyApp::Module-&gt;foo_GET&quot;. <p>This can be overridden on a per-rule basis in a custom dispatch table.</p> </dd> 
<dt>auto_rest_lc</dt> 
<dd>In combinaion with auto_rest this tells Dispatch that you prefer lower cased HTTP method names. So instead of &quot;foo_POST&quot; and &quot;foo_GET&quot; you'll have &quot;foo_post&quot; and &quot;foo_get&quot;.</dd>
</dl> <h3><b>dispatch_args()</b></h3>
<p>Returns a hashref of args that will be passed to dispatch(). It will return the following structure by default.</p>

<pre>    {
        prefix      =&gt; '',
        args_to_new =&gt; {},
        table       =&gt; [
            ':app'      =&gt; {},
            ':app/:rm'  =&gt; {},
        ],
    }
</pre>
<p>This is the perfect place to override when creating a subclass to provide a richer dispatch table.</p>
<p>When called, it receives 1 argument, which is a reference to the hash of args passed into dispatch.</p> <h3>translate_module_name($input)</h3>
<p>This method is used to control how the module name is translated from the matching section of the path (see &quot;Path Parsing&quot;. The main reason that this method exists is so that it can be overridden if it doesn't do exactly what you want.</p>
<p>The following transformations are performed on the input:</p>
<dl> 
<dt>The text is split on '_'s (underscores) and each word has its first letter capitalized. The words are then joined back together and each instance of an underscore is replaced by '::'.</dt> 
 
<dt>The text is split on '-'s (hyphens) and each word has its first letter capitalized. The words are then joined back together and each instance of a hyphen removed.</dt> 

</dl>
<p>Here are some examples to make it even clearer:</p>

<pre>    module_name         =&gt; Module::Name
    module-name         =&gt; ModuleName
    admin_top-scores    =&gt; Admin::TopScores
</pre> <h3>require_module($module_name)</h3>
<p>This class method is used internally to take a module name (supplied by get_module_name) and require it in a secure fashion. It is provided as a public class method so that if you override other functionality of this module, you can still safely require user specified modules. If there are any problems requiring the named module, then we will &quot;croak&quot;.</p>

<pre>    CGI::Application::Dispatch::PSGI-&gt;require_module('MyApp::Module::Name');
</pre> <h2>DISPATCH TABLE</h2>
<p>Sometimes it's easiest to explain with an example, so here you go:</p>

<pre>  CGI::Application::Dispatch::PSGI-&gt;as_psgi(
    prefix      =&gt; 'MyApp',
    args_to_new =&gt; {
        TMPL_PATH =&gt; 'myapp/templates'
    },
    table       =&gt; [
        ''                         =&gt; { app =&gt; 'Blog', rm =&gt; 'recent'},
        'posts/:category'          =&gt; { app =&gt; 'Blog', rm =&gt; 'posts' },
        ':app/:rm/:id'             =&gt; { app =&gt; 'Blog' },
        'date/:year/:month?/:day?' =&gt; {
            app         =&gt; 'Blog',
            rm          =&gt; 'by_date',
            args_to_new =&gt; { TMPL_PATH =&gt; &quot;events/&quot; },
        },
    ]
  );
</pre>
<p>So first, this call to as_psgi sets the prefix and passes a &quot;TMPL_PATH&quot; into args_to_new. Next it sets the table.</p> <h3>VOCABULARY</h3>
<p>Just so we all understand what we're talking about....</p>
<p>A table is an array where the elements are gouped as pairs (similar to a hash's key-value pairs, but as an array to preserve order). The first element of each pair is called a &quot;rule&quot;. The second element in the pair is called the rule's &quot;arg list&quot;. Inside a rule there are slashes &quot;/&quot;. Anything set of characters between slashes is called a &quot;token&quot;.</p> <h3>URL MATCHING</h3>
<p>When a URL comes in, Dispatch tries to match it against each rule in the table in the order in which the rules are given. The first one to match wins.</p>
<p>A rule consists of slashes and tokens. A token can one of the following types:</p>
<dl> 
<dt>literal</dt> 
<dd>Any token which does not start with a colon (&quot;:&quot;) is taken to be a literal string and must appear exactly as-is in the URL in order to match. In the rule  <pre>    'posts/:category'
    </pre> <p>&quot;posts&quot; is a literal token.</p> </dd> 
<dt>variable</dt> 
<dd>Any token which begins with a colon (&quot;:&quot;) is a variable token. These are simply wild-card place holders in the rule that will match anything in the URL that isn't a slash. These variables can later be referred to by using the &quot;$self-&gt;param&quot; mechanism. In the rule  <pre>    'posts/:category'
    </pre> <p>&quot;:category&quot; is a variable token. If the URL matched this rule, then you could the value of that token from whithin your application like so:</p>  <pre>    my $category = $self-&gt;param('category');
    </pre> <p>There are some variable tokens which are special. These can be used to further customize the dispatching.</p> </dd>
</dl> <dl> 
<dt>:app</dt> 
<dd>This is the module name of the application. The value of this token will be sent to the translate_module_name method and then prefixed with the prefix if there is one.</dd> 
<dt>:rm</dt> 
<dd>This is the run mode of the application. The value of this token will be the actual name of the run mode used. The run mode can be optional, as noted below. Example:  <pre>    /foo/:rm?
    </pre> <p>If no run mode is found, it will default to using the &quot;start_mode()&quot;, just like invoking CGI::Application directly. Both of these URLs would end up dispatching to the start mode associated with /foo:</p>  <pre>    /foo/
    /foo
    </pre> </dd>
</dl> 
<dl> 
<dt>optional-variable</dt> 
<dd>Any token which begins with a colon (&quot;:&quot;) and ends with a question mark (&lt;?&gt;) is considered optional. If the rest of the URL matches the rest of the rule, then it doesn't matter whether it contains this token or not. It's best to only include optional-variable tokens at the end of your rule. In the rule  <pre>    'date/:year/:month?/:day?'
    </pre> <p>&quot;:month?&quot; and &quot;:day?&quot; are optional-variable tokens.</p> <p>Just like with variable tokens, optional-variable tokens' values can also be retrieved by the application, if they existed in the URL.</p>  <pre>    if( defined $self-&gt;param('month') ) {
        ...
    }
    </pre> </dd> 
<dt>wildcard</dt> 
<dd>The wildcard token &quot;*&quot; allows for partial matches. The token MUST appear at the end of the rule.  <pre>  'posts/list/*'
    </pre> <p>By default, the &quot;dispatch_url_remainder&quot; param is set to the remainder of the URL matched by the *. The name of the param can be changed by setting &quot;*&quot; argument in the &quot;ARG LIST&quot;.</p>  <pre>  'posts/list/*' =&gt; { '*' =&gt; 'post_list_filter' }
    </pre> </dd> 
<dt>method</dt> 
<dd>You can also dispatch based on HTTP method. This is similar to using auto_rest but offers more fine grained control. You include the method (case insensitive) at the end of the rule and enclose it in square brackets.  <pre>  ':app/news[post]'   =&gt; { rm =&gt; 'add_news'    },
  ':app/news[get]'    =&gt; { rm =&gt; 'news'        },
  ':app/news[delete]' =&gt; { rm =&gt; 'delete_news' },
    </pre> </dd>
</dl>
<p>The main reason that we don't use regular expressions for dispatch rules is that regular expressions provide no mechanism for named back references, like variable tokens do.</p> <h3>ARG LIST</h3>
<p>Each rule can have an accompanying arg-list. This arg list can contain special arguments that override something set higher up in dispatch for this particular URL, or just have additional args passed available in &quot;$self-&gt;param()&quot;</p>
<p>For instance, if you want to override prefix for a specific rule, then you can do so.</p>

<pre>    'admin/:app/:rm' =&gt; { prefix =&gt; 'MyApp::Admin' },
</pre> <h2>Path Parsing</h2>
<p>This section will describe how the application module and run mode are determined from the path if no &quot;DISPATCH TABLE&quot; is present, and what options you have to customize the process. The value for the path to be parsed is retrieved from &quot;$env-&gt;{PATH_INFO}&quot;.</p> <h3>Getting the module name</h3>
<p>To get the name of the application module the path is split on backslahes (&quot;/&quot;). The second element of the returned list (the first is empty) is used to create the application module. So if we have a path of</p>

<pre>    /module_name/mode1
</pre>
<p>then the string 'module_name' is used. This is passed through the translate_module_name method. Then if there is a &quot;prefix&quot; (and there should always be a prefix) it is added to the beginning of this new module name with a double colon &quot;::&quot; separating the two.</p>
<p>If you don't like the exact way that this is done, don't fret you do have a couple of options. First, you can specify a &quot;DISPATCH TABLE&quot; which is much more powerful and flexible (in fact this default behavior is actually implemented internally with a dispatch table). Or if you want something a little simpler, you can simply subclass and extend the translate_module_name method.</p> <h3>Getting the run mode</h3>
<p>Just like the module name is retrieved from splitting the path on slashes, so is the run mode. Only instead of using the second element of the resulting list, we use the third as the run mode. So, using the same example, if we have a path of</p>

<pre>    /module_name/mode2
</pre>
<p>Then the string 'mode2' is used as the run mode.</p> <h2>Exception Handling</h2>
<p>A CGI::Application object can throw an exception up to &quot;CGI::Application::Dispatch::PSGI&quot; if no &quot;error_mode()&quot; is implemented or if the error_mode itself throws an exception. In these cases we generally return a generic &quot;500&quot; response, and log some details for the developer with a warning.</p>
<p>However, we will check to see if the exception thrown is an HTTP::Exception object. If that's the case, we will rethrow it, and you can handle it yourself using something like Plack::Middleware::HTTPExceptions.</p> <h2>MISC NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>CGI query strings <p>CGI query strings are unaffected by the use of &quot;PATH_INFO&quot; to obtain the module name and run mode. This means that any other modules you use to get access to you query argument (ie, CGI, Apache::Request) should not be affected. But, since the run mode may be determined by CGI::Application::Dispatch::PSGI having a query argument named 'rm' will be ignored by your application module.</p> </dd>
</dl> <h2>CLEAN URLS WITH MOD_REWRITE</h2>
<p>With a dispatch script, you can fairly clean URLS like this:</p>

<pre> /cgi-bin/dispatch.cgi/module_name/run_mode
</pre>
<p>However, including &quot;/cgi-bin/dispatch.cgi&quot; in ever URL doesn't add any value to the URL, so it's nice to remove it. This is easily done if you are using the Apache web server with &quot;mod_rewrite&quot; available. Adding the following to a &quot;.htaccess&quot; file would allow you to simply use:</p>

<pre> /module_name/run_mode
</pre>
<p>If you have problems with mod_rewrite, turn on debugging to see exactly what's happening:</p>

<pre> RewriteLog /home/project/logs/alpha-rewrite.log
 RewriteLogLevel 9
</pre> <h3>mod_rewrite related code in the dispatch script.</h3>
<p>This seemed necessary to put in the dispatch script to make mod_rewrite happy. Perhaps it's specific to using &quot;RewriteBase&quot;.</p>

<pre>  # mod_rewrite alters the PATH_INFO by turning it into a file system path,
  # so we repair it.
  $ENV{PATH_INFO} =~ s/^$ENV{DOCUMENT_ROOT}// if defined $ENV{PATH_INFO};
</pre> <h3>Simple Apache Example</h3>
<pre>  RewriteEngine On
  # You may want to change the base if you are using the dispatcher within a
  # specific directory.
  RewriteBase /
  # If an actual file or directory is requested, serve directly
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  # Otherwise, pass everything through to the dispatcher
  RewriteRule ^(.*)$ /cgi-bin/dispatch.cgi/$1 [L,QSA]
</pre> <h3>More complex rewrite: dispatching &quot;/&quot; and multiple developers</h3>
<p>Here is a more complex example that dispatches &quot;/&quot;, which would otherwise be treated as a directory, and also supports multiple developer directories, so &quot;/~mark&quot; has its own separate dispatching system beneath it.</p>
<p>Note that order matters here! The Location block for &quot;/&quot; needs to come before the user blocks.</p>

<pre>  &lt;Location /&gt;
    RewriteEngine On
    RewriteBase /
    # Run &quot;/&quot; through the dispatcher
    RewriteRule ^home/project/www/$ /cgi-bin/dispatch.cgi [L,QSA]
    # Don't apply this rule to the users sub directories.
    RewriteCond %{REQUEST_URI} !^/~.*$
    # If an actual file or directory is requested, serve directly
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    # Otherwise, pass everything through to the dispatcher
    RewriteRule ^(.*)$ /cgi-bin/dispatch.cgi/$1 [L,QSA]
  &lt;/Location&gt;
  &lt;Location /~mark&gt;
    RewriteEngine On
    RewriteBase /~mark
    # Run &quot;/&quot; through the dispatcher
    RewriteRule ^/home/mark/www/$ /~mark/cgi-bin/dispatch.cgi [L,QSA]
    # Otherwise, if an actual file or directory is requested, serve directly
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    # Otherwise, pass everything through to the dispatcher
    RewriteRule ^(.*)$ /~mark/cgi-bin/dispatch.cgi/$1 [L,QSA]
    # These examples may also be helpful, but are unrelated to dispatching.
    SetEnv DEVMODE mark
    SetEnv PERL5LIB /home/mark/perllib:/home/mark/config
    ErrorDocument 404 /~mark/errdocs/404.html
    ErrorDocument 500 /~mark/errdocs/500.html
  &lt;/Location&gt;
</pre> <h2>SUBCLASSING</h2>
<p>While Dispatch tries to be flexible, it won't be able to do everything that people want. Hopefully we've made it flexible enough so that if it doesn't do <i>The Right Thing</i> you can easily subclass it.</p> <h2>AUTHORS</h2>
<p>Mark Stosberg &lt;mark@summersault.com&gt;</p>
<p>Heavily based on CGI::Application::Dispatch, written by Michael Peters &lt;mpeters@plusthree.com&gt; and others</p> <h2>COMMUNITY</h2>
<p>This module is a part of the larger CGI::Application community. If you have questions or comments about this module then please join us on the cgiapp mailing list by sending a blank message to &quot;cgiapp-subscribe@lists.erlbaum.net&quot;. There is also a community wiki located at &lt;http://www.cgi-app.org/&gt;</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>A public source code repository for this project is hosted here:</p>
<p>https://github.com/markstos/CGI--Application--Dispatch</p> <h2>SECURITY</h2>
<p>Since C::A::Dispatch::PSGI will dynamically choose which modules to use as the content generators, it may give someone the ability to execute random modules on your system if those modules can be found in you path. Of course those modules would have to behave like CGI::Application based modules, but that still opens up the door more than most want. This should only be a problem if you don't use a prefix. By using this option you are only allowing Dispatch to pick from a namespace of modules to run.</p> <h2>Backwards Compatibility</h2>
<p>Versions 0.2 and earlier of this module injected the &quot;as_psgi&quot; method into CGI::Application::Dispatch, creating a syntax like this:</p>

<pre>   ### in your dispatch.psgi:
   use Your::Application::Dispatch;
   use CGI::Application::Dispatch::PSGI;
   Your::Application::Dispatch-&gt;as_psgi;
   ### In Your::Application::Dispatch;
   use base 'CGI::Application::Dispatch::PSGI';
</pre>
<p>In the current design, the &quot;as_pgsi&quot; method is directly in this module, so a couple of lines of code need to be changed:</p>

<pre>   ### in your dispatch.psgi:
   use Your::Application::Dispatch;
   Your::Application::Dispatch-&gt;as_psgi;
   ### In Your::Application::Dispatch;
   use base 'CGI::Application::Dispatch::PSGI';
</pre> <h2>Differences with CGI::Application::Dispatch</h2>
<dl> 
<dt><b>dispatch()</b></dt> 
<dd>Use &quot;as_psgi()&quot; instead. <p>Note that the &quot;error_document&quot; key is not supported here. Use the Plack::Middleware::ErrorDocument or another PSGI solution instead.</p> </dd> 
<dt><b>dispatch_path()</b></dt> 
<dd>The <b>dispatch_path()</b> method is not supported. The alternative is to reference &quot;$env-&gt;{PATH_INFO}&quot; which is available per the PSGI spec.</dd> 
<dt><b>handler()</b></dt> 
<dd>This provided an Apache-specific handler. Other PSGI components like Plack::Handler::Apache2 provide Apache handlers now instead.</dd> 
<dt><b>_http_method()</b></dt> 
<dd>This method has been eliminated. Check &quot;$env-&gt;{REQUEST_METHOD}&quot; directly instead.</dd> 
<dt><b>_parse_path()</b></dt> 
<dd>The private <b>_parse_path()</b> method now accepts an additional argument, the PSGI $env hash.</dd> 
<dt><b>_run_app()</b></dt> 
<dd>The private <b>_run_app()</b> method now accepts an additional argument, the PSGI $env hash.</dd> 
<dt><b>_r()</b></dt> 
<dd>This method has been eliminated. It does not apply in PSGI.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CGI::Application, Apache::Dispatch</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright Michael Peters and Mark Stosberg 2008-2010, all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

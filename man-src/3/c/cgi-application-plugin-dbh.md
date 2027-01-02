---
title: "CGI::Application::Plugin::DBH(3)"
name: "cgi-application-plugin-dbh"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-application-plugin-dbh/"
description: "CGI::Application::Plugin::DBH – Easy DBI access from CGI::Application"
---

<p>CGI::Application::Plugin::DBH – Easy DBI access from CGI::Application</p> <h2>VERSION</h2>
<p>version 4.04</p> <h2>SYNOPSIS</h2>
<pre><code> use CGI::Application::Plugin::DBH (qw/dbh_config dbh/);
 sub cgiapp_init  {
    my $self = shift;
    # use the same args as DBI-&gt;connect();
    $self-&gt;dbh_config($data_source, $username, $auth, \%attr);
    # or to use more than one dbh
    $self-&gt;dbh_config('my_handle',
            [ $data_source, $user, $auth, \%attr ]);
    $self-&gt;dbh_config('my_other_handle',
            [ $data_source, $user, $auth, \%attr ]);
 }
 sub my_run_mode {
    my $self = shift;
    my $date = $self-&gt;dbh-&gt;selectrow_array("SELECT CURRENT_DATE");
    # again with a named handle
    $date = $self-&gt;dbh('my_handle')-&gt;selectrow_array("SELECT CURRENT_DATE");
    # OR ...
    my $dbh = $self-&gt;dbh;
    # again with a named handle
    $dbh = $self-&gt;dbh('my_other_handle');
    my $date = $dbh-&gt;selectrow_array("SELECT CURRENT_DATE");
 }</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Application::Plugin::DBH adds easy access to a DBI database handle to your CGI::Application modules. Lazy loading is used to prevent a database connection from being made if the &quot;dbh&quot; method is not called during the request. In other words, the database connection is not created until it is actually needed.</p> <h2>METHODS</h2> <h3><b>dbh()</b></h3>
<pre> my $date = $self-&gt;dbh-&gt;selectrow_array(&quot;SELECT CURRENT_DATE&quot;);
 # again with a named handle
 $date = $self-&gt;dbh('my_handle')-&gt;selectrow_array(&quot;SELECT CURRENT_DATE&quot;);
 # OR ...
 my $dbh = $self-&gt;dbh;
 # again with a named handle
 $dbh = $self-&gt;dbh('my_other_handle');
 my $date = $dbh-&gt;selectrow_array(&quot;SELECT CURRENT_DATE&quot;);
</pre>
<p>This method will return the current DBI database handle. The database handle is created on the first call to this method, and any subsequent calls will return the same handle.</p> <h3><b>dbh_config()</b></h3>
<pre> sub cgiapp_init  {
    my $self = shift;
    # use the same args as DBI-&gt;connect();
    $self-&gt;dbh_config($data_source, $username, $auth, \%attr);
    # or to use more than one dbh
    $self-&gt;dbh_config('my_handle',
            [ $data_source, $user, $auth, \%attr ]);
    $self-&gt;dbh_config('my_other_handle',
            [ $data_source, $user, $auth, \%attr ]);
    # ...or use some existing handle you have
    $self-&gt;dbh_config($DBH);
    $self-&gt;dbh_config('my_handle', $DBH);   # this works too
    # Use a callback to create your owh handle that is still lazy loaded
    $self-&gt;dbh_config(sub { DBI-&gt;connect_cached(); });
 }
</pre>
<p>Used to provide your DBI connection parameters. You can either pass in an existing DBI database handle, or provide the usual parameters used for DBI-&gt;<b>connect()</b>.</p>
<p>The recommended place to call &quot;dbh_config&quot; is in the &quot;cgiapp_init&quot; stage of CGI::Application. If this method is called after the database handle has already been accessed, then it will die with an error message.</p>
<p><i>Automatic configuration using CGI::App instance parameters</i></p>
<p>An alternative to explicitly calling &quot;dbh_config&quot; in your application is to rely on the presence of specific instance parameters that allow the plugin to configure itself.</p>
<p>If you set the CGI::App parameter &quot;::Plugin::DBH::dbh_config&quot; to an array reference the contents of that array will be used as parameters to &quot;dbh_config&quot; (if it has not been explicitly called before).</p>
<p>The code in the synopsis can be rewritten as</p>

<pre>  use CGI::Application::Plugin::DBH (qw/dbh/);
    # no longer a need to import dbh_config
  sub cgiapp_init  {
     # you do not need to do anything here
  }
  sub my_run_mode {
    # this part stays unchanged
    ....
  }
</pre>
<p>and in the instance script ( or instance configuration file, if you have)</p>

<pre>   $app-&gt;param('::Plugin::DBH::dbh_config' =&gt;
        [ $data_source, $username, $auth, \%attr ] );
</pre>
<p>If you want to configure more than one handle, set up a hash with the handle names as keys:</p>

<pre>    $app-&gt;param('::Plugin::DBH::dbh_config' =&gt;
        { my_handle =&gt; [ $data_source, $username, $auth, \%attr ] ,
          my_other_handle =&gt; [ $data_source, $username, $auth, \%attr ]
        }  );
</pre>
<p><i>Automatic configuration with DBI environment variables</i></p>
<p>If you do not set any parameters, and do not call &quot;dbh_config&quot;, this plugin checks to see if you set the DBI environment variable &quot;DBI_DSN&quot;. If present, this DSN will be used for the default handle. Note that the DBI documentation does not encourage using this method (especially in the context of web applications), that you will most likely have to also set &quot;DBI_USER&quot; and &quot;DBI_PASS&quot;, and that this can only be used for the default handle.</p> <h3><b>dbh_default_name()</b></h3>
<pre> sub my_runmode {
    my $self = shift;
    my $old_handle_name = $self-&gt;dbh_default_name('my_handle');
    $self-&gt;some_legacy_code();  # some_legacy_code() will get &quot;my_handle&quot;
                                # when it calls $self-&gt;dbh() without parameters
    $self-&gt;dbh_default_name($old_handle_name);    # Return to normal.
 }
</pre>
<p>Can be used to alter the name of the handle that is returned by <b>dbh()</b> when called with no parameters. It can even be used to alter the name used for the unnamed handle if called before <b>dbh_config()</b>.</p>
<p>Using this method is completely optional. If you don't have a use for it don't use it. Internally the handle name &quot;__cgi_application_plugin_dbh&quot; is used to keep track of the unnamed handle unless it is changed by <b>dbh_default_name()</b> before a call to <b>dbh_config()</b> without a name parameter.</p> <h2>SEE ALSO</h2>
<p>Ima::DBI is similar, but has much more complexity and features.</p>
<p>CGI::Application, DBI, CGI::Application::Plugin::ValidateRM</p> <h2>AUTHOR</h2>
<p>Mark Stosberg &lt;mark@stosberg.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Mark Stosberg.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

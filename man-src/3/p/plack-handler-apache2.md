---
title: "Plack::Handler::Apache2(3)"
name: "plack-handler-apache2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-apache2/"
description: "Plack::Handler::Apache2 – Apache 2.0 mod_perl handler to run PSGI application"
---

<p>Plack::Handler::Apache2 – Apache 2.0 mod_perl handler to run PSGI application</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your httpd.conf
  &lt;Location /&gt;
  SetHandler perl-script
  PerlResponseHandler Plack::Handler::Apache2
  PerlSetVar psgi_app /path/to/app.psgi
  &lt;/Location&gt;
  # Optionally preload your apps in startup
  PerlPostConfigRequire /etc/httpd/startup.pl</code></pre><p>See "STARTUP FILE" for more details on writing a "startup.pl".</p><h2>DESCRIPTION</h2>
<p>This is a mod_perl handler module to run any PSGI application with mod_perl on Apache 2.x.</p>
<p>If you want to run PSGI applications <i>behind</i> Apache instead of using mod_perl, see Plack::Handler::FCGI to run with FastCGI, or use standalone HTTP servers such as Starman or Starlet proxied with mod_proxy.</p> <h2>CREATING CUSTOM HANDLER</h2>
<p>If you want to create a custom handler that loads or creates PSGI applications using other means than loading from &quot;.psgi&quot; files, you can create your own handler class and use &quot;call_app&quot; class method to run your application.</p>

<pre>  package My::ModPerl::Handler;
  use Plack::Handler::Apache2;
  sub get_app {
    # magic!
  }
  sub handler {
    my $r = shift;
    my $app = get_app();
    Plack::Handler::Apache2-&gt;call_app($r, $app);
  }
</pre> <h2>STARTUP FILE</h2>
<p>Here is an example &quot;startup.pl&quot; to preload PSGI applications:</p>

<pre>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Apache2::ServerUtil ();
    BEGIN {
        return unless Apache2::ServerUtil::restart_count() &gt; 1;
        require lib;
        lib-&gt;import('/path/to/my/perl/libs');
        require Plack::Handler::Apache2;
        my @psgis = ('/path/to/app1.psgi', '/path/to/app2.psgi');
        foreach my $psgi (@psgis) {
            Plack::Handler::Apache2-&gt;preload($psgi);
        }
    }
    1; # file must return true!
</pre>
<p>See &lt;http://perl.apache.org/docs/2.0/user/handlers/server.html#Startup_File&gt; for general information on the &quot;startup.pl&quot; file for preloading perl modules and your apps.</p>
<p>Some things to keep in mind when writing this file:</p>
<ul> <li>multiple init phases <p>You have to check that &quot;restart_count&quot; in Apache2::ServerUtil is &quot;&gt; 1&quot;, otherwise your app will load twice and the env vars you set with PerlSetEnv &lt;http://perl.apache.org/docs/2.0/user/config/config.html#C_PerlSetEnv_&gt; will not be available when your app is loading the first time.</p> <p>Use the example above as a template.</p> </li> <li>@INC <p>The &quot;startup.pl&quot; file is a good place to add entries to your @INC. Use lib to add entries, they can be in your app or &quot;.psgi&quot; as well, but if your modules are in a local::lib or some such, you will need to add the path for anything to load.</p> <p>Alternately, if you follow the example above, you can use:</p>  <pre>    PerlSetEnv PERL5LIB /some/path
    </pre> <p>or</p>  <pre>    PerlSwitches -I/some/path
    </pre> <p>in your &quot;httpd.conf&quot;, which will also work.</p> </li> <li>loading errors <p>Any exceptions thrown in your &quot;startup.pl&quot; will stop Apache from starting at all.</p> <p>You probably don't want a stray syntax error to bring your whole server down in a shared or development environment, in which case it's a good idea to wrap the &quot;preload&quot; call in an eval, using something like this:</p>  <pre>    require Plack::Handler::Apache2;
    my @psgis = ('/path/to/app1.psgi', '/path/to/app2.psgi');
    foreach my $psgi (@psgis) {
        eval {
            Plack::Handler::Apache2-&gt;preload($psgi); 1;
        } or do {
            my $error = $@ || 'Unknown Error';
            # STDERR goes to the error_log
            print STDERR &quot;Failed to load psgi '$psgi': $error\n&quot;;
        };
    }
    </pre> </li> <li>dynamically loaded modules <p>Some modules load their dependencies at runtime via e.g. Class::Load. These modules will not get preloaded into your parent process by just including the app/module you are using.</p> <p>As an optimization, you can dump %INC from a request to see if you are using any such modules and preload them in your &quot;startup.pl&quot;.</p> <p>Another method is dumping the difference between the %INC on process start and process exit. You can use something like this to accomplish this:</p>  <pre>    my $start_inc = { %INC };
    END {
        my @m;
        foreach my $m (keys %INC) {
            push @m, $m unless exists $start_inc-&gt;{$m};
        }
        if (@m) {
            # STDERR goes to the error_log
            print STDERR &quot;The following modules need to be preloaded:\n&quot;;
            print STDERR &quot;$_\n&quot; for @m;
        }
    }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>CONTRIBUTORS</h2>
<p>Paul Driver</p>
<p>Ævar Arnfjörð Bjarmason</p>
<p>Rafael Kitover</p> <h2>SEE ALSO</h2>
<p>Plack</p>

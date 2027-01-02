---
title: "RunApp(3)"
name: "runapp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runapp/"
description: "RunApp – A generic module to run web-applications"
---

<p>RunApp – A generic module to run web-applications</p> <h2>SYNOPSIS</h2>
<pre><code> use RunApp '-chdir';
 use RunApp;
 use RunApp::Apache;
 my $cmd = shift || 'development';
 my $config = { var =&gt; 'value', app_apache =&gt; { var_for_apache =&gt; 'value'} };
 RunApp-&gt;new (app_apache =&gt; RunApp::Apache-&gt;new
                    (root =&gt; catfile (cwd, $_),
                     httpd =&gt; '/path/to/httpd'),
              my_daemon =&gt; RunApp::Control::AppControl-&gt;new
                    (binary =&gt; '/path/to/daemon',
                     args =&gt; ['--daemon'],
                     pidfile =&gt; '/path/to/daemon.pid',
                    )
                 )-&gt;$cmd ($config);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;RunApp&quot; streamlines the process for configuring applications that requires one or more web servers and/or other daemons, during development or deployment.</p>
<p>It builds the config files required by the services from the $config hash, such as apache's httpd.conf.</p> <h2>OPTIONS</h2>
<pre> use RunApp '-chdir';
 use RunApp qw(-chdir ..);
</pre>
<p>This will cause the your script to &quot;chdir&quot; to the base directory. If it's a symbolic link it will be resolved and you will be in the directory of where the original script is. The &quot;lib&quot; directory will be added into @INC, and you can use the modules in that path.</p>
<p>It also takes an optional relative path if want the script to chdir to somewhere else.</p>
<p>This makes it possible for symlinking the your runapp script into system's rc.d startup directory.</p> <h2>CONSTRUCTOR</h2> <h3>new (@services)</h3>
<p>@services is actually an hash, with keys being the name of the service, and values being &quot;RunApp::Control&quot; objects. Use an array instead of a hash here to retain the order of dispatching.</p>
<p>The names are used to pick config from the hash, which will be flatten into top level of the config hash, when running &quot;build&quot; for the each service.</p> <h2>METHODS</h2> <h3>$self-&gt;development ($conf)</h3>
<p>Runs &quot;build&quot; and &quot;start&quot;, and then waits for SIGINT to &lt;stop&gt; the servers.</p> <h2>AUTOLOAD</h2>
<p>All other methods are dispatched to the &quot;RunApp::Control&quot; objects in the order called in CONSTRUCTOR. Note that this is done with RunApp::Control dispatching to the &quot;dispatch&quot; method.</p> <h2>SEE ALSO</h2>
<p>RunApp::Apache, RunApp::Control::AppControl, App::Control</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p>
<p>Refactored from works by Leon Brocard &lt;acme@astray.com&gt; and Tom Insam &lt;tinsam@fotango.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-5, Fotango Ltd.</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

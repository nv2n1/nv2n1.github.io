---
title: "FCGI::Engine::Manager(3)"
name: "fcgi-engine-manager"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-manager/"
description: "FCGI::Engine::Manager – Manage multiple FCGI::Engine instances"
---

<p>FCGI::Engine::Manager – Manage multiple FCGI::Engine instances</p> <h2>SYNOPSIS</h2>
<pre><code>  #!/usr/bin/perl
  my $m = FCGI::Engine::Manager-&gt;new(
      conf =&gt; 'conf/my_app_conf.yml'
  );
  my ($command, $server_name) = @ARGV;
  $m-&gt;start($server_name)        if $command eq 'start';
  $m-&gt;stop($server_name)         if $command eq 'stop';
  $m-&gt;restart($server_name)      if $command eq 'restart';
  $m-&gt;graceful($server_name)     if $command eq 'graceful';
  print $m-&gt;status($server_name) if $command eq 'status';
  # on the command line
  perl all_my_fcgi_backends.pl start
  perl all_my_fcgi_backends.pl stop
  perl all_my_fcgi_backends.pl restart foo.server
  # etc ...</code></pre><h2>DESCRIPTION</h2>
<p>This module handles multiple FCGI::Engine instances for you, it can start, stop and provide basic status info. It is configurable using Config::Any, but only really the YAML format has been tested.</p> <h3>Use with Catalyst</h3>
<p>Since FCGI::Engine is pretty much compatible with Catalyst::Engine::FastCGI, this module can also be used to manage your Catalyst::Engine::FastCGI based apps as well as your FCGI::Engine based apps.</p> <h3>Use with Plack</h3>
<p>Plack support is provided via the FCGI::Engine::Manager::Server::Plackup module. All that is required is setting the &quot;server_class&quot; parameter in the configuarion and it will Just Work.</p> <h2>EXAMPLE CONFIGURATION</h2>
<p>Here is an example configuration in YAML, it should be noted that the options for each server are basically the constructor params to FCGI::Engine::Manager::Server and are passed verbatim to it. This means that if you subclass FCGI::Engine::Manager::Server and set the &quot;server_class:&quot; option appropriately, it should pass any new options you added to your subclass automatically. The third server in the list shows exactly how this is used with a Plack application.</p>

<pre>  ---
  - name:            &quot;foo.server&quot;
    server_class:    &quot;FCGI::Engine::Manager::Server&quot;
    scriptname:      &quot;t/scripts/foo.pl&quot;
    nproc:            1
    pidfile:         &quot;/tmp/foo.pid&quot;
    socket:          &quot;/tmp/foo.socket&quot;
    additional_args: [ &quot;-I&quot;, &quot;lib/&quot; ]
  - name:       &quot;bar.server&quot;
    scriptname: &quot;t/scripts/bar.pl&quot;
    nproc:       1
    pidfile:    &quot;/tmp/bar.pid&quot;
    socket:     &quot;/tmp/bar.socket&quot;
  - name:            &quot;baz.server&quot;
    server_class:    &quot;FCGI::Engine::Manager::Server::Plackup&quot;
    scriptname:      &quot;t/scripts/baz.psgi&quot; # the .psgi file
    nproc:            1
    pidfile:         &quot;/tmp/baz.pid&quot;
    socket:          &quot;/tmp/baz.socket&quot;
    additional_args: [ &quot;-E&quot;, &quot;production&quot; ] # plackup specific option
</pre> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

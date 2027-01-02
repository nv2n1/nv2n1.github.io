---
title: "FCGI::Engine(3)"
name: "fcgi-engine"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine/"
description: "FCGI::Engine – A flexible engine for running FCGI-based applications"
---

<p>FCGI::Engine – A flexible engine for running FCGI-based applications</p> <h2>SYNOPSIS</h2>
<pre><code>  # in scripts/my_web_app_fcgi.pl
  use strict;
  use warnings;
  use FCGI::Engine;
  FCGI::Engine-&gt;new_with_options(
      handler_class  =&gt; 'My::Web::Application',
      handler_method =&gt; 'run',
      pre_fork_init  =&gt; sub {
          require('my_web_app_startup.pl');
      }
  )-&gt;run;
  # run as normal FCGI script
  perl scripts/my_web_app_fcgi.pl
  # run as standalone FCGI server
  perl scripts/my_web_app_fcgi.pl --nproc 10 --pidfile /tmp/my_app.pid \
                                  --listen /tmp/my_app.socket --daemon
  # see also FCGI::Engine::Manager for managing
  # multiple FastCGI backends under one script</code></pre><h2>DESCRIPTION</h2>
<p>This module helps manage FCGI based web applications by providing a wrapper which handles most of the low-level FCGI details for you. It can run FCGI programs as simple scripts or as full standalone socket based servers who are managed by FCGI::Engine::ProcManager.</p>
<p>The code is largely based (*cough* stolen *cough*) on the Catalyst::Engine::FastCGI module, and provides a command line interface which is compatible with that module. But of course it does not require Catalyst or anything Catalyst related. So you can use this module with your CGI::Application-based web application or any other Random::Web::Framework-based web app.</p> <h3>Using with Catalyst, Plack or other web frameworks</h3>
<p>This module (FCGI::Engine) is <b>not</b> a replacement for Catalyst::Engine::FastCGI but instead the FCGI::Engine::Manager (and all it's configuration tools) can be used to manager Catalyst apps as well as FCGI::Engine based applications. For example, at work we have an application which has 6 different FCGI backends running. Three of them use an ancient in-house web framework with simple FCGI::Engine wrappers, one which uses CGI::Application and an FCGI::Engine wrapper and then two Catalyst applications. They all happily and peacefully coexist and are all managed with the same FCGI::Engine::Manager script.</p>
<p>As of version 0.11 we now have Plack/PSGI applications support via the FCGI::Engine::Manager::Server::Plackup module. See that module for more information about how it can be used.</p> <h3>Note about CGI.pm usage</h3>
<p>This module uses CGI::Simple as a sane replacement for CGI.pm, it will pass in a CGI::Simple instance to your chosen &quot;handler_method&quot; for you, so there is no need to create your own instance of it. There have been a few cases from users who have had bad interactions with CGI.pm and the instance of CGI::Simple we create for you, so before you spend hours looking for bugs in your app, check for this first instead.</p>
<p>If you want to change this behavior and not use CGI::Simple then you can override this using the &quot;handler_args_builder&quot; option, see the docs on that below for more details.</p> <h2>CAVEAT</h2>
<p>This module is *NIX <b>only</b>, it definitely does not work on Windows and I have no intention of making it do so. Sorry.</p> <h2>PARAMETERS</h2> <h3>Command Line</h3>
<p>This module uses MooseX::Getopt for command line parameter handling and validation.</p>
<p>All parameters are currently optional, but some parameters depend on one another.</p>
<dl> 
<dt><i>--listen -l</i></dt> 
<dd>This should be a file path where the unix domain socket file should live. If this parameter is specified, then you <b>must</b> also specify a location for the pidfile.</dd> 
<dt><i>--nproc -n</i></dt> 
<dd>This should be an integer specifying the number of FCGI processes that FCGI::Engine::ProcManager should start up. The default is 1.</dd> 
<dt><i>--pidfile -p</i></dt> 
<dd>This should be a file path where your pidfile should live. This parameter is only used if the <i>listen</i> parameter is specified.</dd> 
<dt><i>--daemon -d</i></dt> 
<dd>This is a boolean parameter and has no argument, it is either used or not. It determines if the script should daemonize itself. This parameter only used if the <i>listen</i> parameter is specified.</dd> 
<dt><i>--manager -m</i></dt> 
<dd>This allows you to pass the name of a FCGI::ProcManager subclass to use. The default is to use FCGI::Engine::ProcManager, and any value passed to this parameter <b>must</b> be a subclass of FCGI::ProcManager.</dd>
</dl> <h3>Constructor</h3>
<p>In addition to the command line parameters, there are a couple parameters that the constructor expects.</p>
<dl> 
<dt><i>handler_class</i></dt> 
<dd>This is expected to be a class name, which will be used inside the request loop to dispatch your web application.</dd> 
<dt><i>handler_method</i></dt> 
<dd>This is the class method to be called on the <i>handler_class</i> to server as a dispatch entry point to your web application. It will default to &quot;handler&quot;.</dd> 
<dt><i>handler_args_builder</i></dt> 
<dd>This must be a CODE ref that when called produces the arguments to pass to the <i>handler_method</i>. It defaults to a sub which returns a CGI::Simple object.</dd> 
<dt><i>pre_fork_init</i></dt> 
<dd>This is an optional CODE reference which will be executed prior to the request loop, and in a multi-proc context, prior to any forking (so as to take advantage of OS COW features).</dd>
</dl> <h2>METHODS</h2> <h3>Command Line Related</h3>
<dl> 
<dt><b>listen</b></dt> 
<dd>Returns the value passed on the command line with <i>--listen</i>. This will return a Path::Class::File object.</dd> 
<dt><b>is_listening</b></dt> 
<dd>A predicate used to determine if the <i>--listen</i> parameter was specified.</dd> 
<dt><b>nproc</b></dt> 
<dd>Returns the value passed on the command line with <i>--nproc</i>.</dd> 
<dt><b>pidfile</b></dt> 
<dd>Returns the value passed on the command line with <i>--pidfile</i>. This will return a Path::Class::File object.</dd> 
<dt><b>has_pidfile</b></dt> 
<dd>A predicate used to determine if the <i>--pidfile</i> parameter was specified.</dd> 
<dt><b>detach</b></dt> 
<dd>Returns the value passed on the command line with <i>--daemon</i>.</dd> 
<dt><b>should_detach</b></dt> 
<dd>A predicate used to determine if the <i>--daemon</i> parameter was specified.</dd> 
<dt><b>manager</b></dt> 
<dd>Returns the value passed on the command line with <i>--manager</i>.</dd>
</dl> <h3>Inspection</h3>
<dl> 
<dt><b>has_pre_fork_init</b></dt> 
<dd>A predicate telling you if anything was passed to the <i>pre_fork_init</i> constructor parameter.</dd>
</dl> <h3>Important Stuff</h3>
<dl> 
<dt><b>run (%addtional_options)</b></dt> 
<dd>Call this to start the show. <p>It passes the %addtional_options arguments to both the &quot;pre_fork_init&quot; sub and as constructor args to the &quot;proc_manager&quot;.</p> </dd>
</dl> <h3>Other Stuff</h3>
<dl> 
<dt><b>BUILD</b></dt> 
<dd>This is the Moose BUILD method, it checks some of our parameters to be sure all is sane.</dd> 
<dt><b>meta</b></dt> 
<dd>This returns the Moose metaclass assocaited with this class.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Catalyst::Engine::FastCGI</dt> 
<dd>I took all the guts of that module and squished them around a bit and stuffed them in here.</dd> 
<dt>MooseX::Getopt</dt> 
 
<dt>FCGI::ProcManager</dt> 
<dd>I refactored this module and renamed it FCGI::Engine::ProcManager, which is now included in this distro.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p>
<p>Contributions from:</p>
<p>Marcus Ramberg</p>
<p>Bradley C. Bailey</p>
<p>Brian Cassidy</p>
<p>Johannes Plunien</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

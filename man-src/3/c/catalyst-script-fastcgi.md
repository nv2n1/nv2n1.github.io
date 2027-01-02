---
title: "Catalyst::Script::FastCGI(3)"
name: "catalyst-script-fastcgi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-script-fastcgi/"
description: "Catalyst::Script::FastCGI – The FastCGI Catalyst Script"
---

<p>Catalyst::Script::FastCGI – The FastCGI Catalyst Script</p> <h2>SYNOPSIS</h2>
<pre><code>  myapp_fastcgi.pl [options]
 Options:
   -? --help       display this help and exits
   -l --listen     Socket path to listen on
                   (defaults to standard input)
                   can be HOST:PORT, :PORT or a
                   filesystem path
   -n --nproc      specify number of processes to keep
                   to serve requests (defaults to 1,
                   requires -listen)
   -p --pidfile    specify filename for pid file
                   (requires -listen)
   -d --daemon     daemonize (requires -listen)
   -M --manager    specify alternate process manager
                   (FCGI::ProcManager sub-class)
                   or empty string to disable
   -e --keeperr    send error messages to STDOUT, not
                   to the webserver
      --proc_title set the process title</code></pre><h2>DESCRIPTION</h2>
<p>Run a Catalyst application as fastcgi.</p> <h2>SEE ALSO</h2>
<p>Catalyst::ScriptRunner</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

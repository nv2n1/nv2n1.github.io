---
title: "Catalyst::Script::Server(3)"
name: "catalyst-script-server"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-script-server/"
description: "Catalyst::Script::Server – Catalyst test server"
---

<p>Catalyst::Script::Server – Catalyst test server</p> <h2>SYNOPSIS</h2>
<pre><code> myapp_server.pl [options]
 Options:
   -d     --debug          force debug mode
   -f     --fork           handle each request in a new process
                      (defaults to false)
          --help           display this help and exits
   -h     --host           host (defaults to all)
   -p     --port           port (defaults to 3000)
   -k     --keepalive      enable keep-alive connections
   -r     --restart        restart when files get modified
                       (defaults to false)
   --rd   --restart_delay  delay between file checks
                      (ignored if you have Linux::Inotify2 installed)
   --rr   --restart_regex  regex match files that trigger
                      a restart when modified
                      (defaults to '\.yml$|\.yaml$|\.conf|\.pm$')
   --rdir --restart_directory  the directory to search for
                      modified files, can be set multiple times
                      (defaults to '[SCRIPT_DIR]/..')
   --sym  --follow_symlinks   follow symlinks in search directories
                      (defaults to false. this is a no-op on Win32)
   --bg   --background        run the process in the background
   --pid  --pidfile           specify filename for pid file
 See also:
   perldoc Catalyst::Manual
   perldoc Catalyst::Manual::Intro</code></pre><h2>DESCRIPTION</h2>
<p>Run a Catalyst test server for this application.</p> <h2>SEE ALSO</h2>
<p>Catalyst::ScriptRunner</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

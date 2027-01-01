---
title: "morbo(1)"
name: "morbo"
section: "1"
letter: "m"
url: "/docs/linux/man/1-morbo/"
description: "morbo – Morbo HTTP and WebSocket development server"
---

<p>morbo – Morbo HTTP and WebSocket development server</p> <h2>SYNOPSIS</h2>
<pre><code>  Usage: morbo [OPTIONS] [APPLICATION]
    morbo ./script/my_app
    morbo ./myapp.pl
    morbo -m production -l https://*:443 -l http://[::]:3000 ./myapp.pl
    morbo -l 'https://*:443?cert=./server.crt&amp;key=./server.key' ./myapp.pl
    morbo -w /usr/local/lib -w public -w myapp.conf ./myapp.pl
  Options:
    -b, --backend &lt;name&gt;           Morbo backend to use for reloading, defaults
                                   to "Poll"
    -h, --help                     Show this message
    -l, --listen &lt;location&gt;        One or more locations you want to listen on,
                                   defaults to the value of MOJO_LISTEN or
                                   "http://*:3000"
    -m, --mode &lt;name&gt;              Operating mode for your application,
                                   defaults to the value of
                                   MOJO_MODE/PLACK_ENV or "development"
    -v, --verbose                  Print details about what files changed to
                                   STDOUT
    -w, --watch &lt;directory/file&gt;   One or more directories and files to watch
                                   for changes, defaults to the application
                                   script as well as the "lib" and "templates"
                                   directories in the current working
                                   directory</code></pre><h2>DESCRIPTION</h2>
<p>Start Mojolicious and Mojolicious::Lite applications with the Mojo::Server::Morbo web server.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>

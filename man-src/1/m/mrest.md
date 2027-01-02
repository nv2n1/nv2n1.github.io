---
title: "mrest(1)"
name: "mrest"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrest/"
description: "mrest – Web::MREST server startup script"
---

<p>mrest – Web::MREST server startup script</p> <h2>SYNOPSIS</h2>
<p>Possible invocations (any options after "--" are parsed by Plack::Runner: basically, they can be anything accepted by "plackup":</p><pre><code>    $ mrest --distro My-Distro --module My::Module
    $ mrest -d My::Distro -m My::Module
    $ mrest --distro My-Distro --module My::Module --sitedir /etc/my-module
    $ mrest -d My::Distro -m My::Module -s /etc/my-module
    $ mrest -- --server Starman
    $ mrest --help</code></pre><h2>DESCRIPTION</h2>
<p>Run this script from the bash prompt to start the server.</p> <h2>PASSING OPTIONS TO PLACK</h2>
<p>This script starts the server by instantiates a Plack::Runner object and calling its &quot;run&quot; method. Before doing that, it calls the &quot;parse_options&quot; method with @ARGV as its argument. However, the script does so <b>after</b> parsing its own options. Options intended to be parsed by Plack::Runner should be placed at the end of the command line, preceded by &quot;--&quot;.</p> <h2>DEBUGGING OPTIONS</h2>
<p>You can include an &quot;--early-debug&quot; option on the command line, with the name of a file in which Web::MREST will capture &quot;early&quot; log messages -- i.e. all log messages generated before the &quot;official&quot; MREST log file (i.e. the one defined in the site parameters) is known.</p>

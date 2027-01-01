---
title: "Log::Message::Config(3)"
name: "log-message-config"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-message-config/"
description: "Log::Message::Config – Configuration options for Log::Message"
---

<p>Log::Message::Config – Configuration options for Log::Message</p> <h2>SYNOPSIS</h2>
<pre><code>    # This module is implicitly used by Log::Message to create a config
    # which it uses to log messages.
    # For the options you can pass, see the C&lt;Log::Message new()&gt; method.
    # Below is a sample of a config file you could use
    # comments are denoted by a single '#'
    # use a shared stack, or have a private instance?
    # if none provided, set to '0',
    private = 1
    # do not be verbose
    verbose = 0
    # default tag to set on new items
    # if none provided, set to 'NONE'
    tag = SOME TAG
    # default level to handle items
    # if none provided, set to 'log'
    level = carp
    # extra files to include
    # if none provided, no files are auto included
    include = mylib.pl
    include = ../my/other/lib.pl
    # automatically delete items
    # when you retrieve them from the stack?
    # if none provided, set to '0'
    remove = 1
    # retrieve errors in chronological order, or not?
    # if none provided, set to '1'
    chrono = 0</code></pre><h2>DESCRIPTION</h2>
<p>Log::Message::Config provides a standardized config object for Log::Message objects.</p>
<p>It can either read options as perl arguments, or as a config file. See the Log::Message manpage for more information about what arguments are valid, and see the Synopsis for an example config file you can use</p> <h2>SEE ALSO</h2>
<p>Log::Message, Log::Message::Item, Log::Message::Handlers</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>Acknowledgements</h2>
<p>Thanks to Ann Barcomb for her suggestions.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2002 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>

---
title: "CPANPLUS::Shell::Default::Plugins::Remote(3)"
name: "cpanplus-shell-default-plugins-remote"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell-default-plugins-remote/"
description: "CPANPLUS::Shell::Default::Plugins::Remote – connect to a remote CPANPLUS"
---

<p>CPANPLUS::Shell::Default::Plugins::Remote – connect to a remote CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    CPAN Terminal&gt; /connect localhost 1337 --user=foo --pass=bar
    ...
    CPAN Terminal@localhost&gt; /disconnect</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;CPANPLUS::Shell::Default&quot; plugin that allows you to connect to a machine running an instance of &quot;CPANPLUS::Daemon&quot;, allowing remote usage of the &quot;CPANPLUS Shell&quot;.</p>
<p>A sample session, updating all modules on a remote machine, might look like this:</p>

<pre>    CPAN Terminal&gt; /connect --user=my_user --pass=secret localhost 1337
    Connection accepted
    Successfully connected to 'localhost' on port '11337'
    Note that no output will appear until a command has completed
    -- this may take a while
    CPAN Terminal@localhost&gt; o; i *
    [....]
    CPAN Terminal@localhost&gt; /disconnect
    CPAN Terminal&gt;
</pre> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Default, CPANPLUS::Shell, cpanp</p>

---
title: "CPANPLUS::Shell::Default::Plugins::Source(3)"
name: "cpanplus-shell-default-plugins-source"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell-default-plugins-source/"
description: "CPANPLUS::Shell::Default::Plugins::Source – read in CPANPLUS commands"
---

<p>CPANPLUS::Shell::Default::Plugins::Source – read in CPANPLUS commands</p> <h2>SYNOPSIS</h2>
<pre><code>    CPAN Terminal&gt; /source /tmp/list_of_commands /tmp/more_commands</code></pre><h2>DESCRIPTION</h2>
<p>This is a &quot;CPANPLUS::Shell::Default&quot; plugin that works just like your unix shells <b><a href="/docs/linux/man/1-source/">source</a></b>(1) command; it reads in a file that has commands in it to execute, and then executes them.</p>
<p>A sample file might look like this:</p>

<pre>    # first, update all the source files
    x --update_source
    # find all of my modules that are on the CPAN
    # test them, and store the error log
    a ^KANE$'
    t *
    p /home/kane/cpan-autotest/log
    # and inform us we're good to go
    ! print &quot;Autotest complete, log stored; please enter your commands!&quot;
</pre>
<p>Note how empty lines, and lines starting with a '#' are being skipped in the execution.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Default, CPANPLUS::Shell, cpanp</p>

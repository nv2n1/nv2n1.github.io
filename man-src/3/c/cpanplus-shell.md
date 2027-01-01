---
title: "CPANPLUS::Shell(3)"
name: "cpanplus-shell"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell/"
description: "CPANPLUS::Shell – base class for CPANPLUS shells"
---

<p>CPANPLUS::Shell – base class for CPANPLUS shells</p> <h2>SYNOPSIS</h2>
<pre><code>    use CPANPLUS::Shell;             # load the shell indicated by your
                                     # config -- defaults to
                                     # CPANPLUS::Shell::Default
    use CPANPLUS::Shell qw[Classic]  # load CPANPLUS::Shell::Classic;
    my $ui      = CPANPLUS::Shell-&gt;new();
    my $name    = $ui-&gt;which;        # Find out what shell you loaded
    $ui-&gt;shell;                      # run the ui shell</code></pre><h2>DESCRIPTION</h2>
<p>This module is the generic loading (and base class) for all &quot;CPANPLUS&quot; shells. Through this module you can load any installed &quot;CPANPLUS&quot; shell.</p>
<p>Just about all the functionality is provided by the shell that you have loaded, and not by this class (which merely functions as a generic loading class), so please consult the documentation of your shell of choice.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Default, CPANPLUS::Shell::Classic, cpanp</p>

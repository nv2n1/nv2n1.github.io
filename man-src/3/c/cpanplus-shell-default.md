---
title: "CPANPLUS::Shell::Default(3)"
name: "cpanplus-shell-default"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-shell-default/"
description: "CPANPLUS::Shell::Default – the default CPANPLUS shell"
---

<p>CPANPLUS::Shell::Default – the default CPANPLUS shell</p> <h2>SYNOPSIS</h2>
<pre><code>    ### loading the shell:
    $ cpanp                     # run 'cpanp' from the command line
    $ perl -MCPANPLUS -eshell   # load the shell from the command line
    use CPANPLUS::Shell qw[Default];        # load this shell via the API
                                            # always done via CPANPLUS::Shell
    my $ui = CPANPLUS::Shell-&gt;new;
    $ui-&gt;shell;                             # run the shell
    $ui-&gt;dispatch_on_input( input =&gt; 'x');  # update the source using the
                                            # dispatch method
    ### when in the shell:
    ### Note that all commands can also take options.
    ### Look at their underlying CPANPLUS::Backend methods to see
    ### what options those are.
    cpanp&gt; h                 # show help messages
    cpanp&gt; ?                 # show help messages
    cpanp&gt; m Acme            # find acme modules, allows regexes
    cpanp&gt; a KANE            # find modules by kane, allows regexes
    cpanp&gt; f Acme::Foo       # get a list of all releases of Acme::Foo
    cpanp&gt; i Acme::Foo       # install Acme::Foo
    cpanp&gt; i Acme-Foo-1.3    # install version 1.3 of Acme::Foo
    cpanp&gt; i &lt;URI&gt;           # install from URI, like ftp://foo.com/X.tgz
    cpanp&gt; i &lt;DIR&gt;           # install from an absolute or relative directory
    cpanp&gt; i 1 3..5          # install search results 1, 3, 4 and 5
    cpanp&gt; i *               # install all search results
    cpanp&gt; a KANE; i *;      # find modules by kane, install all results
    cpanp&gt; t Acme::Foo       # test Acme::Foo, without installing it
    cpanp&gt; u Acme::Foo       # uninstall Acme::Foo
    cpanp&gt; d Acme::Foo       # download Acme::Foo
    cpanp&gt; z Acme::Foo       # download &amp; extract Acme::Foo, then open a
                             # shell in the extraction directory
    cpanp&gt; c Acme::Foo       # get a list of test results for Acme::Foo
    cpanp&gt; l Acme::Foo       # view details about the Acme::Foo package
    cpanp&gt; r Acme::Foo       # view Acme::Foo's README file
    cpanp&gt; o                 # get a list of all installed modules that
                             # are out of date
    cpanp&gt; o 1..3            # list uptodateness from a previous search
    cpanp&gt; s conf            # show config settings
    cpanp&gt; s conf md5 1      # enable md5 checks
    cpanp&gt; s program         # show program settings
    cpanp&gt; s edit            # edit config file
    cpanp&gt; s reconfigure     # go through initial configuration again
    cpanp&gt; s selfupdate      # update your CPANPLUS install
    cpanp&gt; s save            # save config to disk
    cpanp&gt; s mirrors         # show currently selected mirrors
    cpanp&gt; ! [PERL CODE]     # execute the following perl code
    cpanp&gt; b                 # create an autobundle for this computers
                             # perl installation
    cpanp&gt; x                 # reload index files (purges cache)
    cpanp&gt; x --update_source # reload index files, get fresh source files
    cpanp&gt; p [FILE]          # print error stack (to a file)
    cpanp&gt; v                 # show the banner
    cpanp&gt; w                 # show last search results again
    cpanp&gt; q                 # quit the shell
    cpanp&gt; e                 # exit the shell and reload
    cpanp&gt; /plugins          # list available plugins
    cpanp&gt; /? PLUGIN         # list help test of &lt;PLUGIN&gt;
    ### common options:
    cpanp&gt; i ... --skiptest # skip tests
    cpanp&gt; i ... --force    # force all operations
    cpanp&gt; i ... --verbose  # run in verbose mode</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the default user interface to &quot;CPANPLUS&quot;. You can start it via the &quot;cpanp&quot; binary, or as detailed in the SYNOPSIS.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Shell::Classic, CPANPLUS::Shell, cpanp</p>

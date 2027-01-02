---
title: "cpan-outdated(1)"
name: "cpan-outdated"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpan-outdated/"
description: "cpan-outdated – detect outdated CPAN modules in your environment"
---

<p>cpan-outdated – detect outdated CPAN modules in your environment</p> <h2>SYNOPSIS</h2>
<pre><code>    # print a list of distributions that contain outdated modules
    % cpan-outdated
    # print a list of outdated modules in packages
    % cpan-outdated -p
    # verbose
    % cpan-outdated --verbose
    ?
    # ignore core modules (do not update dual life modules)
    % cpan-outdated --exclude-core
    # alternate mirrors
    % cpan-outdated --mirror file:///home/user/minicpan/
    # additional module path(same as cpanminus)
    % cpan-outdated -l extlib/
    % cpan-outdated -L extlib/
    # install with cpan
    % cpan-outdated | xargs cpan -i
    # install with cpanm
    % cpan-outdated    | cpanm
    % cpan-outdated -p | cpanm</code></pre><h2>DESCRIPTION</h2>
<p>This script prints a list of outdated CPAN modules on your machine.</p>
<p>This is the same feature as 'CPAN::Shell-&gt;r', but &quot;cpan-outdated&quot; is much faster and uses less memory.</p>
<p>This script can be integrated with the cpanm command.</p> <h2>PRINTING PACKAGES VS DISTRIBUTIONS</h2>
<p>This script by default prints the outdated distribution as in the CPAN distro format, i.e: &quot;A/AU/AUTHOR/Distribution-Name-0.10.tar.gz&quot; so you can pipe it into CPAN installers, but with the &quot;-p&quot; option it can be tweaked to print the module's package names.</p>
<p>If you wish to manage a set of modules separately from your system perl installation and not install newer versions of &quot;dual life modules&quot; that are distributed with perl, the &quot;--exclude-core&quot; option will make cpan-outdated ignore changes to core modules. Used with tools like cpanm and its &quot;-L --local-lib-contained&quot; and &quot;--self-contained&quot; options, this facilitates maintaining updates on standalone sets of modules.</p>
<p>For some tools, such as cpanm, installing from packages could be a bit more useful since you can track to see the old version number which you upgrade from.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p> <h2>LICENSE</h2>
<p>Copyright (C) 2009 Tokuhiro Matsuno.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPAN</p>
<p>App::cpanminus</p>
<p>If you want to see what's changed for modules that require upgrades, use cpan-listchanges</p>

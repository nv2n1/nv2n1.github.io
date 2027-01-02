---
title: "dpt-config(5)"
name: "dpt-config"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dpt-config/"
description: "dpt-config – dpt configuration"
---

<p>dpt-config – dpt configuration</p> <h2>DESCRIPTION</h2>
<p><b>dpt</b>(1) configuration lives in plain text files using POSIX shell syntax. The files are sourced by the tools, not parsed.</p> <h2>LOCATION</h2>
<p>Configuration files are looked for in the following locations, in order, and every found file is sourced by the script, later files possibly overriding the previous ones.</p>
<dl> 
<dt><i>~/.dpt.conf</i></dt> 
 
<dt><i>~/.config/dpt.conf</i></dt> 

</dl> <h2>TIPS &amp; TRICKS</h2> <h3>Run <b>dpt</b>(1) from git</h3>
<p>When bugs in <b>dpt</b>(1) are fixed or new features are implemented in git but not yet available in the uploaded version, you may want to run dpt and its sub-scripts from your local clone of the <b>pkg-perl-tools</b> repository. This can be done by setting the following variables in <i>.dpt.conf</i>:</p>

<pre>    # needed anyway, adjust path
    DPT_PACKAGES=~/src/pkg-perl/packages
    # specific for running from git
    DPT__SCRIPTS=$DPT_PACKAGES/pkg-perl-tools/scripts
    export PERL5LIB=$DPT_PACKAGES/pkg-perl-tools/lib
</pre> <h3>Storing tokens</h3>
<p>If you keep your configuration files in a (potentially) public git repository, you might be wary of sticking tokens like <i>DPT_GITHUB_OAUTH</i> or <i>DPT_SALSA_PRIVATE_TOKEN</i> in your <i>.dpt.conf</i>. As <i>.dpt.conf</i> is just a shell fragment which gets sourced, you can put those variables in a different file (and don't commit this one). E.g.</p>

<pre>    [ ! -e ~/.dpt.conf.$(hostname) ] || . ~/.dpt.conf.$(hostname)
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013 Damyan Ivanov dmn@debian.org</p>
<p>Copyright 2018-2021 gregor herrmann gregoa@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "envpath(1)"
name: "envpath"
section: "1"
letter: "e"
url: "/docs/linux/man/1-envpath/"
description: "envpath – Advanced operations on path variables"
---

<p>envpath – Advanced operations on path variables</p> <h2>SYNOPSIS</h2>
<pre><code>Run this script with the "-help" option for usage details.</code></pre><h2>DESCRIPTION</h2>
<p>Parses the command line, modifies the specified path variable(s), and execs the remaining arguments. There are two modes, <b>simple</b> and <b>advanced</b>:</p> <h3>SIMPLE MODE</h3>
<p>Simple mode presents an alternative, platform-independent syntax for specifying paths wherein the path separator is &quot;,&quot; and environment variables can be expanded with @NAME@. For example</p>

<pre>    envpath PATH=@PATH@,/usr/ucb -- printenv PATH
</pre>
<p>appends &quot;/usr/ucb&quot; to $PATH and execs <i>printenv PATH</i>. The &quot;--&quot; is optional.</p>
<p>You can also specify prepending or appending by using &quot;+=&quot; or &quot;=+&quot; respectively:</p>

<pre>    # place /usr/ucb at the front
    envpath PATH+=/usr/ucb -- printenv PATH
    # place /usr/ucb at the back
    envpath PATH=+/usr/ucb -- printenv PATH
</pre>
<p>Simple mode requires only this script; it does not require Env::Path to be installed.</p> <h3>ADVANCED MODE</h3>
<p>Advanced mode basically provides command-line access to the features of Env::Path (see), which must be installed. The &quot;-E&quot; flag selects the path variable to operate on and other flags specify operations on it. E.g.</p>

<pre>    envpath -E MANPATH -A /tmp -R /usr/share/man -N -U -- man ...
</pre>
<p>would take MANPATH, append /tmp to it, remove any references to &quot;/usr/share/man&quot;, remove any dirs which don't exist (&quot;-N&quot;) and remove redundant entries (&quot;-U&quot;) before running <i>man</i>.</p>
<p>The -Whence option allows patterns. Thus</p>

<pre>    envpath -W &quot;cat*&quot;
</pre>
<p>would find all programs on PATH which match cat*.</p> <h2>CLEARCASE WINKINS</h2>
<p>A big part of the motivation for this script was for use with ClearCase builds; iff you know or care about ClearCase read on. Typically, during builds (and not just with ClearCase), pathvars such as PATH, CLASSPATH, and LD_LIBRARY_PATH must be strictly controlled. One choice is to force static values of these into the environment during the build process, another is to simply require/expect users to set their paths appropriately. Each of these can lead to subtle build or runtime errors, however, and makes it hard for new users to get up to speed since their personal environment must be just so.</p>
<p>Another common choice is to use only full pathnames within the Makefile, avoiding reliance on search paths at all. This is often the best way to go but can suppress ClearCase winkins. For example, say you're generating ascii files of some type with a binary executable you just built:</p>
<p>$(INCDIR)/foo.h: $(BINDIR)/foomaker 	$(BINDIR)/foomaker ...</p>
<p>The problem with this is that $(BINDIR) likely contains a platform part such as 'solaris' or 'hpux', which makes it impossible to wink in the foo.h file on other platforms even though it's ascii. This same thing could come up even with a standard pre-built utility that's in different places on different platforms; &quot;yacc&quot;, for instance, is in /usr/bin on Linux and /usr/ccs/bin on Solaris.</p>
<p>You could modify the path on the fly:</p>
<p>$(INCDIR)/foo.h: $(BINDIR)/foomaker 	PATH=$(BINDIR)$(SEP)$$PATH foomaker ...</p>
<p>but this suffers from the same problem: since $(BINDIR) and $PATH are expanded literally within the build script they'll suppress winkins. Here's a solution using <i>envpath</i>:</p>
<p>$(INCDIR)/foo.h: $(BINDIR)/foomaker 	envpath PATH=@BINDIR@,@PATH@ foomaker ...</p>
<p>This hides the evaluation of BINDIR and PATH such that <i>clearmake</i> never sees anything but the literals, thus clearing the field for winkins. Of course <i>envpath</i> is capable of doing more than this, but it's the original reason it was written.</p> <h2>AUTHOR</h2>
<p>David Boyce &lt;dsbperl AT boyski.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2001 David Boyce. All rights reserved. This Perl program is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), &quot;perldoc Env::Path&quot;</p>

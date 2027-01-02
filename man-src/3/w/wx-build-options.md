---
title: "Wx::build::Options(3)"
name: "wx-build-options"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-build-options/"
description: "Wx::build::Options – retrieve wxWidgets/wxPerl build options"
---

<p>Wx::build::Options – retrieve wxWidgets/wxPerl build options</p> <h2>METHODS</h2> <h3>get_makemaker_options</h3>
<pre>  my %mm_options = Wx::build::Options-&gt;get_makemaker_options;
</pre>
<p>Returns options meaningful at wxPerl building time.</p>

<pre>  my %options = ( mksymlinks   =&gt; 0,
                  extra_libs   =&gt; '',
                  extra_cflags =&gt; '',
                  subdirs      =&gt; { stc =&gt; 1,
                                    xrc =&gt; 0 } )
</pre> <h3>write_config_file</h3>
<pre>  my $ok = Wx::build::Options-&gt;write_config_file( '/path/to/file' );
</pre>
<p>Writes a machine-readable representation of command-line options given to top-level Makefile.PL</p>

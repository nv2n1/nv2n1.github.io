---
title: "cpanfile-dump(1)"
name: "cpanfile-dump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpanfile-dump/"
description: "cpanfile-dump – Dump prerequisites from a cpanfile"
---

<p>cpanfile-dump – Dump prerequisites from a cpanfile</p> <h2>SYNOPSIS</h2>
<pre><code>  # Install typical required and recommended modules
  cpan `cpanfile-dump`
  # Skip configures phase
  cpan `cpanfile-dump --no-configure`
  # Also include develop phase and suggests type 
  cpan `cpanfile-dump --develop --suggests`
  # Include a feature
  cpan `cpanfile-dump --with-feature=sqlite`</code></pre><h2>DESCRIPTION</h2>
<p>This script reads prereqs from a <i>cpanfile</i> and dumps a raw list of them to standard output. This is useful for piping these as input to another program that doesn't support reading cpanfile directly, i.e. &quot;cpan&quot; or &quot;cpanp&quot;.</p>
<p>By default, it prints configure, build, test and runtime requirements and recommendations. Command line options can be used to modify the default choices.</p>
<p>This script is distributed with Module::CPANfile since version 1.0002.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--configure, --build, --test, --runtime, --develop</dt> 
<dd>Specify the phase to include/exclude. Defaults to include all but &quot;--develop&quot; but you can exclude some phases by specifying the options with &quot;--no-&quot; prefix, like &quot;--no-configure&quot;.</dd> 
<dt>--requires, --recommends, --suggests, --conflicts</dt> 
<dd>Specify the type to include/exclude. Defaults to include only &quot;--requires&quot; and &quot;--recommends&quot; but you can exclude some types by specifying the options with &quot;--no-&quot; prefix, like &quot;--no-recommends&quot;. <p>Specifying &quot;--conflicts&quot; will turn off all other types (even if specified on the command line).</p> </dd> 
<dt>--with-feature, --with-all-features, --without-feature</dt> 
<dd> <pre>    cpanfile-dump --with-feature=sqlite
    cpanfile-dump --with-all-features --without-feature=yaml
    </pre> <p>Specify features to include in the dump. &quot;--with-feature&quot; and &quot;--without-feature&quot; may be used more than once.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Because &quot;cpanm&quot; supports reading cpanfile directly, instead of piping the output of this program, you're recommended to use &quot;cpanm --installdeps .&quot; to install modules from cpanfile.</p> <h2>AUTHOR</h2>
<p>David Golden</p> <h2>SEE ALSO</h2>
<p>Module::CPANfile cpanfile App::mymeta_requires</p>

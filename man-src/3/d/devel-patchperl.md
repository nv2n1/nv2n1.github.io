---
title: "Devel::PatchPerl(3)"
name: "devel-patchperl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-patchperl/"
description: "Devel::PatchPerl – Patch perl source a la Devel::PPPort's buildperl.pl"
---

<p>Devel::PatchPerl – Patch perl source a la Devel::PPPort's buildperl.pl</p> <h2>VERSION</h2>
<p>version 2.14</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use warnings;
  use Devel::PatchPerl;
  Devel::PatchPerl-&gt;patch_source( '5.6.1', '/path/to/untarred/perl/source/perl-5.6.1' );</code></pre><h2>DESCRIPTION</h2>
<p>Devel::PatchPerl is a modularisation of the patching code contained in Devel::PPPort's &quot;buildperl.pl&quot;.</p>
<p>It does not build perls, it merely provides an interface to the source patching functionality.</p> <h2>FUNCTION</h2>
<dl> 
<dt>&quot;patch_source&quot;</dt> 
<dd>Takes two parameters, a &quot;perl&quot; version and the path to unwrapped perl source for that version. It dies on any errors. <p>If you don't supply a &quot;perl&quot; version, it will attempt to auto-determine the &quot;perl&quot; version from the specified path.</p> <p>If you don't supply the path to unwrapped perl source, it will assume the current working directory.</p> </dd> 
<dt>&quot;determine_version&quot;</dt> 
<dd>Takes one optional parameter, the path to unwrapped perl source. It returns the perl version of the source code at the given location. It returns undef on error. <p>If you don't supply the path to unwrapped perl source, it will assume the current working directory.</p> </dd>
</dl> <h2>PLUGIN SYSTEM</h2>
<p>See Devel::PatchPerl::Plugin for details of Devel::PatchPerl's plugin system.</p> <h2>PATCHLEVEL</h2>
<p>Devel::PatchPerl will normally update the &quot;patchlevel.h&quot; file in the perl source tree to indicate that it has applied local patches. This behaviour is negated if it is detected that it is operating in a git repository. To override this and update &quot;patchlevel.h&quot; when in a Git repository, set the env var &quot;PERL5_PATCHPERL_PATCHLEVEL&quot; to a true value.</p>
<p>Alternatively, call &quot;patchperl&quot; with the &quot;--patchlevel&quot; option.</p> <h2>CAVEAT</h2>
<p>Devel::PatchPerl is intended only to facilitate the &quot;building&quot; of perls, not to facilitate the &quot;testing&quot; of perls. This means that it will not patch failing tests in the perl testsuite.</p> <h2>SEE ALSO</h2>
<p>Devel::PPPort</p>
<p>Devel::PatchPerl::Plugin</p> <h2>AUTHOR</h2>
<p>Chris Williams &lt;chris@bingosnet.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Chris Williams and Marcus Holland-Moritz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

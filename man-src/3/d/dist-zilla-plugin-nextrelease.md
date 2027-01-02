---
title: "Dist::Zilla::Plugin::NextRelease(3)"
name: "dist-zilla-plugin-nextrelease"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-nextrelease/"
description: "Dist::Zilla::Plugin::NextRelease – update the next release number in your changelog"
---

<p>Dist::Zilla::Plugin::NextRelease – update the next release number in your changelog</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [NextRelease]</code></pre><p>In your Changes file:</p><pre><code>  {{$NEXT}}</code></pre><h2>DESCRIPTION</h2>
<p>Tired of having to update your <i>Changes</i> file by hand with the new version and release date / time each time you release your distribution? Well, this plugin is for you.</p>
<p>Add this plugin to your <i>dist.ini</i>, and the following to your <i>Changes</i> file:</p>

<pre>  {{$NEXT}}
</pre>
<p>The &quot;NextRelease&quot; plugin will then do 2 things:</p>
<ul> <li>At build time, this special marker will be replaced with the version and the build date, to form a standard changelog header. This will be done to the in-memory file - the original <i>Changes</i> file won't be updated.</li> <li>After release (when running &quot;dzil release&quot;), since the version and build date are now part of your dist's history, the real <i>Changes</i> file (not the in-memory one) will be updated with this piece of information.</li>
</ul>
<p>The module accepts the following options in its <i>dist.ini</i> section:</p>
<dl> 
<dt>filename</dt> 
<dd>the name of your changelog file; defaults to <i>Changes</i></dd> 
<dt>update_filename</dt> 
<dd>the file to which to write an updated changelog to; defaults to the &quot;filename&quot;</dd> 
<dt>format</dt> 
<dd>sprintf-like string used to compute the next value of &quot;{{$NEXT}}&quot;; defaults to &quot;%-9v %{yyyy-MM-dd HH:mm:ssZZZZZ VVVV}d%{ (TRIAL RELEASE)}T&quot;</dd> 
<dt>time_zone</dt> 
<dd>the timezone to use when generating the date; defaults to <i>local</i></dd> 
<dt>user_stash</dt> 
<dd>the name of the stash where the user's name and email address can be found; defaults to %User</dd>
</dl>
<p>The module allows the following sprintf-like format codes in the &quot;format&quot;:</p>
<dl> 
<dt>%v</dt> 
<dd>The distribution version</dd> 
<dt>&quot;%{-TRIAL}T&quot;</dt> 
<dd>Expands to -TRIAL (or any other supplied string) if this is a trial release, or the empty string if not. A bare %T means &quot;%{-TRIAL}T&quot;.</dd> 
<dt>&quot;%{-TRIAL}V&quot;</dt> 
<dd>Equivalent to &quot;%v%{-TRIAL}T&quot;, to allow for the application of modifiers such as space padding to the entire version string produced.</dd> 
<dt>&quot;%{CLDR format}d&quot;</dt> 
<dd>The date of the release. You can use any CLDR format supported by DateTime. You must specify the format; there is no default.</dd> 
<dt>%U</dt> 
<dd>The name of the user making this release (from &quot;user_stash&quot;).</dd> 
<dt>%E</dt> 
<dd>The email address of the user making this release (from &quot;user_stash&quot;).</dd> 
<dt>%P</dt> 
<dd>The CPAN (PAUSE) id of the user making this release (from -Releaser plugins; see [UploadToCPAN]).</dd> 
<dt>%n</dt> 
<dd>A newline</dd> 
<dt>%t</dt> 
<dd>A tab</dd>
</dl> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<p>Core Dist::Zilla plugins: AutoVersion, PkgVersion, PodVersion.</p>
<p>Dist::Zilla roles: AfterRelease, FileMunger, TextTemplate.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

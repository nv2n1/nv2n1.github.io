---
title: "v(3)"
name: "v"
section: "3"
letter: "v"
url: "/docs/linux/man/3-v/"
description: "V – Print version of the specified module(s)."
---

<p>V – Print version of the specified module(s).</p> <h2>SYNOPSIS</h2>
<pre><code>    $ perl -MV=V</code></pre><p>or if you want more than one</p><pre><code>    $ perl -MV=CPAN,V</code></pre><p>Can now also be used as a light-weight module for getting versions of modules without loading them:</p><pre><code>    require V;
    printf "%s has version '%s'\n", "V", V::get_version ("V");</code></pre><p>Starting with version 0.17, V will show all "package"s or "class"es in a file that have a version. If one wants to see all packages/classes from that file, set the environment variable "PERL_V_SHOW_ALL" to a true value.</p><p>If you want all available files/versions from @INC:</p><pre><code>    require V;
    my @all_V = V::Module::Info-&gt;all_installed ("V");
    printf "%s:\n", $all_V[0]-&gt;name;
    for my $file (@all_V) {
        my ($versions) = $file-&gt;version; # Must be list context
        if (@$versions &gt; 1) {
            say "\t", $file-&gt;name;
            print "\t    %-30s: %s\n", $_-&gt;{pkg}, $_-&gt;{version} for @versions;
            }
        else {
            printf "\t%-50s - %s\n", $file-&gt;file, $versions-&gt;[0]{version};
            }
        }</code></pre><p>Each element in that array isa "V::Module::Info" object with 3 attributes and a method:</p><dl> 
<dt><i>attribute</i> <b>name</b></dt> 
<dd>The package name.</dd> 
<dt><i>attribute</i> <b>file</b></dt> 
<dd>Full filename with directory.</dd> 
<dt><i>attribute</i> <b>dir</b></dt> 
<dd>The base directory (from @INC) where the package-file was found.</dd> 
<dt><i>method</i> <b>version</b></dt> 
<dd>This method will look through the file to see if it can find a version assignment in the file and uses that to determine the version. As of version <b>0.13_01</b>, all versions found are passed through the version module. <p>As of version <b>0.16_03</b> we look for all types of version declaration:</p>  <pre>    package Foo;
    our $VERSION = 0.42;
    </pre> <p>and</p>  <pre>    package Foo 0.42;
    </pre> <p>and</p>  <pre>    package Foo 0.42 { ... }
    </pre> <p>Not only do we look for the &quot;package&quot; keyword, but also for &quot;class&quot;. In list context this method will return an arrayref to a list of structures:</p> </dd>
</dl><dl> 
<dt><i>pkg</i></dt> 
<dd>The name of the &quot;package&quot;/&quot;class&quot;.</dd> 
<dt><i>version</i></dt> 
<dd>The version for that &quot;package&quot;/&quot;class&quot;. (Can be absent if $PERL_V_SHOW_ALL is true.)</dd> 
<dt><i>ord</i></dt> 
<dd>The ordinal number of occurrence in the file.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This module uses stolen code from Module::Info to find the location and version of the specified module(s). It prints them and <b>exit()</b>s.</p>
<p>It defines &quot;import ()&quot; and is based on an idea from Michael Schwern on the perl5-porters list. See the discussion:</p>

<pre>  https://www.nntp.perl.org/group/perl.perl5.porters/2002/01/msg51007.html
</pre> <h3>V::get_version($pkg)</h3>
<p>Returns the version of the first available file for this package as found by following @INC.</p>
<p><i>Arguments</i></p>
<dl> 
<dt>1. $pkg</dt> 
<dd>The name of the package for which one wants to know the version.</dd>
</dl>
<p><i>Response</i></p>
<p>This &quot;V::get_version ()&quot; returns the version of the file that was first found for this package by following @INC or &quot;undef&quot; if no file was found.</p> <h2>SEE ALSO</h2>
<p>There are numerous module on CPAN that (try to) extract the VERSION from modules. ExtUtils::MakeMaker maybe being th most important inspiration. Module::Info was used to copy code from.</p> <h2>AUTHOR</h2>
<pre> Abe Timmerman -- 2002 - 2024 (✝ 2024-08-15 😢)
 H.Merijn Brand C&lt;&lt; &lt;hmbrand@cpan.org&gt; &gt;&gt; (2026 ...)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2024-2026 H.Merijn Brand, All Rights Reserved. Copyright 2002-2024 Abe Timmerman, All Rights Reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANT-ABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

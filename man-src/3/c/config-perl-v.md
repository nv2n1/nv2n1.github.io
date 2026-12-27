---
title: "Config::Perl::V(3)"
name: "config-perl-v"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-perl-v/"
description: "Config::Perl::V – Structured data retrieval of perl -V output"
---

<p>Config::Perl::V – Structured data retrieval of perl -V output</p> <h2>SYNOPSIS</h2>
<pre><code> use Config::Perl::V;
 my $local_config = Config::Perl::V::myconfig ();
 print $local_config-&gt;{config}{osname};</code></pre><h2>DESCRIPTION</h2> <h3>$conf = myconfig ()</h3>
<p>This function will collect the data described in &quot;The hash structure&quot; below, and return that as a hash reference. It optionally accepts an option to include more entries from %ENV. See &quot;environment&quot; below.</p>
<p>Note that this will not work on uninstalled perls when called with &quot;-I/path/to/uninstalled/perl/lib&quot;, but it works when that path is in $PERL5LIB or in $PERL5OPT, as paths passed using &quot;-I&quot; are not known when the &quot;-V&quot; information is collected.</p> <h3>$conf = plv2hash ($text [, ...])</h3>
<p>Convert a sole 'perl -V' text block, or list of lines, to a complete myconfig hash. All unknown entries are defaulted.</p> <h3>$info = summary ([$conf])</h3>
<p>Return an arbitrary selection of the information. If no $conf is given, &quot;myconfig ()&quot; is used instead.</p> <h3>$md5 = signature ([$conf])</h3>
<p>Return the MD5 of the info returned by &quot;summary ()&quot; without the &quot;config_args&quot; entry.</p>
<p>If &quot;Digest::MD5&quot; is not available, it return a string with only 0's.</p> <h3>The hash structure</h3>
<p>The returned hash consists of 4 parts:</p>
<dl> 
<dt>build</dt> 
<dd>This information is extracted from the second block that is emitted by &quot;perl -V&quot;, and usually looks something like  <pre> Characteristics of this binary (from libperl):
   Compile-time options: DEBUGGING USE_64_BIT_INT USE_LARGE_FILES
   Locally applied patches:
         defined-or
         MAINT24637
   Built under linux
   Compiled at Jun 13 2005 10:44:20
   @INC:
     /usr/lib/perl5/5.8.7/i686-linux-64int
     /usr/lib/perl5/5.8.7
     /usr/lib/perl5/site_perl/5.8.7/i686-linux-64int
     /usr/lib/perl5/site_perl/5.8.7
     /usr/lib/perl5/site_perl
     .
    </pre> <p>or</p>  <pre> Characteristics of this binary (from libperl):
   Compile-time options: DEBUGGING MULTIPLICITY
                         PERL_DONT_CREATE_GVSV PERL_IMPLICIT_CONTEXT
                         PERL_MALLOC_WRAP PERL_TRACK_MEMPOOL
                         PERL_USE_SAFE_PUTENV USE_ITHREADS
                         USE_LARGE_FILES USE_PERLIO
                         USE_REENTRANT_API
   Built under linux
   Compiled at Jan 28 2009 15:26:59
    </pre> <p>This information is not available anywhere else, including %Config, but it is the information that is only known to the perl binary.</p> <p>The extracted information is stored in 5 entries in the &quot;build&quot; hash:</p> </dd>
</dl> <dl> 
<dt>osname</dt> 
<dd>This is most likely the same as $Config{osname}, and was the name known when perl was built. It might be different if perl was cross-compiled. <p>The default for this field, if it cannot be extracted, is to copy $Config{osname}. The two may be differing in casing (OpenBSD vs openbsd).</p> </dd> 
<dt>stamp</dt> 
<dd>This is the time string for which the perl binary was compiled. The default value is 0.</dd> 
<dt>options</dt> 
<dd>This is a hash with all the known defines as keys. The value is either 0, which means unknown or unset, or 1, which means defined.</dd> 
<dt>derived</dt> 
<dd>As some variables are reported by a different name in the output of &quot;perl -V&quot; than their actual name in %Config, I decided to leave the &quot;config&quot; entry as close to reality as possible, and put in the entries that might have been guessed by the printed output in a separate block.</dd> 
<dt>patches</dt> 
<dd>This is a list of optionally locally applied patches. Default is an empty list.</dd>
</dl> 
<dl> 
<dt>environment</dt> 
<dd>By default this hash is only filled with the environment variables out of %ENV that start with &quot;PERL&quot;, but you can pass the &quot;env&quot; option to myconfig to get more  <pre> my $conf = Config::Perl::V::myconfig ({ env =&gt; qr/^ORACLE/ });
 my $conf = Config::Perl::V::myconfig ([ env =&gt; qr/^ORACLE/ ]);
    </pre> </dd> 
<dt>config</dt> 
<dd>This hash is filled with the variables that &quot;perl -V&quot; fills its report with, and it has the same variables that &quot;Config::myconfig&quot; returns from %Config.</dd> 
<dt>inc</dt> 
<dd>This is the list of default @INC.</dd>
</dl> <h2>REASONING</h2>
<p>This module was written to be able to return the configuration for the currently used perl as deeply as needed for the CPANTESTERS framework. Up until now they used the output of myconfig as a single text blob, and so it was missing the vital binary characteristics of the running perl and the optional applied patches.</p> <h2>BUGS</h2>
<p>Please feedback what is wrong</p> <h2>TODO</h2>
<pre> * Implement retrieval functions/methods
 * Documentation
 * Error checking
 * Tests
</pre> <h2>AUTHOR</h2>
<p>H.Merijn Brand &lt;h.m.brand@xs4all.nl&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 H.Merijn Brand</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

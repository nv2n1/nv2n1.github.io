---
title: "Apache2::Build(3)"
name: "apache2-build"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-build/"
description: "Apache2::Build – Methods for locating and parsing bits of Apache source code"
---

<p>Apache2::Build – Methods for locating and parsing bits of Apache source code</p> <h2>SYNOPSIS</h2>
<pre><code> use Apache2::Build ();
 my $build = Apache2::Build-&gt;new;
 # rebuild mod_perl with build opts from the previous build
 % cd modperl-2.0
 % perl -MApache2::Build -e rebuild</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for locating and parsing bits of Apache source code.</p>
<p>Since mod_perl remembers what build options were used to build it, you can use this knowledge to rebuild it using the same options. Simply chdir to the mod_perl source directory and run:</p>

<pre>  % cd modperl-2.0
  % perl -MApache2::Build -e rebuild
</pre>
<p>If you want to rebuild not yet installed, but already built mod_perl, run from its root directory:</p>

<pre>  % perl -Ilib -MApache2::Build -e rebuild
</pre> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Create an object blessed into the <b>Apache2::Build</b> class.  <pre> my $build = Apache2::Build-&gt;new;
    </pre> </dd> 
<dt>dir</dt> 
<dd>Top level directory where source files are located.  <pre> my $dir = $build-&gt;dir;
 -d $dir or die &quot;can't stat $dir $!\n&quot;;
    </pre> </dd> 
<dt>find</dt> 
<dd>Searches for apache source directories, return a list of those found. <p>Example:</p>  <pre> for my $dir ($build-&gt;find) {
    my $yn = prompt &quot;Configure with $dir ?&quot;, &quot;y&quot;;
    ...
 }
    </pre> </dd> 
<dt>inc</dt> 
<dd>Print include paths for MakeMaker's <b>INC</b> argument to &quot;WriteMakefile&quot;. <p>Example:</p>  <pre> use ExtUtils::MakeMaker;
 use Apache2::Build ();
 WriteMakefile(
     'NAME'    =&gt; 'Apache2::Module',
     'VERSION' =&gt; '0.01',
     'INC'     =&gt; Apache2::Build-&gt;new-&gt;inc,
 );
    </pre> </dd> 
<dt>module_magic_number</dt> 
<dd>Return the <b>MODULE_MAGIC_NUMBER</b> defined in the apache source. <p>Example:</p>  <pre> my $mmn = $build-&gt;module_magic_number;
    </pre> </dd> 
<dt>httpd_version</dt> 
<dd>Return the server version. <p>Example:</p>  <pre> my $v = $build-&gt;httpd_version;
    </pre> </dd> 
<dt>otherldflags</dt> 
<dd>Return other ld flags for MakeMaker's <b>dynamic_lib</b> argument to &quot;WriteMakefile&quot;. This might be needed on systems like AIX that need special flags to the linker to be able to reference mod_perl or httpd symbols. <p>Example:</p>  <pre> use ExtUtils::MakeMaker;
 use Apache2::Build ();
 WriteMakefile(
     'NAME'        =&gt; 'Apache2::Module',
     'VERSION'     =&gt; '0.01', 
     'INC'         =&gt; Apache2::Build-&gt;new-&gt;inc,
     'dynamic_lib' =&gt; {
         'OTHERLDFLAGS' =&gt; Apache2::Build-&gt;new-&gt;otherldflags,
     },
 );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Doug MacEachern</p>

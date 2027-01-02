---
title: "Tk::Pod::FindPods(3)"
name: "tk-pod-findpods"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-findpods/"
description: "Tk::Pod::FindPods – find Pods installed on the current system"
---

<p>Tk::Pod::FindPods – find Pods installed on the current system</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pod::FindPods;
    my $o = Tk::Pod::FindPods-&gt;new;
    $pods = $o-&gt;pod_find(-categorized =&gt; 1, -usecache =&gt; 1);</code></pre><h2>DESCRIPTION</h2> <h3>pod_find</h3>
<p>The <b>pod_find</b> method scans the current system for available Pod documentation. The keys of the returned hash reference are the names of the modules or Pods (&quot;::&quot; substituted by &quot;/&quot; --- this makes it easier for Tk::Pod::Tree, as the separator may only be of one character). The values are the corresponding filenames.</p>
<p>If &quot;-categorized&quot; is specified, then the returned hash has an extra level with four categories: <b>perl</b> (for core language documentation), <b>pragma</b> (for pragma documentation like var or strict), <b>mod</b> (core or CPAN modules), and <b>script</b> (perl scripts with embedded Pod documentation). Otherwise, &quot;-category&quot; may be set to force the Pods into a category.</p>
<p>By default, @INC is scanned for Pods. This can be overwritten by the &quot;-directories&quot; option (specify as an array reference).</p>
<p>If &quot;-usecache&quot; is specified, then the list of Pods is cached (see cache directory). &quot;-usecache&quot; is disabled if &quot;-categorized&quot; is not set or &quot;-directories&quot; is set.</p> <h3>WriteCache</h3>
<p>Write the Pod cache. The cache is written to the cache directory. The file name is constructed from the perl version, operation system and user id.</p> <h3><b>LoadCache()</b></h3>
<p>Load the Pod cache, if possible.</p> <h3>Cache directory</h3>
<p>By default the cache file is written to the directory <i>~/.tkpod_cache</i> (Unix systems), or the data directory as determined by File::HomeDir (Windows, MacOSX). If everything fails, then the temporary directory (<i>/tmp</i> or the OS equivalent) is used.</p>
<p>If necessary, then the last path component will be created (that is, <i>.tkpod_cache</i> will be created if the directory does not exist).</p>
<p>To use another cache directory set the environment variable &quot;TKPODCACHE&quot;.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TKPODCACHE</dt> 
<dd>Use a custom cache file instead of a file in the cache directory. The following placeholders are recognized:</dd>
</dl> <dl> 
<dt>%v</dt> 
<dd>The perl version.</dd> 
<dt>%o</dt> 
<dd>The OS (technically correct: the archname, which can include tokens like &quot;64int&quot; or &quot;thread&quot;).</dd> 
<dt>%u</dt> 
<dd>The user id.</dd>
</dl> <p>Example for using <i>/some/other/directory</i> for the cache file location:</p>

<pre>        TKPODCACHE=/some/other/directory/pods_%v_%o_%u; export TKPODCACHE
</pre>
<p>or</p>

<pre>        setenv TKPODCACHE /some/other/directory/pods_%v_%o_%u
</pre>
<p>depending on your shell (sh-like or csh-like).</p> <h2>SEE ALSO</h2>
<p>Tk::Tree.</p> <h2>AUTHOR</h2>
<p>Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;</p>
<p>Copyright (c) 2001,2003,2004,2005,2007,2009 Slaven Rezić. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

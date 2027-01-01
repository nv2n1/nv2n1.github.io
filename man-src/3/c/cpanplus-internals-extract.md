---
title: "CPANPLUS::Internals::Extract(3)"
name: "cpanplus-internals-extract"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals-extract/"
description: "CPANPLUS::Internals::Extract – internals for archive extraction"
---

<p>CPANPLUS::Internals::Extract – internals for archive extraction</p> <h2>SYNOPSIS</h2>
<pre><code>    ### for source files ###
    $self-&gt;_gunzip( file =&gt; 'foo.gz', output =&gt; 'blah.txt' );
    ### for modules/packages ###
    $dir = $self-&gt;_extract( module      =&gt; $modobj,
                            extractdir  =&gt; '/some/where' );</code></pre><h2>DESCRIPTION</h2>
<p>CPANPLUS::Internals::Extract extracts compressed files for CPANPLUS. It can do this by either a pure perl solution (preferred) with the use of &quot;Archive::Tar&quot; and &quot;Compress::Zlib&quot;, or with binaries, like &quot;gzip&quot; and &quot;tar&quot;.</p>
<p>The flow looks like this:</p>

<pre>    $cb-&gt;_extract
        Delegate to Archive::Extract
</pre> <h2>METHODS</h2> <h3>$dir = _extract( module =&gt; $modobj, [perl =&gt; '/path/to/perl', extractdir =&gt; '/path/to/extract/to', prefer_bin =&gt; BOOL, verbose =&gt; BOOL, force =&gt; BOOL] )</h3>
<p>&quot;_extract&quot; will take a module object and extract it to &quot;extractdir&quot; if provided, or the default location which is obtained from your config.</p>
<p>The file name is obtained by looking at &quot;$modobj-&gt;status-&gt;fetch&quot; and will be parsed to see if it's a tar or zip archive.</p>
<p>If it's a zip archive, &quot;__unzip&quot; will be called, otherwise &quot;__untar&quot; will be called. In the unlikely event the file is of neither format, an error will be thrown.</p>
<p>&quot;_extract&quot; takes the following options:</p>
<dl> 
<dt>module</dt> 
<dd>A &quot;CPANPLUS::Module&quot; object. This is required.</dd> 
<dt>extractdir</dt> 
<dd>The directory to extract the archive to. By default this looks something like: <br/> /CPANPLUS_BASE/PERL_VERSION/BUILD/MODULE_NAME</dd> 
<dt>prefer_bin</dt> 
<dd>A flag indicating whether you prefer a pure perl solution, ie &quot;Archive::Tar&quot; or &quot;Archive::Zip&quot; respectively, or a binary solution like &quot;unzip&quot; and &quot;tar&quot;.</dd> 
<dt>perl</dt> 
<dd>The path to the perl executable to use for any perl calls. Also used to determine the build version directory for extraction.</dd> 
<dt>verbose</dt> 
<dd>Specifies whether to be verbose or not. Defaults to your corresponding config entry.</dd> 
<dt>force</dt> 
<dd>Specifies whether to force the extraction or not. Defaults to your corresponding config entry.</dd>
</dl>
<p>All other options are passed on verbatim to &quot;__unzip&quot; or &quot;__untar&quot;.</p>
<p>Returns the directory the file was extracted to on success and false on failure.</p>

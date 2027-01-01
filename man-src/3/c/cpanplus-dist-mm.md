---
title: "CPANPLUS::Dist::MM(3)"
name: "cpanplus-dist-mm"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-dist-mm/"
description: "CPANPLUS::Dist::MM – distribution class for MakeMaker related modules"
---

<p>CPANPLUS::Dist::MM – distribution class for MakeMaker related modules</p> <h2>SYNOPSIS</h2>
<pre><code>    $mm = CPANPLUS::Dist::MM-&gt;new( module =&gt; $modobj );
    $mm-&gt;create;        # runs make &amp;&amp; make test
    $mm-&gt;install;       # runs make install</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Dist::MM&quot; is a distribution class for MakeMaker related modules. Using this package, you can create, install and uninstall perl modules. It inherits from &quot;CPANPLUS::Dist&quot;.</p> <h2>ACCESSORS</h2>
<dl> 
<dt><b>parent()</b></dt> 
<dd>Returns the &quot;CPANPLUS::Module&quot; object that parented this object.</dd> 
<dt><b>status()</b></dt> 
<dd>Returns the &quot;Object::Accessor&quot; object that keeps the status for this module.</dd>
</dl> <h2>STATUS ACCESSORS</h2>
<p>All accessors can be accessed as follows: <br/> $mm-&gt;status-&gt;ACCESSOR</p>
<dl> 
<dt>makefile ()</dt> 
<dd>Location of the Makefile (or Build file). Set to 0 explicitly if something went wrong.</dd> 
<dt>make ()</dt> 
<dd>BOOL indicating if the &quot;make&quot; (or &quot;Build&quot;) command was successful.</dd> 
<dt>test ()</dt> 
<dd>BOOL indicating if the &quot;make test&quot; (or &quot;Build test&quot;) command was successful.</dd> 
<dt>prepared ()</dt> 
<dd>BOOL indicating if the &quot;prepare&quot; call exited successfully This gets set after &quot;perl Makefile.PL&quot;</dd> 
<dt>distdir ()</dt> 
<dd>Full path to the directory in which the &quot;prepare&quot; call took place, set after a call to &quot;prepare&quot;.</dd> 
<dt>created ()</dt> 
<dd>BOOL indicating if the &quot;create&quot; call exited successfully. This gets set after &quot;make&quot; and &quot;make test&quot;.</dd> 
<dt>installed ()</dt> 
<dd>BOOL indicating if the module was installed. This gets set after &quot;make install&quot; (or &quot;Build install&quot;) exits successfully.</dd> 
<dt>uninstalled ()</dt> 
<dd>BOOL indicating if the module was uninstalled properly.</dd> 
<dt>_create_args ()</dt> 
<dd>Storage of the arguments passed to &quot;create&quot; for this object. Used for recursive calls when satisfying prerequisites.</dd> 
<dt>_install_args ()</dt> 
<dd>Storage of the arguments passed to &quot;install&quot; for this object. Used for recursive calls when satisfying prerequisites.</dd>
</dl> <h2>METHODS</h2> <h3>$bool = $dist-&gt;<b>format_available()</b>;</h3>
<p>Returns a boolean indicating whether or not you can use this package to create and install modules in your environment.</p> <h3>$bool = $dist-&gt;<b>init()</b>;</h3>
<p>Sets up the &quot;CPANPLUS::Dist::MM&quot; object for use. Effectively creates all the needed status accessors.</p>
<p>Called automatically whenever you create a new &quot;CPANPLUS::Dist&quot; object.</p> <h3>$bool = $dist-&gt;prepare([perl =&gt; '/path/to/perl', makemakerflags =&gt; 'EXTRA=FLAGS', force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>&quot;prepare&quot; preps a distribution for installation. This means it will run &quot;perl Makefile.PL&quot; and determine what prerequisites this distribution declared.</p>
<p>If you set &quot;force&quot; to true, it will go over all the stages of the &quot;prepare&quot; process again, ignoring any previously cached results.</p>
<p>When running &quot;perl Makefile.PL&quot;, the environment variable &quot;PERL5_CPANPLUS_IS_EXECUTING&quot; will be set to the full path of the &quot;Makefile.PL&quot; that is being executed. This enables any code inside the &quot;Makefile.PL&quot; to know that it is being installed via CPANPLUS.</p>
<p>Returns true on success and false on failure.</p>
<p>You may then call &quot;$dist-&gt;create&quot; on the object to create the installable files.</p> <h3>$href = $dist-&gt;_find_prereqs( file =&gt; '/path/to/Makefile', [verbose =&gt; BOOL])</h3>
<p>Parses a &quot;Makefile&quot; for &quot;PREREQ_PM&quot; entries and distills from that any prerequisites mentioned in the &quot;Makefile&quot;</p>
<p>Returns a hash with module-version pairs on success and false on failure.</p> <h3>$bool = $dist-&gt;create([perl =&gt; '/path/to/perl', make =&gt; '/path/to/make', makeflags =&gt; 'EXTRA=FLAGS', prereq_target =&gt; TARGET, skiptest =&gt; BOOL, force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>&quot;create&quot; creates the files necessary for installation. This means it will run &quot;make&quot; and &quot;make test&quot;. This will also scan for and attempt to satisfy any prerequisites the module may have.</p>
<p>If you set &quot;skiptest&quot; to true, it will skip the &quot;make test&quot; stage. If you set &quot;force&quot; to true, it will go over all the stages of the &quot;make&quot; process again, ignoring any previously cached results. It will also ignore a bad return value from &quot;make test&quot; and still allow the operation to return true.</p>
<p>Returns true on success and false on failure.</p>
<p>You may then call &quot;$dist-&gt;install&quot; on the object to actually install it.</p> <h3>$bool = $dist-&gt;install([make =&gt; '/path/to/make', makemakerflags =&gt; 'EXTRA=FLAGS', force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>&quot;install&quot; runs the following command: <br/> make install</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $dist-&gt;write_makefile_pl([force =&gt; BOOL, verbose =&gt; BOOL])</h3>
<p>This routine can write a &quot;Makefile.PL&quot; from the information in a module object. It is used to write a &quot;Makefile.PL&quot; when the original author forgot it (!!).</p>
<p>Returns 1 on success and false on failure.</p>
<p>The file gets written to the directory the module's been extracted to.</p>

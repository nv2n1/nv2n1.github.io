---
title: "Module::Load::Conditional(3)"
name: "module-load-conditional"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-load-conditional/"
description: "Module::Load::Conditional – Looking up module information / loading at runtime"
---

<p>Module::Load::Conditional – Looking up module information / loading at runtime</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Load::Conditional qw[can_load check_install requires];
    my $use_list = {
            CPANPLUS        =&gt; 0.05,
            LWP             =&gt; 5.60,
            'Test::More'    =&gt; undef,
    };
    print can_load( modules =&gt; $use_list )
            ? 'all modules loaded successfully'
            : 'failed to load required modules';
    my $rv = check_install( module =&gt; 'LWP', version =&gt; 5.60 )
                or print 'LWP is not installed!';
    print 'LWP up to date' if $rv-&gt;{uptodate};
    print "LWP version is $rv-&gt;{version}\n";
    print "LWP is installed as file $rv-&gt;{file}\n";
    print "LWP requires the following modules to be installed:\n";
    print join "\n", requires('LWP');
    ### allow M::L::C to peek in your %INC rather than just
    ### scanning @INC
    $Module::Load::Conditional::CHECK_INC_HASH = 1;
    ### reset the 'can_load' cache
    undef $Module::Load::Conditional::CACHE;
    ### don't have Module::Load::Conditional issue warnings --
    ### default is '1'
    $Module::Load::Conditional::VERBOSE = 0;
    ### The last error that happened during a call to 'can_load'
    my $err = $Module::Load::Conditional::ERROR;</code></pre><h2>DESCRIPTION</h2>
<p>Module::Load::Conditional provides simple ways to query and possibly load any of the modules you have installed on your system during runtime.</p>
<p>It is able to load multiple modules at once or none at all if one of them was not able to load. It also takes care of any error checking and so forth.</p> <h2>Methods</h2> <h3>$href = check_install( module =&gt; NAME [, version =&gt; VERSION, verbose =&gt; BOOL ] );</h3>
<p>&quot;check_install&quot; allows you to verify if a certain module is installed or not. You may call it with the following arguments:</p>
<dl> 
<dt>module</dt> 
<dd>The name of the module you wish to verify -- this is a required key</dd> 
<dt>version</dt> 
<dd>The version this module needs to be -- this is optional</dd> 
<dt>verbose</dt> 
<dd>Whether or not to be verbose about what it is doing -- it will default to $Module::Load::Conditional::VERBOSE</dd>
</dl>
<p>It will return undef if it was not able to find where the module was installed, or a hash reference with the following keys if it was able to find the file:</p>
<dl> 
<dt>file</dt> 
<dd>Full path to the file that contains the module</dd> 
<dt>dir</dt> 
<dd>Directory, or more exact the @INC entry, where the module was loaded from.</dd> 
<dt>version</dt> 
<dd>The version number of the installed module - this will be &quot;undef&quot; if the module had no (or unparsable) version number, or if the variable $Module::Load::Conditional::FIND_VERSION was set to true. (See the &quot;GLOBAL VARIABLES&quot; section below for details)</dd> 
<dt>uptodate</dt> 
<dd>A boolean value indicating whether or not the module was found to be at least the version you specified. If you did not specify a version, uptodate will always be true if the module was found. If no parsable version was found in the module, uptodate will also be true, since &quot;check_install&quot; had no way to verify clearly. <p>See also $Module::Load::Conditional::DEPRECATED, which affects the outcome of this value.</p> </dd>
</dl> <h3>$bool = can_load( modules =&gt; { NAME =&gt; VERSION [,NAME =&gt; VERSION] }, [verbose =&gt; BOOL, nocache =&gt; BOOL, autoload =&gt; BOOL] )</h3>
<p>&quot;can_load&quot; will take a list of modules, optionally with version numbers and determine if it is able to load them. If it can load *ALL* of them, it will. If one or more are unloadable, none will be loaded.</p>
<p>This is particularly useful if you have More Than One Way (tm) to solve a problem in a program, and only wish to continue down a path if all modules could be loaded, and not load them if they couldn't.</p>
<p>This function uses the &quot;load&quot; function or the &quot;autoload_remote&quot; function from Module::Load under the hood.</p>
<p>&quot;can_load&quot; takes the following arguments:</p>
<dl> 
<dt>modules</dt> 
<dd>This is a hashref of module/version pairs. The version indicates the minimum version to load. If no version is provided, any version is assumed to be good enough.</dd> 
<dt>verbose</dt> 
<dd>This controls whether warnings should be printed if a module failed to load. The default is to use the value of $Module::Load::Conditional::VERBOSE.</dd> 
<dt>nocache</dt> 
<dd>&quot;can_load&quot; keeps its results in a cache, so it will not load the same module twice, nor will it attempt to load a module that has already failed to load before. By default, &quot;can_load&quot; will check its cache, but you can override that by setting &quot;nocache&quot; to true.</dd> 
<dt>autoload</dt> 
<dd>This controls whether imports the functions of a loaded modules to the caller package. The default is no importing any functions. <p>See the &quot;autoload&quot; function and the &quot;autoload_remote&quot; function from Module::Load for details.</p> </dd>
</dl> <h3>@list = requires( MODULE );</h3>
<p>&quot;requires&quot; can tell you what other modules a particular module requires. This is particularly useful when you're intending to write a module for public release and are listing its prerequisites.</p>
<p>&quot;requires&quot; takes but one argument: the name of a module. It will then first check if it can actually load this module, and return undef if it can't. Otherwise, it will return a list of modules and pragmas that would have been loaded on the module's behalf.</p>
<p>Note: The list &quot;require&quot; returns has originated from your current perl and your current install.</p> <h2>Global Variables</h2>
<p>The behaviour of Module::Load::Conditional can be altered by changing the following global variables:</p> <h3>$Module::Load::Conditional::VERBOSE</h3>
<p>This controls whether Module::Load::Conditional will issue warnings and explanations as to why certain things may have failed. If you set it to 0, Module::Load::Conditional will not output any warnings. The default is 0;</p> <h3>$Module::Load::Conditional::FIND_VERSION</h3>
<p>This controls whether Module::Load::Conditional will try to parse (and eval) the version from the module you're trying to load.</p>
<p>If you don't wish to do this, set this variable to &quot;false&quot;. Understand then that version comparisons are not possible, and Module::Load::Conditional can not tell you what module version you have installed. This may be desirable from a security or performance point of view. Note that $FIND_VERSION code runs safely under &quot;taint mode&quot;.</p>
<p>The default is 1;</p> <h3>$Module::Load::Conditional::CHECK_INC_HASH</h3>
<p>This controls whether &quot;Module::Load::Conditional&quot; checks your %INC hash to see if a module is available. By default, only @INC is scanned to see if a module is physically on your filesystem, or available via an &quot;@INC-hook&quot;. Setting this variable to &quot;true&quot; will trust any entries in %INC and return them for you.</p>
<p>The default is 0;</p> <h3>$Module::Load::Conditional::FORCE_SAFE_INC</h3>
<p>This controls whether &quot;Module::Load::Conditional&quot; sanitises @INC by removing &quot;&quot;.&quot;&quot;. The current default setting is 0, but this may change in a future release.</p> <h3>$Module::Load::Conditional::CACHE</h3>
<p>This holds the cache of the &quot;can_load&quot; function. If you explicitly want to remove the current cache, you can set this variable to &quot;undef&quot;</p> <h3>$Module::Load::Conditional::ERROR</h3>
<p>This holds a string of the last error that happened during a call to &quot;can_load&quot;. It is useful to inspect this when &quot;can_load&quot; returns &quot;undef&quot;.</p> <h3>$Module::Load::Conditional::DEPRECATED</h3>
<p>This controls whether &quot;Module::Load::Conditional&quot; checks if a dual-life core module has been deprecated. If this is set to true &quot;check_install&quot; will return false to &quot;uptodate&quot;, if a dual-life module is found to be loaded from $Config{privlibexp}</p>
<p>The default is 0;</p> <h2>See Also</h2>
<p>&quot;Module::Load&quot;</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-module-load-conditional@rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>

---
title: "CPANPLUS::Configure(3)"
name: "cpanplus-configure"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-configure/"
description: "CPANPLUS::Configure – configuration for CPANPLUS"
---

<p>CPANPLUS::Configure – configuration for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    $conf   = CPANPLUS::Configure-&gt;new( );
    $bool   = $conf-&gt;can_save;
    $bool   = $conf-&gt;save( $where );
    @opts   = $conf-&gt;options( $type );
    $make       = $conf-&gt;get_program('make');
    $verbose    = $conf-&gt;set_conf( verbose =&gt; 1 );</code></pre><h2>DESCRIPTION</h2>
<p>This module deals with all the configuration issues for CPANPLUS. Users can use objects created by this module to alter the behaviour of CPANPLUS.</p>
<p>Please refer to the &quot;CPANPLUS::Backend&quot; documentation on how to obtain a &quot;CPANPLUS::Configure&quot; object.</p> <h2>METHODS</h2> <h3>$Configure = CPANPLUS::Configure-&gt;new( load_configs =&gt; BOOL )</h3>
<p>This method returns a new object. Normal users will never need to invoke the &quot;new&quot; method, but instead retrieve the desired object via a method call on a &quot;CPANPLUS::Backend&quot; object.</p>
<dl> 
<dt>load_configs</dt> 
<dd>Controls whether or not additional user configurations are to be loaded or not. Defaults to &quot;true&quot;.</dd>
</dl> <h3>$bool = $Configure-&gt;init( [rescan =&gt; BOOL])</h3>
<p>Initialize the configure with other config files than just the default 'CPANPLUS::Config'.</p>
<p>Called from new() to load user/system configurations</p>
<p>If the &quot;rescan&quot; option is provided, your disk will be examined again to see if there are new config files that could be read. Defaults to &quot;false&quot;.</p>
<p>Returns true on success, false on failure.</p> <h3>can_save( [$config_location] )</h3>
<p>Check if we can save the configuration to the specified file. If no file is provided, defaults to your personal config.</p>
<p>Returns true if the file can be saved, false otherwise.</p> <h3>$file = $conf-&gt;save( [$package_name] )</h3>
<p>Saves the configuration to the package name you provided. If this package is not &quot;CPANPLUS::Config::System&quot;, it will be saved in your &quot;.cpanplus&quot; directory, otherwise it will be attempted to be saved in the system wide directory. (On Debian systems, this system wide directory is /etc/perl.)</p>
<p>If no argument is provided, it will default to your personal config.</p>
<p>Returns the full path to the file if the config was saved, false otherwise.</p> <h3>options( type =&gt; TYPE )</h3>
<p>Returns a list of all valid config options given a specific type (like for example &quot;conf&quot; of &quot;program&quot;) or false if the type does not exist</p> <h2>ACCESSORS</h2>
<p>Accessors that start with a &quot;_&quot; are marked private -- regular users should never need to use these.</p>
<p>See the &quot;CPANPLUS::Config&quot; documentation for what items can be set and retrieved.</p> <h3>get_SOMETHING( ITEM, [ITEM, ITEM, ... ] );</h3>
<p>The &quot;get_*&quot; style accessors merely retrieves one or more desired config options.</p> <h3>set_SOMETHING( ITEM =&gt; VAL, [ITEM =&gt; VAL, ITEM =&gt; VAL, ... ] );</h3>
<p>The &quot;set_*&quot; style accessors set the current value for one or more config options and will return true upon success, false on failure.</p> <h3>add_SOMETHING( ITEM =&gt; VAL, [ITEM =&gt; VAL, ITEM =&gt; VAL, ... ] );</h3>
<p>The &quot;add_*&quot; style accessor adds a new key to a config key.</p>
<p>Currently, the following accessors exist:</p>
<dl> 
<dt>set|get_conf</dt> 
<dd>Simple configuration directives like verbosity and favourite shell.</dd> 
<dt>set|get_program</dt> 
<dd>Location of helper programs.</dd> 
<dt>_set|_get_build</dt> 
<dd>Locations of where to put what files for CPANPLUS.</dd> 
<dt>_set|_get_source</dt> 
<dd>Locations and names of source files locally.</dd> 
<dt>_set|_get_mirror</dt> 
<dd>Locations and names of source files remotely.</dd> 
<dt>_set|_get_fetch</dt> 
<dd>Special settings pertaining to the fetching of files.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Backend, CPANPLUS::Configure::Setup, CPANPLUS::Config</p>

---
title: "Probe::Perl(3)"
name: "probe-perl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-perl/"
description: "Probe::Perl – Information about the currently running perl"
---

<p>Probe::Perl – Information about the currently running perl</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code> use Probe::Perl;
 $p = Probe::Perl-&gt;new();
 
 # Version of this perl as a floating point number
 $ver = $p-&gt;perl_version();
 $ver = Probe::Perl-&gt;perl_version();
 
 # Convert a multi-dotted string to a floating point number
 $ver = $p-&gt;perl_version_to_float($ver);
 $ver = Probe::Perl-&gt;perl_version_to_float($ver);
 
 # Check if the given perl is the same as the one currently running
 $bool = $p-&gt;perl_is_same($perl_path);
 $bool = Probe::Perl-&gt;perl_is_same($perl_path);
 
 # Find a path to the currently-running perl
 $path = $p-&gt;find_perl_interpreter();
 $path = Probe::Perl-&gt;find_perl_interpreter();
 
 # Get @INC before run-time additions
 @paths = $p-&gt;perl_inc();
 @paths = Probe::Perl-&gt;perl_inc();
 
 # Get the general type of operating system
 $type = $p-&gt;os_type();
 $type = Probe::Perl-&gt;os_type();
 
 # Access Config.pm values
 $val = $p-&gt;config('foo');
 $val = Probe::Perl-&gt;config('foo');
 $p-&gt;config('foo' =&gt; 'bar');  # Set locally
 $p-&gt;config_revert('foo');  # Revert</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for obtaining information about the currently running perl interpreter. It originally began life as code in the &quot;Module::Build&quot; project, but has been externalized here for general use.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new Probe::Perl object and returns it. Most methods in the Probe::Perl packages are available as class methods, so you don't always need to create a new object. But if you want to create a mutable view of the &quot;Config.pm&quot; data, it's necessary to create an object to store the values in.</dd> 
<dt>config( $key [, $value] )</dt> 
<dd>Returns the &quot;Config.pm&quot; value associated with $key. If $value is also specified, then the value is set to $value for this view of the data. In this case, &quot;config()&quot; must be called as an object method, not a class method.</dd> 
<dt>config_revert( $key )</dt> 
<dd>Removes any user-assigned value in this view of the &quot;Config.pm&quot; data.</dd> 
<dt>find_perl_interpreter( )</dt> 
<dd>Returns the absolute path of this perl interpreter. This is actually sort of a tricky thing to discover sometimes - in these cases we use &quot;perl_is_same()&quot; to verify.</dd> 
<dt>perl_version( )</dt> 
<dd>Returns the version of this perl interpreter as a perl-styled version number using &quot;perl_version_to_float()&quot;. Uses $^V if your perl is recent enough, otherwise uses $].</dd> 
<dt>perl_version_to_float( $version )</dt> 
<dd>Formats $version as a perl-styled version number like 5.008001.</dd> 
<dt>perl_is_same( $perl )</dt> 
<dd>Given the name of a perl interpreter, this method determines if it has the same configuration as the one represented by the current perl instance. Usually this means it's exactly the same</dd> 
<dt>perl_inc( )</dt> 
<dd>Returns a list of directories in this perl's @INC path, <i>before</i> any entries from &quot;use lib&quot;, $ENV{PERL5LIB}, or &quot;-I&quot; switches are added.</dd> 
<dt>os_type( [$osname] )</dt> 
<dd>Returns a generic OS type (e.g. &quot;Unix&quot;, &quot;Windows&quot;, &quot;MacOS&quot;) for the given OS name. If no OS name is given it uses the value in $^O, which is the same as $Config{osname}.</dd>
</dl> <h2>AUTHOR</h2>
<p>Randy W. Sims &lt;randys@thepierianspring.org&gt;</p>
<p>Based partly on code from the Module::Build project, by Ken Williams &lt;kwilliams@cpan.org&gt; and others.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 Ken Williams and Randy Sims. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

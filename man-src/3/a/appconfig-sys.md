---
title: "AppConfig::Sys(3)"
name: "appconfig-sys"
section: "3"
letter: "a"
url: "/docs/linux/man/3-appconfig-sys/"
description: "AppConfig::Sys – Perl5 module defining platform-specific information and methods for other AppConfig::* modules."
---

<p>AppConfig::Sys – Perl5 module defining platform-specific information and methods for other AppConfig::* modules.</p> <h2>SYNOPSIS</h2>
<pre><code>    use AppConfig::Sys;
    my $sys = AppConfig::Sys-&gt;new();
    @fields = $sys-&gt;getpwuid($userid);
    @fields = $sys-&gt;getpwnam($username);</code></pre><h2>OVERVIEW</h2>
<p>AppConfig::Sys is a Perl5 module provides platform-specific information and operations as required by other AppConfig::* modules.</p>
<p>AppConfig::Sys is distributed as part of the AppConfig bundle.</p> <h2>DESCRIPTION</h2> <h3>USING THE AppConfig::Sys MODULE</h3>
<p>To import and use the AppConfig::Sys module the following line should appear in your Perl script:</p>

<pre>     use AppConfig::Sys;
</pre>
<p>AppConfig::Sys is implemented using object-oriented methods. A new AppConfig::Sys object is created and initialised using the AppConfig::Sys-&gt;<b>new()</b> method. This returns a reference to a new AppConfig::Sys object.</p>

<pre>    my $sys = AppConfig::Sys-&gt;new();
</pre>
<p>This will attempt to detect your operating system and create a reference to a new AppConfig::Sys object that is applicable to your platform. You may explicitly specify an operating system name to override this automatic detection:</p>

<pre>    $unix_sys = AppConfig::Sys-&gt;new(&quot;Unix&quot;);
</pre>
<p>Alternatively, the package variable $AppConfig::Sys::OS can be set to an operating system name. The valid operating system names are: Win32, VMS, Mac, OS2 and Unix. They are not case-specific.</p> <h3>AppConfig::Sys METHODS</h3>
<p>AppConfig::Sys defines the following methods:</p>
<dl> 
<dt><b>getpwnam()</b></dt> 
<dd>Calls the system function <b>getpwnam()</b> if available and returns the result. Returns undef if not available. The <b>can_getpwnam()</b> method can be called to determine if this function is available.</dd> 
<dt><b>getpwuid()</b></dt> 
<dd>Calls the system function <b>getpwuid()</b> if available and returns the result. Returns undef if not available. The <b>can_getpwuid()</b> method can be called to determine if this function is available.</dd>
</dl> <h2>AUTHOR</h2>
<p>Andy Wardley, &lt;abw@wardley.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2007 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 1997,1998 Canon Research Centre Europe Ltd.</p>
<p>This module is free software; you can redistribute it and/or modify it under the term of the Perl Artistic License.</p> <h2>SEE ALSO</h2>
<p>AppConfig, AppConfig::File</p>

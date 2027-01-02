---
title: "Sys::Info::OS(3)"
name: "sys-info-os"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-os/"
description: "Sys::Info::OS – Detailed os information."
---

<p>Sys::Info::OS</p> <h2>VERSION</h2>
<p>version 0.7810</p> <h2>SYNOPSIS</h2>
<pre><code>   use Sys::Info;
   my $info = Sys::Info-&gt;new;
   my $os   = $info-&gt;os(%options);</code></pre><p>or</p><pre><code>   use Sys::Info::OS;
   my $os = Sys::Info::OS-&gt;new(%options);</code></pre><p>Example:</p><pre><code>   use Data::Dumper;
   
   warn "Collected information can be incomplete\n" if $os-&gt;is_unknown;
   
   my %fs = $os-&gt;fs;
   print Data::Dumper-&gt;Dump([\%fs], ['*FILE_SYSTEM']);
   
   print "B1ll G4teZ rull4z!\n" if $os-&gt;is_windows;
   print "Pinguin detected!\n"  if $os-&gt;is_linux;
   if ( $os-&gt;is_windows ) {
      printf "This is a %s based system\n", $os-&gt;is_winnt ? 'NT' : '9.x';
   }
   printf "Operating System: %s\n", $os-&gt;name( long =&gt; 1 );
   
   my $user = $os-&gt;login_name( real =&gt; 1 ) || $os-&gt;login_name || 'User';
   print "$user, You've Got The P.O.W.E.R.!\n" if $os-&gt;is_root;
   
   if ( my $up = $os-&gt;uptime ) {
      my $tick = $os-&gt;tick_count;
      printf "Running since %s\n"   , scalar localtime $up;
      printf "Uptime: %.2f hours\n" , $tick / (60*60      ); # probably windows
      printf "Uptime: %.2f days\n"  , $tick / (60*60*24   ); # might be windows
      printf "Uptime: %.2f months\n", $tick / (60*60*24*30); # hmm... smells like tux
   }</code></pre><h2>DESCRIPTION</h2>
<p>Supplies detailed operating system information.</p> <h2>NAME</h2>
<p>Sys::Info::OS - Detailed os information.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Object constructor.</p> <h3>name</h3>
<p>Returns the OS name. Supports these named parameters: &quot;edition&quot;, &quot;long&quot;:</p>

<pre>   # also include the edition info if present
   $os-&gt;name( edition =&gt; 1 );
</pre>
<p>This will return the long OS name (with build number, etc.):</p>

<pre>   # also include the edition info if present
   $os-&gt;name( long =&gt; 1, edition =&gt; 1 );
</pre> <h3>version</h3>
<p>Returns the OS version.</p> <h3>build</h3>
<p>Returns the OS build number or build date, depending on the system.</p> <h3>uptime</h3>
<p>Returns the uptime as a unix timestamp.</p> <h3>tick_count</h3>
<p>Returns the uptime in seconds since the machine booted.</p> <h3>node_name</h3>
<p>Machine name</p> <h3>domain_name</h3>
<p>Returns the network domain name.</p>
<p>Synonyms:</p>
<dl> 
<dt>workgroup</dt> 

</dl> <h3>login_name</h3>
<p>Returns the name of the effective user. Supports parameters in &quot;name =&gt; value&quot; format. Accepted parameters: &quot;real&quot;:</p>

<pre>    my $user = $os-&gt;login_name( real =&gt; 1 ) || $os-&gt;login_name;
</pre> <h3>ip</h3>
<p>Returns the IP number.</p> <h3>fs</h3>
<p>Returns an info hash about the filesystem. The contents of the hash can vary among different systems.</p> <h3>host_name</h3> <h3>time_zone</h3> <h3>product_type</h3> <h3>bitness</h3>
<p>If successful, returns the bitness ( 32 or 64 ) of the OS. Returns false otherwise.</p> <h3>meta</h3>
<p>Returns a hash containing various informations about the OS.</p> <h3>cdkey</h3> <h3>locale</h3> <h2>UTILITY METHODS</h2>
<p>These are some useful utility methods.</p> <h3>is_windows</h3>
<p>Returns true if the os is windows. Synonyms:</p>
<dl> 
<dt>is_win32</dt> 
 
<dt>is_win</dt> 

</dl> <h3>is_winnt</h3>
<p>Returns true if the OS is a NT based system (NT/2000/XP/2003).</p>
<p>Always returns false if you are not under windows or you are not under a NT based system.</p> <h3>is_win95</h3>
<p>Returns true if the OS is a 9x based system (95/98/Me).</p>
<p>Always returns false if you are not under Windows or Windows9x.</p>
<p>Synonyms:</p>
<dl> 
<dt>is_win9x</dt> 

</dl> <h3>is_linux</h3>
<p>Returns true if the os is linux. Synonyms:</p>
<dl> 
<dt>is_lin</dt> 

</dl> <h3>is_bsd</h3>
<p>Returns true if the os is (free|open|net)bsd.</p> <h3>is_unknown</h3>
<p>Returns true if this module does not support the OS directly.</p> <h3>is_root</h3>
<p>Returns true if the current user has admin rights. Synonyms:</p>
<dl> 
<dt>is_admin</dt> 
 
<dt>is_admin_user</dt> 
 
<dt>is_adminuser</dt> 
 
<dt>is_root_user</dt> 
 
<dt>is_rootuser</dt> 
 
<dt>is_super_user</dt> 
 
<dt>is_superuser</dt> 
 
<dt>is_su</dt> 

</dl> <h2>CAVEATS</h2>
<ul> <li>I don't have access to all operating systems in the world, so this module (currently) only supports Windows, Linux and (Free)BSD. Windows support is better. If you want support for some other OS, you'll need to write the driver yourself. Anything other than natively supported systems will fall-back to the generic &quot;Unknown&quot; driver which has <i>very</i> limited capabilities.</li> <li><b>Win32::IsAdminUser()</b> implemented in 5.8.4 (However, it is possible to manually upgrade the &quot;Win32&quot; module). If your ActivePerl is older than this, &quot;is_admin&quot; method will always returns false. (There <i>may</i> be a workaround for that).</li> <li>Contents of the filesystem hash may change in further releases.</li> <li>Filesystem [Windows] <p>File system information can not be extracted under restricted environments. If this is the case, we'll get an <i>access is denied</i> error.</p> </li> <li>Bitness has some problems [Linux, BSD], especially on the os side.</li>
</ul> <h2>SEE ALSO</h2>
<p>Win32, POSIX, Sys::Info, Sys::Info::Device, &lt;http://msdn.microsoft.com/library/en-us/sysinfo/base/osversioninfoex_str.asp&gt;.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

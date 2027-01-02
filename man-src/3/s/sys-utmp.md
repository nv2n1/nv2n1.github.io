---
title: "Sys::Utmp(3)"
name: "sys-utmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-utmp/"
description: "Sys::Utmp – Object(ish) Interface to UTMP files."
---

<p>Sys::Utmp – Object(ish) Interface to UTMP files.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sys::Utmp;
  my $utmp = Sys::Utmp-&gt;new();
  while ( my $utent =  $utmp-&gt;getutent() )
  {
     if ( $utent-&gt;user_process )
     {
        print $utent-&gt;ut_user,"\n";
     }
   }
   $utmp-&gt;endutent;</code></pre><p>See also examples/pwho in the distribution directory.</p><h2>DESCRIPTION</h2>
<p>Sys::Utmp provides a vaguely object oriented interface to the Unix user accounting file ( sometimes /etc/utmp or /var/run/utmp). Whilst it would prefer to use the <b>getutent()</b> function from the systems C libraries it will attempt to provide its own if they are missing.</p>
<p>This may not be the module that you are looking for - there is a User::Utmp which provides a different procedural interface and may well be more complete for your purposes.</p> <h3>METHODS</h3>
<dl> 
<dt>new</dt> 
<dd>The constructor of the class. Arguments may be provided in Key =&gt; Value pairs : it currently takes one argument 'Filename' which will set the file which is to be used in place of that defined in _PATH_UTMP.</dd> 
<dt>getutent</dt> 
<dd>Iterates of the records in the utmp file returning a Sys::Utmp::Utent object for each record in turn - the methods that are available on these objects are descrived in the Sys::Utmp::Utent documentation. If called in a list context it will return a list containing the elements of th Utent entry rather than an object. If the import flag ':fields' is used then constants defining the indexes into this list will be defined, these are uppercase versions of the methods described in Sys::Utmp::Utent.</dd> 
<dt>setutent</dt> 
<dd>Rewinds the file pointer on the utmp filehandle so repeated searches can be done.</dd> 
<dt>endutent</dt> 
<dd>Closes the file handle on the utmp file.</dd> 
<dt>utmpname SCALAR filename</dt> 
<dd>Sets the file that will be used in place of that defined in _PATH_UTMP. It is not defined what will happen if this is done between two calls to <b>getutent()</b> - it is recommended that <b>endutent()</b> is called first.</dd>
</dl> <h3>EXPORT</h3>
<p>No methods or constants are exported by default.</p> <h3>Exportable constants</h3>
<p>These constants are exportable under the tag ':constants':</p>

<pre>     ACCOUNTING
     BOOT_TIME
     DEAD_PROCESS
     EMPTY
     INIT_PROCESS
     LOGIN_PROCESS
     NEW_TIME
     OLD_TIME
     RUN_LVL
     USER_PROCESS
</pre>
<p>These are the values that will be found in the ut_type field of the Sys::Utmp::Utent object.</p>
<p>These constants are exported under the tag ':fields' :</p>

<pre>     UT_USER
     UT_ID
     UT_LINE
     UT_PID
     UT_TYPE
     UT_HOST
     UT_TIME
</pre>
<p>These provide the indexes into the list returned when &quot;getutent&quot; is called in list context.</p> <h2>BUGS</h2>
<p>Probably. This module has been tested on Linux, Solaris, FreeBSD ,SCO Openserver and SCO UnixWare and found to work on those platforms. If you have difficulty building the module or it doesnt behave as expected then please contact the author including if appropriate your /usr/include/utmp.h</p>
<p>Patches to make this work better on any platform are always welcome. The source is managed at https://github.com/jonathanstowe/Sys-Utmp so feel free to fork and send a pull request.</p> <h2>AUTHOR</h2>
<p>Jonathan Stowe, &lt;jns@gellyfish.co.uk&gt;</p> <h2>LICENCE</h2>
<p>This Software is Copyright Netscalibur UK 2001, <br/> Jonathan Stowe 2001-2013</p>
<p>This Software is published as-is with no warranty express or implied.</p>
<p>This is free software and can be distributed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl. Sys::Utmp::Utent</p>

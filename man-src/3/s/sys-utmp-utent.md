---
title: "Sys::Utmp::Utent(3)"
name: "sys-utmp-utent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-utmp-utent/"
description: "Sys::Utmp::Utent – represent a single utmp entry"
---

<p>Sys::Utmp::Utent – represent a single utmp entry</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sys::Utmp;
  my $utmp = Sys::Utmp-&gt;new();
  while ( my $utent =  $utmp-&gt;getutent() )
  {
     if ( $utent-&gt;user_process )
     {
        print $utent-&gt;ut_user,"\n";
     }
   }
   $utmp-&gt;endutent;</code></pre><h2>DESCRIPTION</h2>
<p>As described in the Sys::Utmp documentation the getutent method returns an object of the type Sys::Utmp::Utent which provides methods for accessing the fields in the utmp record. There are also methods for determining the type of the record.</p>
<p>The access methods relate to the common names for the members of the C struct utent - those provided are the superset from the Gnu implementation and may not be available on all systems: where they are not they will return the empty string.</p>
<dl> 
<dt>ut_user</dt> 
<dd>Returns the use this record was created for if this is a record for a user process. Some systems may return other information depending on the record type. If no user was set this will be the empty string. If tainting is switched on with the '-T' switch to perl then this will be 'tainted' as it is possible that the user name came from an untrusted source.</dd> 
<dt>ut_id</dt> 
<dd>The identifier for this record - it might be the inittab tag or some other system dependent value.</dd> 
<dt>ut_line</dt> 
<dd>For user process records this will be the name of the terminalor line that the user is connected on.</dd> 
<dt>ut_pid</dt> 
<dd>The process ID of the process that created this record.</dd> 
<dt>ut_type</dt> 
<dd>The type of the record this will have a value corresponding to one of the constants (not all of these may be available on all systems and there may well be others which should be described in the getutent manpage or in /usr/include/utmp.h ) :</dd>
</dl> <dl> 
<dt>ACCOUNTING - record was created for system accounting purposes.</dt> 
 
<dt>BOOT_TIME - the record was created at boot time.</dt> 
 
<dt>DEAD_PROCESS - The process that created this record has terminated.</dt> 
 
<dt>EMPTY - record probably contains no other useful information.</dt> 
 
<dt>INIT_PROCESS - this is a record for process created by init.</dt> 
 
<dt>LOGIN_PROCESS - this record was created for a login process (e.g. getty).</dt> 
 
<dt>NEW_TIME - record created when the system time has been set.</dt> 
 
<dt>OLD_TIME - record recording the old tme when the system time has been set.</dt> 
 
<dt>RUN_LVL - records the time at which the current run level was started.</dt> 
 
<dt>USER_PROCESS - record created for a user process (e.g. a login )</dt> 

</dl> <p>for convenience Sys::Utmp::Utent provides methods which are lower case versions of the constant names which return true if the record is of that type.</p> <dl> 
<dt>ut_host</dt> 
<dd>On systems which support this the method will return the hostname of the host for which the process that created the record was started - for example for a telnet login. If taint checking has been turned on (with the -T switch to perl ) then this value will be tainted as it is possible that a remote user will be in control of the DNS for the machine they have logged in from. ( see perlsec for more on tainting )</dd> 
<dt>ut_time</dt> 
<dd>The time in epoch seconds wt which the record was created.</dd>
</dl> <h2>BUGS</h2>
<p>Probably. This module has been tested on Linux, Solaris, FreeBSD ,SCO Openserver and SCO UnixWare and found to work on those platforms. If you have difficulty building the module or it doesnt behave as expected then please contact the author including if appropriate your /usr/include/utmp.h</p> <h2>AUTHOR</h2>
<p>Jonathan Stowe, &lt;jns@gellyfish.co.uk&gt;</p> <h2>LICENCE</h2>
<p>This Software is Copyright Jonathan Stowe 2001-2013</p>
<p>This Software is published as-is with no warranty express or implied.</p>
<p>This is free software and can be distributed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perl. Sys::Utmp</p>

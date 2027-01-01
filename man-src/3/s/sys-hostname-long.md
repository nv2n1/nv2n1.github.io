---
title: "Sys::Hostname::Long(3)"
name: "sys-hostname-long"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-hostname-long/"
description: "Sys::Hostname::Long – Try every conceivable way to get full hostname"
---

<p>Sys::Hostname::Long – Try every conceivable way to get full hostname</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Hostname::Long;
    $host_long = hostname_long;</code></pre><h2>DESCRIPTION</h2>
<p>How to get the host full name in perl on multiple operating systems (mac, windows, unix* etc)</p> <h2>DISCUSSION</h2>
<p>This is the SECOND release of this code. It has an improved set of tests and improved interfaces - but it is still often failing to get a full host name. This of course is the reason I wrote the module, it is difficult to get full host names accurately on each system. On some systems (eg: Linux) it is dependent on the order of the entries in /etc/hosts.</p>
<p>To make it easier to test I have testall.pl to generate an output list of all methods. Thus even if the logic is incorrect, it may be possible to get the full name.</p>
<p>Attempt via many methods to get the systems full name. The Sys::Hostname class is the best and standard way to get the system hostname. However it is missing the long hostname.</p>
<p>Special thanks to <b>David Sundstrom</b> and <b>Greg Bacon</b> for the original Sys::Hostname</p> <h2>SUPPORT</h2>
<p>This is the original list of platforms tested.</p>

<pre>        MacOS           Macintosh Classic               OK
        Win32           MS Windows (95,98,nt,2000...)
                        98                              OK
        MacOS X         Macintosh 10                    OK
                        (other darwin)                  Probably OK (not tested)
        Linux           Linux UNIX OS                   OK
                        Sparc                           OK
        HPUX            H.P. Unix 10?                   Not Tested
        Solaris         SUN Solaris 7?                  OK (now)
        Irix            SGI Irix 5?                     Not Tested
        FreeBSD         FreeBSD                         OK
</pre>
<p>A new list has now been compiled of all the operating systems so that I can individually keep information on their success.</p>
<p>THIS IS IN NEED OF AN UPDATE AFTER NEXT RELEASE.</p>
<dl> 
<dt>Acorn - Not yet tested</dt> 
 
<dt>AIX - Not yet tested</dt> 
 
<dt>Amiga - Not yet tested</dt> 
 
<dt>Atari - Not yet tested</dt> 
 
<dt>AtheOS - Not yet tested</dt> 
 
<dt>BeOS - Not yet tested</dt> 
 
<dt>BSD - Not yet tested</dt> 
 
<dt>BSD/OS - Not yet tested</dt> 
 
<dt>Compaq - Not yet tested</dt> 
 
<dt>Cygwin - Not yet tested</dt> 
 
<dt>Concurrent - Not yet tested</dt> 
 
<dt>DG/UX - Not yet tested</dt> 
 
<dt>Digital - Not yet tested</dt> 
 
<dt>DEC OSF/1 - Not yet tested</dt> 
 
<dt>Digital UNIX - Not yet tested</dt> 
 
<dt>DYNIX/ptx - Not yet tested</dt> 
 
<dt>EPOC - Not yet tested</dt> 
 
<dt>FreeBSD - Not yet tested</dt> 
 
<dt>Fujitsu-Siemens - Not yet tested</dt> 
 
<dt>Guardian - Not yet tested</dt> 
 
<dt>HP - Not yet tested</dt> 
 
<dt>HP-UX - Not yet tested</dt> 
 
<dt>IBM - Not yet tested</dt> 
 
<dt>IRIX - Not yet tested - 3rd hand information might be ok.</dt> 
 
<dt>Japanese - Not yet tested</dt> 
 
<dt>JPerl - Not yet tested</dt> 
 
<dt>Linux</dt> 

</dl> <dl> 
<dt>Debian - Not yet tested</dt> 
 
<dt>Gentoo - Not yet tested</dt> 
 
<dt>Mandrake - Not yet tested</dt> 
 
<dt>Red Hat- Not yet tested</dt> 
 
<dt>Slackware - Not yet tested</dt> 
 
<dt>SuSe - Not yet tested</dt> 
 
<dt>Yellowdog - Not yet tested</dt> 

</dl> 
<dl> 
<dt>LynxOS - Not yet tested</dt> 
 
<dt>Mac OS - Not yet tested</dt> 
 
<dt>Mac OS X - OK 20040315 (v1.1)</dt> 
 
<dt>MachTen - Not yet tested</dt> 
 
<dt>Minix - Not yet tested</dt> 
 
<dt>MinGW - Not yet tested</dt> 
 
<dt>MiNT - Not yet tested</dt> 
 
<dt>MPE/iX - Not yet tested</dt> 
 
<dt>MS-DOS - Not yet tested</dt> 
 
<dt>MVS - Not yet tested</dt> 
 
<dt>NetBSD - Not yet tested</dt> 
 
<dt>NetWare - Not yet tested</dt> 
 
<dt>NEWS-OS - Not yet tested</dt> 
 
<dt>NextStep - Not yet tested</dt> 
 
<dt>Novell - Not yet tested</dt> 
 
<dt>NonStop - Not yet tested</dt> 
 
<dt>NonStop-UX - Not yet tested</dt> 
 
<dt>OpenBSD - Not yet tested</dt> 
 
<dt>ODT - Not yet tested</dt> 
 
<dt>OpenVMS - Not yet tested</dt> 
 
<dt>Open UNIX - Not yet tested</dt> 
 
<dt>OS/2 - Not yet tested</dt> 
 
<dt>OS/390 - Not yet tested</dt> 
 
<dt>OS/400 - Not yet tested</dt> 
 
<dt>OSF/1 - Not yet tested</dt> 
 
<dt>OSR - Not yet tested</dt> 
 
<dt>Plan 9 - Not yet tested</dt> 
 
<dt>Pocket PC - Not yet tested</dt> 
 
<dt>PowerMAX - Not yet tested</dt> 
 
<dt>Psion - Not yet tested</dt> 
 
<dt>QNX</dt> 

</dl> <dl> 
<dt>4 - Not yet tested</dt> 
 
<dt>6 (Neutrino) - Not yet tested</dt> 

</dl> 
<dl> 
<dt>Reliant UNIX - Not yet tested</dt> 
 
<dt>RISCOS - Not yet tested</dt> 
 
<dt>SCO - Not yet tested</dt> 
 
<dt>SGI - Not yet tested</dt> 
 
<dt>Symbian - Not yet tested</dt> 
 
<dt>Sequent - Not yet tested</dt> 
 
<dt>Siemens - Not yet tested</dt> 
 
<dt>SINIX - Not yet tested</dt> 
 
<dt>Solaris - Not yet tested</dt> 
 
<dt>SONY - Not yet tested</dt> 
 
<dt>Sun - Not yet tested</dt> 
 
<dt>Stratus - Not yet tested</dt> 
 
<dt>Tandem - Not yet tested</dt> 
 
<dt>Tru64 - Not yet tested</dt> 
 
<dt>Ultrix - Not yet tested</dt> 
 
<dt>UNIX - Not yet tested</dt> 
 
<dt>U/WIN - Not yet tested</dt> 
 
<dt>Unixware - Not yet tested</dt> 
 
<dt>VMS - Not yet tested</dt> 
 
<dt>VOS - Not yet tested</dt> 
 
<dt>Windows</dt> 

</dl> <dl> 
<dt>CE - Not yet tested</dt> 
 
<dt>3.1 - Not yet tested</dt> 
 
<dt>95 - Not yet tested</dt> 
 
<dt>98 - Not yet tested</dt> 
 
<dt>Me - Not yet tested</dt> 
 
<dt>NT - Not yet tested</dt> 
 
<dt>2000 - Not yet tested</dt> 
 
<dt>XP - Not yet tested</dt> 

</dl> 
<dl> 
<dt>z/OS - Not yet tested</dt> 

</dl> <h2>KNOWN LIMITATIONS</h2> <h3>Unix</h3>
<p>Most unix systems have trouble working out the fully qualified domain name as it to be configured somewhere in the system correctly. For example in most linux systems (debian, ?) the fully qualified name should be the first entry next to the ip number in /etc/hosts</p>

<pre>        192.168.0.1     fred.somwhere.special   fred
</pre>
<p>If it is the other way around, it will fail.</p> <h3>Mac</h3> <h2>TODO</h2>
<p>Contributions</p>

<pre>        David Dick
        Graeme Hart
        Piotr Klaban
        * Extra code from G
        * Dispatch table
        * List of all operating systems.
</pre>
<p>Solaris 	* Fall back 2 - TCP with DNS works ok 	* Also can read /etc/defaultdomain file</p> <h2>SEE ALSO</h2>
<pre>        L&lt;Sys::Hostname&gt;
</pre> <h2>AUTHOR</h2>
<p>Originally by Scott Penrose &lt;<i>scottp@dd.com.au</i>&gt;</p>
<p>Contributions: Michiel Beijen &lt;<i>michiel.beijen@gmail.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001,2004,2005,2015 Scott Penrose. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

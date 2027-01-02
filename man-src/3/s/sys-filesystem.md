---
title: "Sys::Filesystem(3)"
name: "sys-filesystem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-filesystem/"
description: "Sys::Filesystem – Retrieve list of filesystems and their properties"
---

<p>Sys::Filesystem – Retrieve list of filesystems and their properties</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use Sys::Filesystem ();
    
    # Method 1
    my $fs = Sys::Filesystem-&gt;new();
    my @filesystems = $fs-&gt;filesystems();
    for (@filesystems)
    {
        printf("%s is a %s filesystem mounted on %s\n",
                          $fs-&gt;mount_point($_),
                          $fs-&gt;format($_),
                          $fs-&gt;device($_)
                   );
    }
    
    # Method 2
    my $weird_fs = Sys::Filesystem-&gt;new(
                          fstab =&gt; '/etc/weird/vfstab.conf',
                          mtab  =&gt; '/etc/active_mounts',
                          xtab  =&gt; '/etc/nfs/mounts'
                    );
    my @weird_filesystems = $weird_fs-&gt;filesystems();
    
    # Method 3 (nice but naughty)
    my @filesystems = Sys::Filesystem-&gt;filesystems();</code></pre><h2>DESCRIPTION</h2>
<p>Sys::Filesystem is intended to be a portable interface to list and query filesystem names and their properties. At the time of writing there were only Solaris and Win32 modules available on CPAN to perform this kind of operation. This module hopes to provide a consistent API to list all, mounted, unmounted and special filesystems on a system, and query as many properties as possible with common aliases wherever possible.</p> <h2>INHERITANCE</h2>
<pre>  Sys::Filesystem
  ISA UNIVERSAL
</pre> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates a new Sys::Filesystem object. &quot;new&quot; accepts following optional key value pairs to help or force where mount information is gathered from. These values are not otherwise defaulted by the main Sys::Filesystem object, but left to the platform specific helper modules to determine as an exercise of common sense.</dd>
</dl> <dl> 
<dt>canondev</dt> 
<dd>Specify whether device path's shall be resolved when they're a symbolic link. <p>$Sys::Filesystem::CANONDEV is used when no key &quot;canondev&quot; is passed.</p> </dd> 
<dt>fstab</dt> 
<dd>Specify the full path and filename of the filesystem table (or fstab for short). Not all platforms have such a file and so this option may be ignored on some systems. <p>$Sys::Filesystem::FSTAB is used when no key &quot;fstab&quot; is passed.</p> </dd> 
<dt>mtab</dt> 
<dd>Specify the full path and filename of the mounted filesystem table (or mtab for short). Not all platforms have such a file and so this option may be ignored on some systems. <p>$Sys::Filesystem::MTAB is used when no key &quot;mtab&quot; is passed.</p> </dd> 
<dt>xtab</dt> 
<dd><b>DEPRECIATED</b> Specify the full path and filename of the mounted NFS filesystem table (or xtab for short). This is usually only pertinent to Unix bases systems. Not all helper modules will query NFS mounts as a separate exercise, and therefore this option may be ignored on some systems. <p><b>None</b> of the OS plugins use that tunable (anymore?), so now a warning is raised when it's used. The entire support will be removed not before 2015. Once that happened, using &quot;xtab&quot; will raise an exception.</p> </dd> 
<dt>aliases</dt> 
<dd>Overrides internal aliasing table used to match queries against OS plugin. This should be used only when dealing with closed source platform helper module(s).</dd>
</dl> 
<dl> 
<dt>supported</dt> 
<dd>Returns true if the operating system is supported by Sys::Filesystem. Unsupported operating systems may get less information, e.g. the mount state couldn't determined or which file system type is special isn't known.</dd>
</dl> <h3>Listing Filesystems</h3>
<dl> 
<dt><b>filesystems()</b></dt> 
<dd>Returns a list of all filesystem. May accept an optional list of key pair values in order to filter/restrict the results which are returned. The restrictions are evaluated to match as much as possible, so asking for regular and special file system (or mounted and special file systems), you'll get all. <p>For better understanding, please imagine the parameters like:</p>  <pre>  @fslist = $fs-&gt;filesystems( mounted =&gt; 1, special =&gt; 1 );
  # results similar as
  SELECT mountpoint FROM filesystems WHERE mounted = 1 OR special = 1
    </pre> <p>If you need other selection choices, please take a look at DBD::Sys.</p> <p>Valid values are as follows:</p> </dd>
</dl> <dl> 
<dt>device =&gt; &quot;string&quot;</dt> 
<dd>Returns only filesystems that are mounted using the device of &quot;string&quot;. For example:  <pre>    my $fdd_filesytem = Sys::Filesystem-&gt;filesystems(device =&gt; &quot;/dev/fd0&quot;);
    </pre> </dd> 
<dt>mounted =&gt; 1</dt> 
<dd>Returns only filesystems which can be confirmed as actively mounted. (Filesystems which are mounted). <p>The <b>mounted_filesystems()</b> method is an alias for this syntax.</p> </dd> 
<dt>unmounted =&gt; 1</dt> 
<dd>Returns only filesystems which cannot be confirmed as actively mounted. (Filesystems which are not mounted). <p>The <b>unmounted_filesystems()</b> method is an alias for this syntax.</p> </dd> 
<dt>special =&gt; 1</dt> 
<dd>Returns only filesystems which are regarded as special in some way. A filesystem is marked as special by the operating specific helper module. For example, a tmpfs type filesystem on one operating system might be regarded as a special filesystem, but not on others. Consult the documentation of the operating system specific helper module for further information about your system. (Sys::Filesystem::Linux for Linux or Sys::Filesystem::Solaris for Solaris etc). <p>This parameter is mutually exclusive to &quot;regular&quot;.</p> <p>The <b>special_filesystems()</b> method is an alias for this syntax.</p> </dd> 
<dt>regular =&gt; 1</dt> 
<dd>Returns only fileystems which are not regarded as special. (Normal filesystems). <p>This parameter is mutually exclusive to &quot;special&quot;.</p> <p>The <b>regular_filesystems()</b> method is an alias for this syntax.</p> </dd>
</dl> 
<dl> 
<dt><b>mounted_filesystems()</b></dt> 
<dd>Returns a list of all filesystems which can be verified as currently being mounted.</dd> 
<dt><b>unmounted_filesystems()</b></dt> 
<dd>Returns a list of all filesystems which cannot be verified as currently being mounted.</dd> 
<dt><b>special_filesystems()</b></dt> 
<dd>Returns a list of all fileystems which are considered special. This will usually contain meta and swap partitions like /proc and /dev/shm on Linux.</dd> 
<dt><b>regular_filesystems()</b></dt> 
<dd>Returns a list of all filesystems which are not considered to be special.</dd>
</dl> <h3>Filesystem Properties</h3>
<p>Available filesystem properties and their names vary wildly between platforms. Common aliases have been provided wherever possible. You should check the documentation of the specific platform helper module to list all of the properties which are available for that platform. For example, read the Sys::Filesystem::Linux documentation for a list of all filesystem properties available to query under Linux.</p>
<dl> 
<dt><b>mount_point()</b> or <b>filesystem()</b></dt> 
<dd>Returns the friendly name of the filesystem. This will usually be the same name as appears in the list returned by the <b>filesystems()</b> method.</dd> 
<dt><b>mounted()</b></dt> 
<dd>Returns boolean true if the filesystem is mounted.</dd> 
<dt><b>label()</b></dt> 
<dd>Returns the fileystem label. <p>This functionality may need to be retrofitted to some original OS specific helper modules as of Sys::Filesystem 1.12.</p> </dd> 
<dt><b>volume()</b></dt> 
<dd>Returns the volume that the filesystem belongs to or is mounted on. <p>This functionality may need to be retrofitted to some original OS specific helper modules as of Sys::Filesystem 1.12.</p> </dd> 
<dt><b>device()</b></dt> 
<dd>Returns the physical device that the filesystem is connected to.</dd> 
<dt><b>special()</b></dt> 
<dd>Returns boolean true if the filesystem type is considered &quot;special&quot;.</dd> 
<dt><b>type()</b> or <b>format()</b></dt> 
<dd>Returns the type of filesystem format. fat32, ntfs, ufs, hpfs, ext3, xfs etc.</dd> 
<dt><b>options()</b></dt> 
<dd>Returns the options that the filesystem was mounted with. This may commonly contain information such as read-write, user and group settings and permissions.</dd> 
<dt><b>mount_order()</b></dt> 
<dd>Returns the order in which this filesystem should be mounted on boot.</dd> 
<dt><b>check_order()</b></dt> 
<dd>Returns the order in which this filesystem should be consistency checked on boot.</dd> 
<dt><b>check_frequency()</b></dt> 
<dd>Returns how often this filesystem is checked for consistency.</dd>
</dl> <h2>OS SPECIFIC HELPER MODULES</h2> <h3>Dummy</h3>
<p>The Dummy module is there to provide a default failover result to the main Sys::Filesystem module if no suitable platform specific module can be found or successfully loaded. This is the last module to be tried, in order of platform, Unix (if not on Win32), and then Dummy.</p> <h3>Unix</h3>
<p>The Unix module is intended to provide a &quot;best guess&quot; failover result to the main Sys::Filesystem module if no suitable platform specific module can be found, and the platform is not 'MSWin32'.</p>
<p>This module requires additional work to improve it's guestimation abilities.</p> <h3>Darwin</h3>
<p>First written by Christian Renz &lt;crenz@web42.com&gt;.</p> <h3>Win32</h3>
<p>Provides &quot;mount_point&quot; and &quot;device&quot; of mounted filesystems on Windows.</p> <h3>AIX</h3>
<p>Please be aware that the AIX /etc/filesystems file has both a &quot;type&quot; and &quot;vfs&quot; field. The &quot;type&quot; field should not be confused with the filesystem format/type (that is stored in the &quot;vfs&quot; field). You may wish to use the &quot;format&quot; field when querying for filesystem types, since it is aliased to be more reliable accross different platforms.</p> <h3>Other</h3>
<p>Linux, Solaris, Cygwin, FreeBSD, NetBSD, HP-UX.</p> <h3>OS Identifiers</h3>
<p>The following list is taken from perlport. Please refer to the original source for the most up to date version. This information should help anyone who wishes to write a helper module for a new platform. Modules should have the same name as ^O in title caps. Thus 'openbsd' becomes 'Openbsd.pm'.</p> <h2>REQUIREMENTS</h2>
<p>Sys::Filesystem requires Perl &gt;= 5.6 to run.</p> <h2>TODO</h2>
<p>Add support for Tru64, MidnightBSD, Haiku, Minix, DragonflyBSD and OpenBSD. Please contact me if you would like to provide code for these operating systems.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Sys::Filesystem
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Sys-Filesystem&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Sys-Filesystem&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/s/Sys-Filesystem&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Sys-Filesystem/&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>perlport, Solaris::DeviceTree, Win32::DriveInfo, Sys::Filesystem::MountPoint</p> <h2>AUTHOR</h2>
<p>Nicola Worthington &lt;nicolaw@cpan.org&gt; - &lt;http://perlgirl.org.uk&gt;</p>
<p>Jens Rehsack &lt;rehsack@cpan.org&gt; - &lt;http://www.rehsack.de/&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>See CREDITS in the distribution tarball.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2005,2006 Nicola Worthington.</p>
<p>Copyright 2008-2020 Jens Rehsack.</p>
<p>This software is licensed under The Apache Software License, Version 2.0.</p>
<p>&lt;http://www.apache.org/licenses/LICENSE-2.0&gt;</p>

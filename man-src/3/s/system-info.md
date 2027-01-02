---
title: "System::Info(3)"
name: "system-info"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-info/"
description: "System::Info – Factory for system specific information objects"
---

<p>System::Info – Factory for system specific information objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use System::Info;
    my $si = System::Info-&gt;new;
    printf "Hostname:              %s\n", $si-&gt;host;
    printf "Number of CPU's:       %s\n", $si-&gt;ncpu;
    printf "Processor type:        %s\n", $si-&gt;cpu_type; # short
    printf "Processor description: %s\n", $si-&gt;cpu;      # long
    printf "OS and version:        %s\n", $si-&gt;os;</code></pre><p>or</p><pre><code>    use System::Info qw( sysinfo );
    printf "[%s]\n", sysinfo ();</code></pre><p>or</p><pre><code>    $ perl -MSystem::Info=si_uname -le print+si_uname</code></pre><h2>DESCRIPTION</h2>
<p>System::Info tries to present system-related information, like number of CPU's, architecture, OS and release related information in a system-independent way. This releases the user of this module of the need to know if the information comes from Windows, Linux, HP-UX, AIX, Solaris, Irix, or VMS, and if the architecture is i386, x64, pa-risc2, or arm.</p> <h2>METHODS</h2> <h3>System::Info-&gt;new</h3>
<p>Factory method, with fallback to the information in &quot;POSIX::uname ()&quot;.</p> <h3>sysinfo</h3>
<p>&quot;sysinfo&quot; returns a string with &quot;host&quot;, &quot;os&quot; and &quot;cpu_type&quot;.</p> <h3>sysinfo_hash</h3>
<p>&quot;sysinfo_hash&quot; returns a hash reference with basic system information, like:</p>

<pre>  { cpu       =&gt; 'Intel(R) Core(TM) i7-6820HQ CPU @ 2.70GHz (GenuineIntel 2700MHz)',
    cpu_count =&gt; '1 [8 cores]',
    cpu_cores =&gt; 8,
    cpu_type  =&gt; 'x86_64',
    distro    =&gt; 'openSUSE Tumbleweed 20171030',
    hostname  =&gt; 'foobar',
    os        =&gt; 'linux - 4.13.10-1-default [openSUSE Tumbleweed 20171030]',
    osname    =&gt; 'Linux',
    osvers    =&gt; '4.13.10-1-default'
    }
</pre>
<p>The &quot;cpu_cores&quot; count refers to logical cores. On MacOS there is also a &quot;physical_cores&quot; count, which will be the same as &quot;cpu_cores&quot; for Apple Silicon, but not for an Intel Mac with SMT enabled:</p>

<pre>  { cpu            =&gt; 'Quad-Core Intel Core i7 (2 GHz)',
    cpu_count      =&gt; '1 [4 cores]',
    cpu_cores      =&gt; '8',
    physical_cores =&gt; '4',
    cpu_type       =&gt; 'x86_64',
    distro         =&gt; 'Darwin 11.7.10',
    hostname       =&gt; '192.168.1.6',
    os             =&gt; 'darwin - 20.6.0 (Mac OS X - macOS 11.7.10 (20G1427))',
    osname         =&gt; 'Darwin',
    osvers         =&gt; '11.7.10'
    }
</pre> <h3>si_uname (@args)</h3>
<p>This class gathers most of the <a href="/docs/linux/man/1-uname/">uname</a>(1) info, make a comparable version. Takes almost the same arguments:</p>

<pre>    a for all (can be omitted)
    n for nodename
    s for os name and version
    m for cpu name
    c for cpu count
    p for cpu_type
</pre> <h2>SEE ALSO</h2>
<p>There are more modules that provide system and/or architectural information.</p>
<p>Where System::Info aims at returning the information that is useful for bug reports, some other modules focus on a single aspect (possibly with way more variables and methods than System::Info does supports), or are limited to use on a specific architecture, like Windows or Linux.</p>
<p>Here are some of the alternatives and how to replace that code with what System::Info offers. Not all returned values will be exactly the same.</p> <h3>Sys::Hostname</h3>
<pre> use Sys::Hostname;
 say &quot;Hostname: &quot;, hostname;
 -&gt;
 use System::Info;
 my $si = System::Info-&gt;new;
 say &quot;Hostname: &quot;, $si-&gt;host;
</pre>
<p>Sys::Hostname is a CORE module, and will always be available.</p> <h3>Unix::Processors</h3>
<pre> use Unix::Processors;
 my $up = Unix::Processors-&gt;new;
 say &quot;CPU type : &quot;, $up-&gt;processors-&gt;[0]-&gt;type; # Intel(R) Core(TM) i7-6820HQ CPU @ 2.70GHz
 say &quot;CPU count: &quot;, $up-&gt;max_physical;          # 4
 say &quot;CPU cores: &quot;, $up-&gt;max_online;            # 8
 say &quot;CPU speed: &quot;, $up-&gt;max_clock;             # 2700
 -&gt;
 use System::Info;
 my $si = System::Info-&gt;new;
 say &quot;CPU type : &quot;, $si-&gt;cpu;
 say &quot;CPU count: &quot;, $si-&gt;ncpu;
 say &quot;CPU cores: &quot;, $si-&gt;ncore;
 say &quot;CPU speed: &quot;, $si-&gt;cpu =~ s{^.*\b([0-9.]+)\s*[A-Z]Hz.*}{$1}r;
</pre>
<p>The number reported by max_physical is inaccurate for modern CPU's</p> <h3>Sys::Info</h3>
<p>Sys::Info has a somewhat rigid configuration, which causes it to fail installation on e.g. (modern versions of) CentOS and openSUSE Tumbleweed.</p>
<p>It aims at returning a complete set of information, but as I cannot install it on openSUSE Tumbleweed, I cannot test it and show the analogies.</p> <h3>Sys::CPU</h3>
<pre> use Sys::CPU;
 say &quot;CPU type : &quot;, Sys::CPU::cpu_type;  # Intel(R) Core(TM) i7-6820HQ CPU @ 2.70GHz
 say &quot;CPU count: &quot;, Sys::CPU::cpu_count; # 8
 say &quot;CPU speed: &quot;, Sys::CPU::cpu_clock; # 2700
 -&gt;
 use System::Info;
 my $si = System::Info-&gt;new;
 say &quot;CPU type : &quot;, $si-&gt;get_cpu;         # or -&gt;cpu
 say &quot;CPU count: &quot;, $si-&gt;get_core_count;  # or -&gt;ncore
 say &quot;CPU speed: &quot;, $si-&gt;get_cpu =~ s{^.*\b([0-9.]+)\s*[A-Z]Hz.*}{$1}r;
</pre>
<p>The speed reported by Sys::CPU is the <i>current</i> speed, and it will change from call to call. YMMV.</p>
<p>Sys::CPU is not available on CPAN anymore, but you can still get is from BackPAN.</p> <h3>Devel::Platform::Info</h3>
<p>Devel::Platform::Info derives information from the files &quot;/etc/issue&quot;, &quot;/etc/.issue&quot; and the output of the commands &quot;uname -a&quot; (and &quot;-m&quot;, &quot;-o&quot;, &quot;-r&quot;, and &quot;-s&quot;) and &quot;lsb_release -a&quot;. It returns no information on CPU type, CPU speed, or Memory.</p>

<pre> use Devel::Platform::Info;
 my $info = Devel::Platform::Info-&gt;new-&gt;get_info ();
 # { archname =&gt; 'x86_64',
 #   codename =&gt; 'n/a',
 #   is32bit  =&gt; 0,
 #   is64bit  =&gt; 1,
 #   kernel   =&gt; 'linux-5.17.4-1-default',
 #   kname    =&gt; 'Linux',
 #   kvers    =&gt; '5.17.4-1-default',
 #   osflag   =&gt; 'linux',
 #   oslabel  =&gt; 'openSUSE',
 #   osname   =&gt; 'GNU/Linux',
 #   osvers   =&gt; '20220426',
 #   }
 -&gt;
 use System::Info;
 my $si = System::Info-&gt;new;
 my $info = {
    archname =&gt; $si-&gt;cpu_type,       # x86_64
    codename =&gt; undef,
    is32bit  =&gt; undef,
    is64bit  =&gt; undef,
    kernel   =&gt; &quot;$^O-&quot;.$si-&gt;_osvers, # linux-5.17.4-1-default
    kname    =&gt; $si-&gt;_osname,        # Linux
    kvers    =&gt; $si-&gt;_osvers,        # 5.17.4-1-default
    osflag   =&gt; $^O,                 # linux
    oslabel  =&gt; $si-&gt;distro,         # openSUSE Tumbleweed 20220426
    osname   =&gt; undef,
    osvers   =&gt; $si-&gt;distro,         # openSUSE Tumbleweed 20220426
    };
</pre> <h3>Devel::CheckOS</h3>
<p>This one does not return the OS information as such, but features an alternative to $^O.</p> <h3>Sys::OsRelease</h3>
<p>Interface to FreeDesktop.Org's os-release standard.</p>

<pre> use Sys::OsRealease;
 Sys::OsRelease-&gt;init;
 my $i = Sys::OsRelease-&gt;instance;
 say $i-&gt;ansi_color;                 # 0;32
 say $i-&gt;bug_report_url;             # https://bugs.opensuse.org
 say $i-&gt;cpe_name;                   # cpe:/o:opensuse:tumbleweed:20220426
 say $i-&gt;documentation_url;          # https://en.opensuse.org/Portal:Tumbleweed
 say $i-&gt;home_url;                   # https://www.opensuse.org/
 say $i-&gt;id;                         # opensuse-tumbleweed
 say $i-&gt;id_like;                    # opensuse suse
 say $i-&gt;logo;                       # distributor-logo-Tumbleweed
 say $i-&gt;name;                       # openSUSE Tumbleweed
 say $i-&gt;pretty_name;                # openSUSE Tumbleweed
 say $i-&gt;version_id;                 # 20220426
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>(c) 2016-2026, Abe Timmerman &amp; H.Merijn Brand, All rights reserved.</p>
<p>With contributions from Jarkko Hietaniemi, Campo Weijerman, Alan Burlison, Allen Smith, Alain Barbet, Dominic Dunlop, Rich Rauenzahn, David Cantrell.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See:</p>
<ul> <li>&lt;http://www.perl.com/perl/misc/Artistic.html&gt;</li> <li>&lt;http://www.gnu.org/copyleft/gpl.html&gt;</li>
</ul>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

---
title: "Rex::Commands::Gather(3)"
name: "rex-commands-gather"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-gather/"
description: "Rex::Commands::Gather – Hardware and Information gathering"
---

<p>Rex::Commands::Gather – Hardware and Information gathering</p> <h2>DESCRIPTION</h2>
<p>With this module you can gather hardware and software information.</p>
<p>All these functions will not be reported. These functions don't modify anything.</p> <h2>SYNOPSIS</h2>
<pre><code> operating_system_is("SuSE");</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>get_operating_system</h3>
<p>Will return the current operating system name.</p>

<pre> task &quot;get-os&quot;, &quot;server01&quot;, sub {
   say get_operating_system();
 };
</pre>
<p>Aliased by <b>operating_system()</b>.</p> <h3>operating_system</h3>
<p>Alias for <b>get_operating_system()</b></p> <h3>get_system_information</h3>
<p>Will return a hash of all system information. These Information will be also used by the template function.</p> <h3>kernelname</h3>
<p>Will return the kernel name of the operating system. For example on a linux system it will return <i>Linux</i>.</p> <h3>dump_system_information</h3>
<p>This function dumps all known system information on stdout.</p> <h3>operating_system_is($string)</h3>
<p>Will return 1 if the operating system is $string.</p>

<pre> task &quot;is_it_suse&quot;, &quot;server01&quot;, sub {
   if( operating_system_is(&quot;SuSE&quot;) ) {
     say &quot;This is a SuSE system.&quot;;
   }
 };
</pre> <h3><b>operating_system_version()</b></h3>
<p>Will return the os release number as an integer. For example, it will convert 5.10 to 510, 10.04 to 1004 or 6.0.3 to 603.</p>

<pre> task &quot;prepare&quot;, &quot;server01&quot;, sub {
   if( operating_system_version() &gt;= 510 ) {
     say &quot;OS Release is higher or equal to 510&quot;;
   }
 };
</pre> <h3><b>operating_system_release()</b></h3>
<p>Will return the os release number as is.</p> <h3>network_interfaces</h3>
<p>Return an HashRef of all the networkinterfaces and their configuration.</p>

<pre> task &quot;get_network_information&quot;, &quot;server01&quot;, sub {
   my $net_info = network_interfaces();
 };
</pre>
<p>You can iterate over the devices as follow</p>

<pre> my $net_info = network_interfaces();
 for my $dev ( keys %{ $net_info } ) {
   say &quot;$dev has the ip: &quot; . $net_info-&gt;{$dev}-&gt;{&quot;ip&quot;} . &quot; and the netmask: &quot; . $net_info-&gt;{$dev}-&gt;{&quot;netmask&quot;};
 }
</pre> <h3>memory</h3>
<p>Return an HashRef of all memory information.</p>

<pre> task &quot;get_memory_information&quot;, &quot;server01&quot;, sub {
   my $memory = memory();
   say &quot;Total:  &quot; . $memory-&gt;{&quot;total&quot;};
   say &quot;Free:   &quot; . $memory-&gt;{&quot;free&quot;};
   say &quot;Used:   &quot; . $memory-&gt;{&quot;used&quot;};
   say &quot;Cached:  &quot; . $memory-&gt;{&quot;cached&quot;};
   say &quot;Buffers: &quot; . $memory-&gt;{&quot;buffers&quot;};
 };
</pre> <h3>is_freebsd</h3>
<p>Returns true if the target system is a FreeBSD.</p>

<pre> task &quot;foo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_freebsd) {
     say &quot;This is a freebsd system...&quot;;
   }
   else {
     say &quot;This is not a freebsd system...&quot;;
   }
 };
</pre> <h3>is_redhat</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_redhat) {
     # do something on a redhat system (like RHEL, Fedora, CentOS, Scientific Linux
   }
 };
</pre> <h3>is_fedora</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_fedora) {
     # do something on a fedora system
   }
 };
</pre> <h3>is_suse</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_suse) {
     # do something on a suse system
   }
 };
</pre> <h3>is_mageia</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_mageia) {
     # do something on a mageia system (or other Mandriva followers)
   }
 };
</pre> <h3>is_debian</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_debian) {
     # do something on a debian system
   }
 };
</pre> <h3>is_alt</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_alt) {
     # do something on a ALT Linux system
   }
 };
</pre> <h3>is_netbsd</h3>
<p>Returns true if the target system is a NetBSD.</p>

<pre> task &quot;foo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_netbsd) {
     say &quot;This is a netbsd system...&quot;;
   }
   else {
     say &quot;This is not a netbsd system...&quot;;
   }
 };
</pre> <h3>is_openbsd</h3>
<p>Returns true if the target system is an OpenBSD.</p>

<pre> task &quot;foo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_openbsd) {
     say &quot;This is an openbsd system...&quot;;
   }
   else {
     say &quot;This is not an openbsd system...&quot;;
   }
 };
</pre> <h3>is_linux</h3>
<p>Returns true if the target system is a Linux System.</p>

<pre> task &quot;prepare&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_linux) {
    say &quot;This is a linux system...&quot;;
   }
   else {
    say &quot;This is not a linux system...&quot;;
   }
 };
</pre> <h3>is_bsd</h3>
<p>Returns true if the target system is a BSD System.</p>

<pre> task &quot;prepare&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_bsd) {
    say &quot;This is a BSD system...&quot;;
   }
   else {
    say &quot;This is not a BSD system...&quot;;
   }
 };
</pre> <h3>is_solaris</h3>
<p>Returns true if the target system is a Solaris System.</p>

<pre> task &quot;prepare&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   if(is_solaris) {
    say &quot;This is a Solaris system...&quot;;
   }
   else {
    say &quot;This is not a Solaris system...&quot;;
   }
 };
</pre> <h3>is_windows</h3>
<p>Returns true if the target system is a Windows System.</p> <h3>is_openwrt</h3>
<p>Returns true if the target system is an OpenWrt System.</p> <h3>is_gentoo</h3>
<p>Returns true if the target system is a Gentoo System.</p> <h3>is_arch</h3>
<pre> task &quot;foo&quot;, &quot;server1&quot;, sub {
   if(is_arch) {
     # do something on a arch system
   }
 };
</pre> <h3>is_void</h3>
<p>Returns true if the target system is a Void Linux system.</p>

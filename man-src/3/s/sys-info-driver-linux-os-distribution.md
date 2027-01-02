---
title: "Sys::Info::Driver::Linux::OS::Distribution(3)"
name: "sys-info-driver-linux-os-distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-driver-linux-os-distribution/"
description: "Sys::Info::Driver::Linux::OS::Distribution – Linux distribution probe"
---

<p>Sys::Info::Driver::Linux::OS::Distribution – Linux distribution probe</p> <h2>VERSION</h2>
<p>version 0.7911</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Info::Driver::Linux::OS::Distribution;
    my $distro = Sys::Info::Driver::Linux::OS::Distribution-&gt;new;
    my $name   = $distro-&gt;name;
    if( $name ) {
        my $version = $distro-&gt;version;
        print "you are running $distro, version $version\n";
    }
    else {
        print "distribution unknown\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple module that tries to guess on what linux distribution we are running by looking for release's files in /etc. It now looks for 'lsb-release' first as that should be the most correct and adds ubuntu support. Secondly, it will look for the distro specific files.</p>
<p>It currently recognizes slackware, debian, suse, fedora, redhat, turbolinux, yellowdog, knoppix, mandrake, conectiva, immunix, tinysofa, va-linux, trustix, adamantix, yoper, arch-linux, libranet, gentoo, ubuntu and redflag.</p>
<p>It has function to get the version for debian, suse, redhat, gentoo, slackware, redflag and ubuntu(lsb). People running unsupported distro's are greatly encouraged to submit patches.</p> <h2>METHODS</h2> <h3>build</h3> <h3>build_date</h3> <h3>edition</h3> <h3>kernel</h3> <h3>manufacturer</h3> <h3>name</h3> <h3>new</h3> <h3>raw_name</h3> <h3>version</h3> <h2>TODO</h2>
<p>Add the capability of recognize the version of the distribution for all recognized distributions.</p> <h2>Linux::Distribution AUTHORS</h2>
<p>Some parts of this module were originally taken from &quot;Linux::Distribution&quot; and it's authors are:</p>

<pre>    Alberto Re       E&lt;lt&gt;alberto@accidia.netE&lt;gt&gt;
    Judith Lebzelter E&lt;lt&gt;judith@osdl.orgE&lt;gt&gt;
    Alexandr Ciornii E&lt;lt&gt;alexchorny@gmail.com&lt;gt&gt;
</pre> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

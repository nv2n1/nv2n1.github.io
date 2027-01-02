---
title: "aptitude-robot(8)"
name: "aptitude-robot"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aptitude-robot/"
description: "aptitude-robot – automate package choice management"
---

<p>aptitude-robot – automate package choice management</p> <h2>SYNOPSIS</h2>
<p>aptitude-robot [options]</p><p>aptitude-robot --help</p><h2>DESCRIPTION</h2>
<p>aptitude-robot uses configuration files to install and remove Debian software packages automatically. This allows hands-off setup and maintenance of workstations and servers. Create package lists in a development environment and copy the package lists over to the production machines. aptitude-robot will then make sure that the packages mentioned in the lists are installed or removed as indicated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--force-install</b></dt> 
<dd>give priority to install(+), remove(-), and purge(_) actions over keep(:) and hold(=)</dd> 
<dt><b>--config-dir </b><b><i>/path/to/config/dir</i></b></dt> 
<dd>specify an alternate configuration directory. Defaults to <i>/etc/aptitude-robot</i></dd> 
<dt><b>--show-cmdline</b></dt> 
<dd>only show the command that would be executed</dd> 
<dt><b>--help</b></dt> 
<dd>Prints this page.</dd> 
<dt><i>other options</i></dt> 
<dd>any option not recognized by aptitude-robot itself is passed through to aptitude. The options <b>-q</b> and <b>-s</b> are likely to be used occasionally. See <b>aptitude</b>(8) for details.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The configuration directory given by the &quot;--config-dir&quot; (or <i>/etc/aptitude-robot</i> by default) must contain a directory named <i>pkglist.d</i>. This directory may have several package list files that are chosen according to the criteria of <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8). They are concatenated in the order given by <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
<p>Each line shall contain an action and a package name separated by white space. The actions are those used by the &quot;aptitude&quot; command line interface (see aptitude documentation). Typically they are:</p>
<p><i>+ package # install package</i></p>
<p><i>+M package # install package and mark it as automatically installed</i></p>
<p><i>- package # remove package</i></p>
<p><i>_ package # purge package</i></p>
<p><i>: package # keep package at current version</i></p>
<p><i>= package # mark a package as &quot;hold&quot;, i.e., prevent automatic updates</i></p>
<p>If a package is mentioned several times the last entry will determine the action. If the &quot;--force-install&quot; option is given the keep(:) and hold(=) actions are given lower priority, i.e., the appear only when no other action for the package is specified.</p>
<p>A &quot;#&quot; character starts a comment extending to the end of line. Empty lines or extra white space at the beginning or end of line is ignored.</p>
<p>Optionally the configuration directory may contain a file name <i>options</i> containing extra options given to aptitude in the form of one option per line.</p>
<p>Optionally the configuration directory may contain two directories <i>triggers.pre</i> and <i>triggers.post</i> with scripts that are executed by <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) before and after aptitude respectively.</p> <h2>SEE ALSO</h2>
<p><b>aptitude</b>(8), <b>aptitude-robot-session</b>(8)</p> <h2>AUTHORS</h2>
<p>Elmar S. Heeb &lt;elmar@heebs.ch&gt; and Axel Beckert &lt;abe@debian.org&gt;</p>

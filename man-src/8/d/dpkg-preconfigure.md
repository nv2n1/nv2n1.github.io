---
title: "dpkg-preconfigure(8)"
name: "dpkg-preconfigure"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dpkg-preconfigure/"
description: "dpkg-preconfigure – let packages ask questions prior to their installation"
---

<p>dpkg-preconfigure – let packages ask questions prior to their installation</p> <h2>SYNOPSIS</h2>
<pre><code> dpkg-preconfigure [options] package.deb
 dpkg-preconfigure --apt</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-preconfigure</b> lets packages ask questions before they are installed. It operates on a set of debian packages, and all packages that use cdebconf will have their config script run so they can examine the system and ask questions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i>type</i>, <b>--frontend=</b><i>type</i></dt> 
<dd>Select the frontend to use.</dd> 
<dt><b>-p</b><i>value</i>, <b>--priority=</b><i>value</i></dt> 
<dd>Set the lowest priority of questions you are interested in. Any questions with a priority below the selected priority will be ignored and their default answers will be used.</dd> 
<dt><b>--apt</b></dt> 
<dd>Run in apt mode. It will expect to read a set of package filenames from stdin, rather than getting them as parameters. Typically this is used to make apt run dpkg-preconfigure on all packages before they are installed. To do this, add something like this to /etc/apt/apt.conf:  <pre> // Pre-configure all packages before
 // they are installed.
 DPkg::Pre-Install-Pkgs {
        &quot;dpkg-preconfigure --apt --priority=low&quot;;
 };
    </pre> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cdebconf</b>(7)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p> <h2>HISTORY</h2>
<p>This manpage was &quot;borrowed&quot; from debconf.</p>

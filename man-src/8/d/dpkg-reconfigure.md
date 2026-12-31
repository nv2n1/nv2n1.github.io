---
title: "dpkg-reconfigure(8)"
name: "dpkg-reconfigure"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dpkg-reconfigure/"
description: "dpkg-reconfigure – reconfigure an already installed package"
---

<p>dpkg-reconfigure – reconfigure an already installed package</p> <h2>SYNOPSIS</h2>
<pre><code> dpkg-reconfigure [options] packages</code></pre><h2>DESCRIPTION</h2>
<p><b>dpkg-reconfigure</b> reconfigures packages after they have already been installed. Pass it the names of a package or packages to reconfigure.</p>
<p>This has the same effect as re-installing the package, basically. I hope one day this will be called by dpkg --reconfigure</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i>type</i>, <b>--frontend=</b><i>type</i></dt> 
<dd>Select the frontend to use. The default frontend can be permanently changed by:  <pre> dpkg-reconfigure cdebconf
    </pre> <p>Note that if you normally have cdebconf set to use the noninteractive frontend, dpkg-reconfigure will use the dialog frontend instead, so you actually get to reconfigure the package.</p> </dd> 
<dt><b>-p</b><i>value</i>, <b>--priority=</b><i>value</i></dt> 
<dd>Specify the minimum priority of question that will be displayed. dpkg-reconfigure normally shows low priority questions no matter what your default priority is.</dd> 
<dt><b>--all</b></dt> 
<dd>Reconfigure all installed packages that use cdebconf. Warning: this may take a long time.</dd> 
<dt><b>-u</b>, <b>--unseen-only</b></dt> 
<dd>By default, all questions are shown, even if they have already been answered. If this parameter is set though, only questions that have not yet been seen will be asked.</dd> 
<dt><b>--force</b></dt> 
<dd>Force dpkg-reconfigure to reconfigure a package even if the package is in an inconsistent or broken state. Use with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage help.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cdebconf</b>(7)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p> <h2>HISTORY</h2>
<p>This manpage was &quot;borrowed&quot; from debconf.</p>

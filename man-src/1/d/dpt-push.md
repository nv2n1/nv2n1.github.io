---
title: "dpt-push(1)"
name: "dpt-push"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-push/"
description: "dpt-push – push relevant packaging refs to origin Git remote"
---

<p>dpt-push – push relevant packaging refs to origin Git remote</p> <h2>SYNOPSIS</h2>
<p>dpt push [ git argument... ]</p><p>To be run from packaging working directory.</p><h2>DESCRIPTION</h2>
<p><b>dpt push</b> pushes the following refs to the &quot;origin&quot; remote:</p>
<dl> 
<dt>&quot;master&quot; branch (or whatever is set to debian-branch in gbp.conf)</dt> 
 
<dt>&quot;upstream&quot; branch (or whatever is set to upstream-branch in gbp.conf)</dt> 
 
<dt>&quot;pristine-tar&quot; branch</dt> 
 
<dt>tags named &quot;debian/*&quot; (or whatever is set to debian-tag in gbp.conf)</dt> 
 
<dt>tags named &quot;upstream/*&quot; (or whatever is set to upstream-tag in gbp.conf)</dt> 
 
<dt>all tags, if the package's source format is &quot;3.0 (native)&quot;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright: 2013-2015, Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>Copyright: 2013-2015, Axel Beckert &lt;abe@debian.org&gt;</p>
<p>Copyright: 2015-2018, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>License: Artistic or GPL-1+</p>

---
title: "gitdpkgname(1)"
name: "gitdpkgname"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitdpkgname/"
description: "gitdpkgname – GNU Interactive Tools - gitdpkgname helper script"
---

<p>gitdpkgname – GNU Interactive Tools - gitdpkgname helper script</p> <h2>SYNTAX</h2>
<p><i>gitdpkgname [file...]</i></p>
 <h2>DESCRIPTION</h2>
<p>gitdpkgname is a very small script that is used by gitfm(1) when using any of the ^C^D commands that expect a debian packagename.</p>
<p>For each argument that ends in .deb, gitdpkgname queries the named package for its name and prints it. All other arguments are printed unchanged.</p>
<p>This enables commands (e.g. ^C^DL) expecting a packagename to be given a .deb file, and the packagename will be extracted automatically.</p>
 <h2>SEE ALSO</h2>
<p>gitfm(1)</p>
<p><a href="/docs/linux/man/1-info/">info</a>(1) documentation for 'gnuit', especially section 3.1.9.21: <b>Working with DPKG</b></p>
 <h2>BUGS</h2>
<p>Please send bug reports to: <br/> <i>gnuit-dev@gnu.org</i></p>
 <h2>AUTHORS</h2>
<p><i>Tudor Hulubei &lt;tudor@cs.unh.edu&gt;</i> <br/> <i>Andrei Pitis &lt;pink@pub.ro&gt;</i> <br/> <i>Ian Beckwith &lt;ianb@erislabs.net&gt; (Current maintainer)</i></p>

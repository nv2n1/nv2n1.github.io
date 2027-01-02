---
title: "pkgjs-install(1)"
name: "pkgjs-install"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs-install/"
description: "pkgjs-install – pkgjs-install"
---

<p>pkgjs-install – pkgjs-install</p> <h2>DESCRIPTION</h2>
<p>Install all dependencies of a JS project using Debian dependencies when available.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>: print this</p>
<p><b>--install</b>: launch install-command if some Debian packages are missing</p>
<p><b>--ignore</b>: ignore missing Debian packages</p>
<dl> 
<dt><b>--install-command</b>: command to install mising packages. Default:</dt> 
<dd>&quot;--install-command 'sudo apt install'&quot;</dd>
</dl>
<p><b>--no-link</b>: don't link JS modules from Debian directories</p>
<p><b>--copy</b>: copy modules instead of link them</p>
<p><b>--regenerate</b>: force package-lock.json regeneration</p>
<p><b>--prod</b>: don't install dev dependencies</p>
<p><b>--all</b>: don't remove sub-dependencies of Debian packages (link them and install wanted dependencies)</p>
<p><b>--strict</b>: download JS module if Debian version mismatch (using semver)</p>
<p><b>--no-package-lock</b>: calculate dependencies without npm, implies <b>--no-download</b>. This permits one to use pkgjs-install without network connection</p>
<p><b>--audit</b>: don't install or download anything, just print result</p>
<p><b>--no-download</b>: only links available JS modules, don't download anything</p>

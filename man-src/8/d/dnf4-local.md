---
title: "dnf4-local(8)"
name: "dnf4-local"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-local/"
description: "dnf4-local – DNF local Plugin"
---

<p>dnf4-local – DNF local Plugin</p> <h2>DESCRIPTION</h2>
<p>Automatically copy all downloaded packages to a repository on the local filesystem and generating repo metadata.</p>
<p><b>Note:</b></p> <p>Generating repo metadata will work only if you have installed <b>createrepo_c</b> package.</p><h2>CONFIGURATION</h2>
<p><b>/etc/dnf/plugins/local.conf</b></p>
<p>The minimal content of conf file should contain <b>main</b> and <b>createrepo</b> sections with <b>enabled</b> parameter, otherwise plugin will not work.:</p> 
<pre>[main]
enabled = true
[createrepo]
enabled = true
</pre>
<p>For <b>main</b> section you can specify <b>repodir</b> paramater which sets path to local repository.</p>
<p>Other options and comments you can find in configuration file.</p> <h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>

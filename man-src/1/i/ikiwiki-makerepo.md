---

title: "ikiwiki-makerepo(1)"
name: "ikiwiki-makerepo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ikiwiki-makerepo/"
description: "ikiwiki-makerepo – check an ikiwiki srcdir into revision control"
---

<p>ikiwiki-makerepo – check an ikiwiki srcdir into revision control</p> <h2>SYNOPSIS</h2>
<p>ikiwiki-makerepo git|svn|monotone|darcs|cvs srcdir repo</p><p>ikiwiki-makerepo bzr|mercurial srcdir</p><h2>DESCRIPTION</h2>
<p>ikiwiki-makerepo injects an existing srcdir directory, containing sources for an ikiwiki wiki, into revision control. It is rarely run directly; consider using ikiwiki --setup /etc/ikiwiki/wiki.setup instead to set up a wiki.</p>
<p>For git, the repo is created as a bare git repository, and the srcdir is made into a clone of it. (monotone and darcs are similar.)</p>
<p>For svn and cvs, the repo is the centralized repository, and the srcdir is a checkout of it.</p>
<p>For mercurial and bzr, the srcdir is the only repository set up.</p>
<p>For darcs, the master repo's apply hook will be preconfigured to call a ikiwiki wrapper.</p>
<p>Note that for monotone, you are assumed to already have run &quot;mtn genkey&quot; to generate a key.</p> <h2>EXAMPLE</h2>
<p>ikiwiki-makerepo git /srv/web/wiki /srv/git/wiki.git/</p>
<p>This creates a bare repository /srv/git/wiki.git/, and sets up /srv/web/wiki to be a clone of it, committing any files that already exist in that directory.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>

---

title: "glib-gettextize(1)"
name: "glib-gettextize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glib-gettextize/"
description: "glib-gettextize – gettext internationalization utility"
---

<p> glib-gettextize &#8211; gettext internationalization utility </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>glib-gettextize</code> [OPTION&#8230;] [DIRECTORY]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>glib-gettextize</code></p>
<dd>helps to prepare a source package for being internationalized through gettext. It is a variant of the <code>gettextize</code> that ships with gettext. </dd>
<p> <code>glib-gettextize</code> differs from <code>gettextize</code> in that it doesn&#8217;t create an intl/ subdirectory and doesn&#8217;t modify po/ChangeLog (note that newer versions of <code>gettextize</code> behave like this when called with the <code>--no-changelog</code> option).</p>
<h2>OPTIONS</h2>
<p> <code>--help</code></p>
<dl>
<dd> print help and exit</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> print version information and exit</dd></dl>
<p> <code>-c</code>, <code>--copy</code></p>
<dl>
<dd> copy files instead of making symlinks</dd></dl>
<p> <code>-f</code>, <code>--force</code></p>
<dl>
<dd> force writing of new files even if old ones exist</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gettextize/">gettextize</a></code>(1) </p>

---

title: "glib-gettextize(1)"
name: "glib-gettextize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glib-gettextize/"
description: "glib-gettextize – gettext internationalization utility"
---

<p>glib-gettextize - gettext internationalization utility</p> <h2>SYNOPSIS</h2>
<pre><code>glib-gettextize [OPTION…] [DIRECTORY]</code></pre><h2>DESCRIPTION</h2>
<p><b>glib-gettextize</b> helps to prepare a source package for being internationalized through gettext &lt;https://www.gnu.org/software/gettext/&gt;. It is a variant of the <b>gettextize</b> that ships with gettext.</p>
<p><b>glib-gettextize</b> differs from <b>gettextize</b> in that it doesn’t create an <b>intl/</b> subdirectory and doesn’t modify <b>po/ChangeLog</b> (note that newer versions of <b>gettextize</b> behave like this when called with the <b>--no-changelog</b> option).</p> <h2>OPTIONS</h2>
<p><b>--help</b></p> <p>Print help and exit.</p><p><b>--version</b></p> <p>Print version information and exit.</p><p><b>-c</b>, <b>--copy</b></p> <p>Copy files instead of making symlinks.</p><p><b>-f</b>, <b>--force</b></p> <p>Force writing of new files even if old ones exist.</p><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gettextize/">gettextize</a>(1) &lt;man:<a href="/docs/linux/man/1-gettextize/">gettextize</a>(1)&gt;</p>

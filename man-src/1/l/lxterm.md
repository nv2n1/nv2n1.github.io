---

title: "lxterm(1)"
name: "lxterm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxterm/"
description: "lxterm – locale-sensitive wrapper for xterm"
---

<p>lxterm – locale-sensitive wrapper for xterm</p> <h2>SYNOPSIS</h2>
<pre><code>lxterm [ xterm-options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxterm</b> is a wrapper around the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) program that invokes <b>xterm</b>, <b><a href="/docs/linux/man/1-koi8rxterm/">koi8rxterm</a></b>(1), or <b><a href="/docs/linux/man/1-uxterm/">uxterm</a></b>(1) as appropriate, based on the user's locale setting. All arguments to <b>lxterm</b> are passed to <b>xterm</b> without processing; the <b>-class</b>, <b>-k8</b>, and <b>-u8</b> options should not be specified because they are used by <b>koi8rxterm</b> and <b>uxterm</b>. See the <b>xterm</b> manual page for more information on <i>xterm-options</i>.</p>
<p>The <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1) utility is used to determine the character set used by the current locale. If the character set is UTF-8, <b>uxterm</b> is invoked; if the character set is KOI8-R, <b>koi8rxtem</b> is invoked; otherwise, ‘plain’ <b>xterm</b> is invoked.</p> <h2>AUTHOR</h2>
<p>Branden Robinson</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-koi8rxterm/">koi8rxterm</a></b>(1), <b><a href="/docs/linux/man/1-uxterm/">uxterm</a></b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1)</p>

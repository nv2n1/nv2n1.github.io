---
title: "update-default-wordlist(8)"
name: "update-default-wordlist"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-default-wordlist/"
description: "update-default-wordlist – update default wordlist"
---

<p>update-default-wordlist – update default wordlist</p> <h2>SYNOPSIS</h2>
<pre><code> update-default-wordlist [--skip-symlinks] [--triggered]</code></pre><h2>DESCRIPTION</h2>
<p>WARNING: Not to be used from the command line unless you know very well what you are doing.</p>
<p>This program is intended to be called from wordlist package postinst, from <b>select-default-wordlist</b> or from dictionaries-common postinst.</p>
<p>When called under dpkg control with the <b>--trigger</b> option the script is run normally, otherwise the dictionaries-common <b>update-default-wordlist</b> trigger is enabled for later run.</p>
<p>With the <b>--skip-symlinks</b> option the symlinks setting is skipped.</p>
<p>When run normally (from the command line or with <b>--trigger</b>) this script rebuilds the info at <i>/var/cache/dictionaries-common/wordlist.db</i> after files under <i>/var/lib/dictionaries-common/wordlist</i>, reads the system default from the debconf database and unless disabled, set default symlinks in <i>/etc/dictionaries-common</i> pointing to the appropriate files in <i>/usr/share/dict/</i>.</p> <h2>OPTIONS</h2>
<pre> --skip-symlinks  Do not try to set symlinks at /etc/dictionaries-common dir.
 --triggered      Run all the code instead of trying to enable
                  update-default-wordlist trigger
</pre> <h2>SEE ALSO</h2>
<p>The dictionaries-common policy document</p> <h2>AUTHORS</h2>
<p>Rafael Laboissiere, Agustin Martin Domingo</p>

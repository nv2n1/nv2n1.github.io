---
title: "cyr(1)"
name: "cyr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cyr/"
description: "cyr – setup Cyrillic on Linux console"
---

<p>cyr – setup Cyrillic on Linux console</p> <h2>SYNOPSIS</h2>
<pre><code>cyr [ options ]... [ keyboard [ keyboard_options ... ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyr</b> is a program for fast and easy setup of Cyrillic on the Linux console.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C, --copyright</dt> 
<dd>Display copying conditions and warranty information.</dd> 
<dt>-h, --help</dt> 
<dd>Display help information and exit.</dd> 
<dt>--save</dt> 
<dd>Saves given parametes as default for latter use in ~/.cyr_defaults.</dd> 
<dt>-v, --verbose</dt> 
<dd>Be more verbose.</dd> 
<dt>-s, --style=fontstyle</dt> 
 
<dt>-f, --size=fontsize</dt> 
<dd>Use the given fontstyle (i.e. fontface) and fontsize. Type cyr --help to see possible fontstyle-fontsize combinations.</dd> 
<dt>--font=fontfile</dt> 
<dd>Use this fontfile. The options -s and -f get ingnored if this option is given. You will use this argument if you want to use font that is not directly supported by <b>cyr.</b></dd> 
<dt>-e, --encoding=encoding</dt> 
<dd>Setup the Linux console for this encoding.</dd> 
<dt>--ttys='console1 console2...'</dt> 
<dd>Setup Cyrillic in these consoles.</dd> 
<dt>keyboard</dt> 
 
<dt>keyboard_options</dt> 
<dd>Use this keyboard and keyboard options.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p><b>cyr</b> reads it defaults from ~/.cyr_defaults or (if the former file doesn't exist) from /etc/console-cyrillic.</p>
<p>Lines that contain only spaces or begin with `#' are simply ignored. All other lines should have the form</p>
<p>keyword parameters</p>
<p>Different keywords correspond to different arguments of <b>cyr</b> as follows:</p>
<p>`ttys terminals...' is equivalent to `--tty='terminals...''.</p>
<p>`style fontstyle' is equivalent to `--style=fontstyle'.</p>
<p>`size fontsize' is equivalent to `--size=fontsize'.</p>
<p>`encoding enc' is equivalent to `--encoding=enc'.</p>
<p>`fontfile fntfile' is equivalent ot `--font=fntfile'.</p>
<p>`layout kbd' specifies kbd as default keyboard to use.</p>
<p>`options opt...' specifies opt as default keyboard options.</p> <h2>AUTHOR</h2>
<p>Anton Zinoviev &lt;anton@lml.bas.bg&gt;, &lt;zinoviev@debian.org&gt;</p>

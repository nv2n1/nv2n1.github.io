---
title: "tmispell(1)"
name: "tmispell"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmispell/"
description: "tmispell – ispell wrapper which uses Voikko for spell-checking"
---

<p>tmispell – ispell wrapper which uses Voikko for spell-checking</p> <h2>SYNOPSIS</h2>
<pre><code>tmispell [-F config_file] [ispell_options] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Tmispell</b> is an <b><a href="/docs/linux/man/1-ispell/">ispell</a></b>(1) wrapper which uses Voikko spell-checking system to do the actual spell-checking for Finnish language.</p>
<p>What makes <b>Tmispell</b> very useful is that many programs (e.g. email clients and word processors) use Ispell for spell-checking. Since <b>Tmispell</b> is a transparent wrapper for Ispell, other programs that would normally use Ispell will automatically use <b>Tmispell</b> (and therefore Voikko) without any changes needed. Additionally, <b>Tmispell</b> is able to launch the real Ispell if <b>Tmispell</b> does not support the selected language. It is not necessary to have the real Ispell installed, though. Tmispell works fine without it, but currently Finnish is the only supported language then.</p>
<p><b>Tmispell</b> can be used from command line exactly like Ispell. If <b>Tmispell</b> is correctly installed, the command “ispell” actually starts <b>Tmispell</b>. It can be used to spell-check any text <i>file</i>(s) given as command line parameter. If a text file is given, <b>Tmispell</b> starts in interactive mode. Press “?” to get help on available commands in interactive mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b><i> config_file</i></dt> 
<dd>Use the configuration file <i>config_file</i> instead of the default <i>/etc/tmispell.conf</i>.</dd> 
<dt><i>ispell_options</i></dt> 
<dd><b>Tmispell</b> should understand all the options that Ispell does. For more information about Ispell's options, see <b><a href="/docs/linux/man/1-ispell/">ispell</a></b>(1).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tmispell.conf</i></dt> 
<dd>The default configuration file for <b>Tmispell</b>. For more information, see <b>tmispell.conf</b>(5).</dd>
</dl> <h2>AUTHORS</h2>
<p>The original <b>Tmispell</b> was programmed by Pauli Virtanen &lt;pauli.virtanen@hut.fi&gt;. <br/> Modifications and integration with Voikko spell-checking system by Harri Pitkänen &lt;hatapitk@iki.fi&gt;.</p> <h2>SEE ALSO</h2>
<p><b>tmispell.conf</b>(5), <b><a href="/docs/linux/man/1-ispell/">ispell</a></b>(1)</p>
<p>Voikko homepage: http://voikko.sourceforge.net/</p>

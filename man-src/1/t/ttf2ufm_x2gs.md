---
title: "ttf2ufm_x2gs(1)"
name: "ttf2ufm_x2gs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2ufm_x2gs/"
description: "ttf2ufm_x2gs – font installer for Ghostscript"
---

<p>ttf2ufm_x2gs – font installer for Ghostscript</p> <h2>SYNOPSIS</h2>
<pre><code>ttf2ufm_x2gs [config-file]</code></pre><h2>DESCRIPTION</h2>
<p>The fonts generated with <b>ttf2ufm</b> work fine with Ghostscript by themselves. The script `<b>x2gs</b>' (or `<b>ttf2ufm_x2gs</b>' when installed into a public directory, to avoid name conflicts with other programs) links the font files from the X11 direcotry into the Ghostscript directory and automatically creates the description file (&quot;Fontmap&quot;) in Ghostscript format.</p>
<p>If the configuration file is not specified as an argument then the file `&quot;convert.cfg&quot;' in the current directory is used, just like the `&quot;convert&quot;' script does. Indeed, this configuration file is used for both scripts.</p>
<p>The Ghostscript-related parameters in the configuration file are:</p>
<p><b>&quot;DSTDIR&quot;</b><b></b> - the X11 font directory used by `&quot;x2gs&quot;' as the source of the fonts. This parameter is common with the X11 configuration.</p>
<p><b>&quot;GSDIR&quot;</b><b></b> - the base directory of Ghostsript. If this parameter is set to an empty string then `&quot;convert&quot;' won't call `&quot;x2gs&quot;'. So if you want to get only the X11 fonts installed then set this parameter to an empty string. This directory may vary on various system, so please check your system and set this value accordingly before running the script.</p>
<p><b>&quot;GSFONTDIR&quot;</b><b></b> - the font directory of Ghostscript. In the standard Ghostscript installation it's a subdirectory of &quot;GSDIR&quot; but some systems may use completely different directories.</p>
<p><b>&quot;GSCONFDIR&quot;</b><b></b> - the configuration subdirectory of Ghostscript that contains the &quot;Fontmap&quot; file.</p>
<p><b>&quot;INSTALLFONTMAP&quot;</b><b></b> - if the value is set to <b></b><b>&quot;YES&quot;</b><b></b> then install the entries for the new fonts right into the main &quot;Fontmap&quot; file. Otherwise just leave the file &quot;Fontmap.ttf&quot; in the Ghostscript configuration directory.</p>
<p>After preparing the configuration file run the script. It symbolicaly links all the font files and creates the description file &quot;Fontmap.ttf&quot; in &quot;GSCONDFIR&quot;. After that there are two choices.</p>
<p>If the option &quot;INSTALLFONTMAP&quot; was set to &quot;YES&quot; then the font descriptions are also automatically installed into the master &quot;Fontmap&quot; file. The script is clever enough to detect if it was run multiple times with the same directories and if so it replaces the old &quot;Fontmap&quot; entries with the new ones instead of just accumulating all of them. You may also run it multiple times for multiple X11 directories and all the results will be properly collected in the &quot;Fontmap&quot;. But it's your responsibility to watch that the names of the font files don't overlap. If the X11 font directory gets renamed then you have to remove its font entries from the &quot;Fontmap&quot; and only after that re-run `&quot;x2gs&quot;' for the new directory.</p>
<p>On the other hand if the option &quot;INSTALLFONTMAP&quot; was set to &quot;NO&quot; then go to the &quot;GSCONFDIR&quot; directory and insert the contents of &quot;Fontmap.ttf&quot; into the &quot;Fontmap&quot; file manually. This step may be left manual to make the installation a little bit more safe.</p>
<p>After that you may also want to redefine some of the aliases in &quot;Fontmap&quot; to refer to the newly installed fonts. But the redefinition of the aliases may be dangerous if the width of characters in the new font will be different from the old font. Alas, there is no visible solution of this problem yet.</p> <h2>FILES</h2>
<ul> <li>TTF2UFM_SHAREDIR/scripts/convert.cfg.sample</li> <li>TTF2UFM_SHAREDIR/scripts/*</li> <li>TTF2UFM_SHAREDIR/README</li> <li>TTF2UFM_SHAREDIR/FONTS</li> <li>TTF2UFM_SHAREDIR/*</li> <li>TTF2UFM_BINDIR/ttf2ufm</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li><b>ttf2ufm</b>(1)</li> <li><b>ttf2ufm_convert</b>(1)</li> <li><b><a href="/docs/linux/man/1-t1asm/">t1asm</a></b>(1)</li>
</ul>

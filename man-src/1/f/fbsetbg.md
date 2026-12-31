---

title: "fbsetbg(1)"
name: "fbsetbg"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbsetbg/"
description: "fbsetbg – Set a background wallpaper or pattern"
---

<p>fbsetbg – Set a background wallpaper or pattern</p> <h2>SYNOPSIS</h2>
<p>fbsetbg [-uU wallpapersetter] [-fFcCtTaA] wallpaper</p><p>fbsetbg [-uU wallpapersetter] -rR path</p><p>fbsetbg -bB fbsetrootoptions...</p><p>fbsetbg [-l|h|i|p]</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-fbsetbg/">fbsetbg</a>(1)</b> is a wrapper that tries to find a suitable background-setting app and then tries to set the wallpaper using that app. You don’t have to configure fbsetbg. It just uses the first app it can find.</p>
<p>Furthermore it supports remembering the last set wallpaper so you don’t have to edit the style or init-file to change the wallpaper.</p>
<p>It aims to provide clear error messages in a window that make debugging problems easy.</p> <h2>OPTIONS</h2>
<p><b>-f</b> <i>file</i></p>
<p>Set fullscreen wallpaper.</p>
<p><b>-c</b> <i>file</i></p>
<p>Set centered wallpaper.</p>
<p><b>-t</b> <i>file</i></p>
<p>Set tiled wallpaper.</p>
<p><b>-a</b> <i>file</i></p>
<p>Set maximized wallpaper, preserving aspect (if your bgsetter doesn’t support this option fbsetbg falls back to <b>-f</b>).</p>
<p><b>-u</b> <i>wallpapersetter</i></p>
<p>Use specified wallpapersetter, use no argument to forget.</p>
<p><b>-b</b> <i>fbsetrootoptions</i></p>
<p>Forward the options to <b><a href="/docs/linux/man/1-fbsetroot/">fbsetroot</a>(1)</b>. These can be used to set a solid, pattern, or gradient background texture.</p>
<p><b>-r</b> <i>directory</i></p>
<p>Set random wallpaper from a directory.</p>
<p><b>-F</b>, <b>-C</b>, <b>-T</b>, <b>-A</b>, <b>-U</b>, <b>-B</b>, <b>-R</b></p>
<p>Same as the lowercase option but without remembering.</p>
<p><b>-l</b></p>
<p>Set previous wallpaper. Or, if the random feature was last used, set another random wallpaper from the same directory.</p>
<p><b>-i</b></p>
<p>Display useful information about best wallpapersetter found.</p>
<p><b>-p</b></p>
<p>Display some useful tips.</p>
<p><b>-h</b></p>
<p>Display a help message.</p> <h2>FILES</h2>
<p><b>~/.fluxbox/lastwallpaper</b></p>
<p>In this file the wallpaper you set will be stored, for the <b>-l</b> option.</p> <h2>ENVIRONMENT</h2>
<p><b>wpsetters</b></p>
<p>Wallpapersetters to use. This can be a space-delimited list of the applications to try, or just a single name.</p>
<p><b>DISPLAY</b></p>
<p>The display you want to set the wallpaper on.</p> <h2>EXAMPLES</h2>
<p>To use <b><a href="/docs/linux/man/1-feh/">feh</a>(1)</b> as wallpapersetter and set <b>wallpapper.jpg</b> from the current directory as wallpaper.</p>
 <pre>$ wpsetters=feh fbsetbg wallpaper.jpg</pre> <p>Recall the last set wallpaper on display <b>:0.0</b> with the stored options.</p>
 <pre>$ DISPLAY=:0.0 fbsetbg -l</pre> <h2>BUGS</h2>
<p><b><a href="/docs/linux/man/1-fbsetbg/">fbsetbg</a>(1)</b> is not foolproof.</p> <h2>AUTHORS</h2>
<p>The author of fbsetbg is Han Boetes &lt;han at fluxbox.org&gt;</p>
<p>This manpage was converted to asciidoc format by Jim Ramsay &lt;i.am at jimramsay.com&gt; for fluxbox-1.1.2</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) <a href="/docs/linux/man/1-fbsetroot/">fbsetroot</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>

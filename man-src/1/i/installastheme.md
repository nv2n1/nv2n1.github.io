---
title: "installastheme(1)"
name: "installastheme"
section: "1"
letter: "i"
url: "/docs/linux/man/1-installastheme/"
description: "makeastheme, installastheme – manage themes in the Afterstep windows manager."
---

<p>makeastheme, installastheme – manage themes in the Afterstep windows manager.</p> <h2>SYNOPSIS</h2>
<p>makeastheme [--theme &lt;theme_name&gt;] [--no_wharf] [--no_pager] [--no_winlist] [--no_background]</p><p>installastheme [--theme &lt;theme_name&gt;] [--no_wharf] [--no_pager] [--no_winlist] [--no_background]</p><h2>DESCRIPTION</h2>
<p>This bundle of two Perl scripts is used to implement themes in the AfterStep window manager for X (http://www.afterstep.org).</p>
<p>At this time, these scripts are becoming solid beta quality. I would still highly recommend you to backup your configuration files in the <i>~/.afterstep</i> dir. The easiest way to undo a theme is to simply restore your old files.</p>
<p>This theme pack currently supports the following modules and options:</p> <pre>Wharf:                  Pager:
        BgColor                 Align
        Pixmap                  Back
        TextureColor            BalloonBack
        TextureType             BalloonBorderColor
                                BalloonBorderWidth
WinList:                        BalloonFore
        Font                    DesktopImage
        Fore                    Font
        Back                    Hilight
        Justify                 Image
        Pixmap (AS 1.5b6 pl2)   SmallFont</pre> <p>Of course, the look file and desktop background is supported. Also, any images specified in the look file or the module options above are also carried with the theme that is built.</p>
<p>This theme pack expects to find the <i>~/.afterstep/desktop/themes</i> directory. Each theme should be a subdirectory from there. When you download a theme, untar it in the themes dir. Also, when you build a theme, if you want to bundle any unique icons for use in the database file, put them in the specific subir of the themes dir.</p>
<p>Also, the theme pack will only look in <i>~/.afterstep</i> for module configuration files. That means when building a theme, it only takes modifications from that dir. If the config files aren't there, <b>makeastheme</b> will ignore that module. When installing a theme, <b>installastheme</b> will only edit files in <i>~/.afterstep</i>. If it doesn't find any modules there, it will skip that module. At a minimum, you should have <i>'wharf'</i>, <i>'pager'</i>, and <i>'winlist'</i> files in the <i>~/.afterstep</i> dir.</p> <h2>OPTIONS</h2>
<p>Both <b>installastheme</b> and <b>makeastheme</b> take the same command line, which can be in any order. The directory from which the scripts are called is irrelevant. All directory paths are coded into the scripts and double-checked at runtime. After running <b>installastheme</b>, you will need to manually restart AfterStep for the changes to take place.</p>
<p>When making the themes, you simply run <b>makeastheme</b> with the <b>--theme</b><i> &lt;theme_name&gt;</i> argument and any of the other command line arguments you might want to use. This script will grab all the config files necessary and all images specified within those config files. It then creates the theme in your <i>'~/.afterstep/desktop/themes'</i></p>
<dl> 
<dt><b>--theme</b></dt> 
<dd>this option is used to specify the theme to install. With <b>installastheme</b> it is mandatory. With <b>makeastheme</b> if unspecified, the $USER environmental variable will be used instead.</dd> 
<dt><b>--no_wharf</b>, <b>--no_pager</b>, <b>--no_winlist</b>, <b>--no_background</b></dt> 
<dd>Each of these options tell the scripts to skip processing for each of these modules. For <b>makeastheme</b> it is similar to saying, &quot;I don't have anything interesting in this module, don't store those options in the theme.&quot;	For <b>installastheme</b> it is similar to saying, &quot;I really like my <i>&lt;module&gt;</i>, don't change any settings in there.&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afterstep</b>(1x), <b><a href="/docs/linux/man/1-pager/">Pager</a></b>(1x), <b>Wharf</b>(1x), <b>WinList</b>(1x), <br/> <i>/usr/share/doc/afterstep/README.theme.handler.gz</i> .</p> <h2>AUTHORS</h2>
<p>These tools were written by Lathi &lt;alcornd@earthlink.net&gt;.</p>
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt;, based on the README.theme.handler file, for the Debian GNU/Linux system (but may be used by others).</p> <h2>BUGS</h2>
<p>If you find any, you can email me (mailto:alcornd@earthlink.net) or the AfterStep mailing list (mailto:afterstep@linuxcenter.com). Alternatively, you can also probably find me on EfNet channel #afterstep as Lathi.</p>

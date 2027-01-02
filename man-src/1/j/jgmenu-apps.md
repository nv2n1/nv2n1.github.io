---
title: "jgmenu-apps(1)"
name: "jgmenu-apps"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu-apps/"
description: "jgmenu-apps – generate jgmenu flavoured CSV menu data"
---

<p>jgmenu-apps – generate jgmenu flavoured CSV menu data</p> <h2>SYNOPSIS</h2>
<p>jgmenu_run apps [--help] [--no-append] [--no-prepend]</p><p>[--append-file &lt;file&gt;] [--prepend-file &lt;file&gt;]</p><h2>DESCRIPTION</h2>
<p>jgmenu_run apps generates jgmenu flavoured CSV menu data for system applications using built-in schema data or a specified schema file to map categories to directories, rather than system .directory files.</p>
<p>A schema is searched for in the following locations and order:</p>
<dl> 
<dt>•</dt> 
<dd>$XDG_CONFIG_HOME/jgmenu/schema</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>$HOME/.config/jgmenu/schema</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>$XDG_CONFIG_DIRS/jgmenu/schema</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>/etc/xdg/jgmenu/schema</dd>
</dl>
<p>The root menu is appended and/or prepended by the contents of the files $HOME/.config/jgmenu/{append,prepend}.csv if they exist.</p>
<p>Applications which do not belong in any of the categories in the schema file, are placed in `Other' (which is the one with no Categories= field)</p>
<p>Example schema file:</p>
<dl> 
 
<dd> <pre>Name=Accessories
Name[sv]=Tillbehör
Icon=applications-accessories
Categories=Accessibility;Core;Utility;
Name=Development
Name[sv]=Utveckling
Icon=applications-development
Categories=Development;
Name=Education
Name[sv]=Utbildning
Icon=applications-science
Categories=Education;
Name=Games
Name[sv]=Spel
Icon=applications-games
Categories=Game;
Name=Graphics
Name[sv]=Grafik
Icon=applications-graphics
Categories=Graphics;
Name=Multimedia
Name[sv]=Multimedia
Icon=applications-multimedia
Categories=Audio;Video;AudioVideo;
Name=Internet
Name[sv]=Internet
Icon=applications-internet
Categories=Network;
Name=Office
Name[sv]=Kontorsprogram
Icon=applications-office
Categories=Office;
Name=Other
Name[sv]=Övrigt
Icon=applications-other
Name=Settings
Name[sv]=Inställningar
Icon=preferences-desktop
Categories=Settings;Screensaver;
Name=System
Name[sv]=System
Icon=applications-system
Categories=Emulator;System;
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Show help message and exit</dd> 
<dt>--no-prepend</dt> 
<dd>Do not output ~/.config/jgmenu/prepend.csv before root menu</dd> 
<dt>--no-append</dt> 
<dd>Do not output ~/.config/jgmenu/append.csv after root menu</dd> 
<dt>--append-file &lt;file&gt;</dt> 
<dd>Specify menu file to append to the root menu. Use $HOME/.config/jgmenu/append.csv by default.</dd> 
<dt>--prepend-file &lt;file&gt;</dt> 
<dd>Specify menu file to prepend to the root menu. Use $HOME/.config/jgmenu/prepend.csv by default.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>JGMENU_SINGLE_WINDOW</dt> 
<dd>If set, ^checkout() items will be replaced by ^root()</dd> 
<dt>JGMENU_NO_DIRS</dt> 
<dd>If set, applications will be listed without a directory structure</dd> 
<dt>JGMENU_NO_PEND</dt> 
<dd>Do not read append.csv or prepend.csv</dd> 
<dt>JGMENU_NAME_FORMAT</dt> 
<dd>See csv_name_format in jgmenu(1)</dd> 
<dt>JGMENU_NO_DUPLICATES</dt> 
<dd>See csv_no_duplicates in jgmenu(1)</dd> 
<dt>JGMENU_I18N</dt> 
<dd>See csv_i18n in jgmenu(1) and jgmenu-i18n(1)</dd>
</dl> <h2>AUTHORS</h2>
<p>Johan Malm.</p>

---
title: "WPrefs(1)"
name: "wprefs"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wprefs/"
description: "WPrefs – Window Maker configuration tool"
---

<p>WPrefs – Window Maker configuration tool</p> <h2>SYNOPSIS</h2>
<pre><code>WPrefs [options]</code></pre><h2>DESCRIPTION</h2>
<p>WPrefs.app is the preferences &quot;editor&quot; for the WindowMaker window manager. It can be used to set most of the preference options of WindowMaker and define its applications menu. It also can change some settings that do not belong to WindowMaker.</p>
<p>Although WPrefs.app is designed to be easy to use, you should read the user guide to be fully aware of all available options and other features of WindowMaker that are not related to configuration.</p>
<p><i>Only options that have different values than what is found in the</i> <i>system-wide configuration file is saved.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display</b><i> host:display.screen</i></dt> 
<dd>specify display to use.</dd> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/GNUstep/Defaults/WindowMaker</b></dt> 
<dd>general Window Maker defaults.</dd> 
<dt><b>/etc/GNUstep/Defaults/WindowMaker</b></dt> 
<dd>system wide Window Maker defaults.</dd> 
<dt><b>~/GNUstep/Defaults/WMRootMenu</b></dt> 
<dd>Contains the name of the file to read the root menu from or the menu itself, in property list format.</dd> 
<dt><b>~/GNUstep/Library/WindowMaker/autostart</b></dt> 
<dd>This script is automatically executed when Window Maker is started. WPrefs saves the mouse speed configuration is saved as a call for xset here.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The Window Maker User Guide</p>
<p>The Window Maker FAQ</p>
<p><b>wmaker</b>(1), <b>wdread</b>(1), <b>wdwrite</b>(1)</p> <h2>AUTHOR</h2>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;, Dan Pascu &lt;dan@windowmaker.info&gt; with contributions from many people around the Internet.</p>
<p>This manual page was written by Marcelo E. Magallon, &lt;mmagallo@debian.org&gt;, for the Debian Project and might be used freely by others.</p>

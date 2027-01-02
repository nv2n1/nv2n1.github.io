---
title: "caja-actions-config-tool(5)"
name: "caja-actions-config-tool"
section: "5"
letter: "c"
url: "/docs/linux/man/5-caja-actions-config-tool/"
description: "caja-actions – configure programs to launch from the caja file manager"
---

<p>caja-actions – configure programs to launch from the caja file manager</p> <h2>SYNOPSIS</h2>
<pre><code>caja-actions-config</code></pre><h2>OPTIONS</h2>
<p><i>Help Options</i></p>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-misc</b></dt> 
<dd>Show miscellaneous options  </dd>
</dl>
<p><i>Application Options</i></p>
<dl> 
<dt><b>--non-unique</b></dt> 
<dd>Set it to run multiple instances of the program</dd> 
<dt><b>--version</b></dt> 
<dd>Output the version number, and exit gracefully</dd> 
<dt><b>--display=DISPLAY</b></dt> 
<dd>X display to use  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>caja-actions</b> is an extension for the caja file manager which allows arbitrary programa to be launched through the caja popup menu. Each time you right-click on one or several files in caja, or any part of the background of the currently opened folder, <b>caja-actions</b> will look at its configured actions to see if a program has been setup for this selection. If so, it will add an item to the menu that allows you to execute the program on the selected files. Configurations are stored in DConf for speed and integration with other MATE programs.</p> <h2>AUTHOR</h2>
<p><b>caja-actions</b> was written by Rodrigo Moya (rodrigo [AT] novell.com) and Frederic Ruaudel &lt;grumz [AT] grumx.net&gt;. This manual page was written by Vangelis Mouhtsis &lt;vangelis [AT] gnugr.org&gt; for the Debian project (but may be used by others).</p> <h2>LICENSING</h2>
<p>Both the caja-actions source code and this man page are licensed under the GNU General Public License.</p>

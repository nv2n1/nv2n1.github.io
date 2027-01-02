---
title: "caja-actions-new(1)"
name: "caja-actions-new"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caja-actions-new/"
description: "caja-actions-new – create new caja actions"
---

<p>caja-actions-new – create new caja actions</p> <h2>SYNOPSIS</h2>
<pre><code>caja-actions-new [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>caja-actions-new</b> creates new actions for the caja file manager non-interactively via the commandline. Action attributes are specified via command-line options.</p> <h2>OPTIONS</h2>
<p><i>Help options</i></p>
<dl> 
<dt><b>-?, -h, --help</b> Show help options</dt> 
 
<dt><b>--help-all</b> Show all help options</dt> 
 
<dt><b>--help-output</b> Choose where the program creates the action</dt> 
 
<dt><i>Action-creation options</i></dt> 
 
<dt><b>-l, --label=LABEL</b> The label of the menu item (amndatory)</dt> 
 
<dt><b>-t, --tooltip=TOOLTIP</b> The tooltip of the menu</dt> 
 
<dt><b>-i, --icon=ICON</b> The icon of the menu item (filename or GTK stock</dt> 
<dd>ID)</dd> 
<dt><b>-c, --command=PATH</b> The path of the command</dt> 
 
<dt><b>-p, --parameters=PARAMS</b> The parameters of the command</dt> 
 
<dt><b>-m, --match=EXPR</b> A pattern to match selected files against. May</dt> 
<dd>include wildcards (*or?) (you must set one option for each pattern you need)</dd> 
<dt><b>-C, --match-case=PATH</b> The path command</dt> 
 
<dt><b>-T, --mimetypes=EXPR</b> A pattern to match selected files' mimetype</dt> 
<dd>against. May include wildcards (*or?) (you must set one option for each pattern you need)</dd> 
<dt><b>-f, --accept-files</b> Set it if selection must only contain files</dt> 
 
<dt><b>-d, --accept-dirs</b> Set it if the selection must only contain folders.</dt> 
<dd>Specify both '--isfile' and '--isdir' options is selection can contain both types of items</dd> 
<dt><b>-M, --accept-multiple-files</b> Set it if the selection can have several</dt> 
<dd>items</dd> 
<dt><b>-s, --scheme=SCHEME</b> A valid GVFS scheme where the selected files</dt> 
<dd>should be located (you must set onw option for each scheme you need)</dd>
</dl> <h2>AUTHOR</h2>
<p><i>caja-actions</i> has been derived from <i>nautilus-actions</i> which has been written by Rodrigo Moya &lt;rodrigo[AT]novell.com&gt;, Frederic Ruaudel &lt;grumz[AT]grumz.net&gt;, Pierre Wieser &lt;pwieser[AT]trychlos.org&gt;, and contributors.</p>
<p>The porting work to the MATE desktop environment under the extension name <i>caja-actions</i> has been done by Wolfgang Ulbrich &lt;chat-to-me[at]raveit.de&gt;.</p>
<p>This manual page was written Vangelis Mouhtsis &lt;vangelis[AT]gnugr.org&gt;, for the Debian MATE Packaging Team, and may be used by others.</p> <h2>LICENSING</h2>
<p>Both the caja-actions source code and this man page are licensed under the GNU General Public License (v2 or higher).</p>

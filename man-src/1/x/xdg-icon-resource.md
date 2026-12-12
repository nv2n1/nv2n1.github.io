---

title: "xdg-icon-resource(1)"
name: "xdg-icon-resource"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-icon-resource/"
description: "xdg-icon-resource – command line tool for (un)installing icon resources"
---

<p> xdg-icon-resource &#8211; command line tool for (un)installing icon resources </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>xdg-icon-resource</code> install [<code>--noupdate</code>] [<code>--novendor</code>] [<code>--theme&nbsp;</code><i>theme</i>] [<code>--context&nbsp;</code><i>context</i>] [<code>--mode&nbsp;</code><i>mode</i>] <code>--size&nbsp;</code><i>size</i> <i>icon-file</i> [<i>icon-name</i>]</dt>
<dt> <code>xdg-icon-resource</code> uninstall [<code>--noupdate</code>] [<code>--theme&nbsp;</code><i>theme</i>] [<code>--context&nbsp;</code><i>context</i>] [<code>--mode&nbsp;</code><i>mode</i>] <code>--size&nbsp;</code><i>size</i> <i>icon-name</i></dt>
<dt> <code>xdg-icon-resource</code> forceupdate [<code>--theme&nbsp;</code><i>theme</i>] [<code>--mode&nbsp;</code><i>mode</i>]</dt>
<dt> <code>xdg-icon-resource</code> {<code>--help</code> | <code>--manual</code> | <code>--version</code>}</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The xdg-icon-resource program can be used to install icon resources into the desktop icon system in order to illustrate menu entries, to depict desktop icons or to graphically represent file types. </dd>
<p> The desktop icon system identifies icons by name. Depending on the required size, the choice of icon theme and the context in which the icon is used, the desktop icon system locates an appropriate icon resource to depict an icon. Icon resources can be XPM files or PNG files. </p>
<p> The desktop icon system works according to the XDG Icon Theme Specification at m[blue]<code><a rel="nofollow" href="http://www.freedesktop.org/wiki/Specifications/icon-theme-spec">http://www.freedesktop.org/wiki/Specifications/icon-theme-spec</a></code>m[]</p>
<h2>COMMANDS</h2>
<p> install</p>
<dl>
<dd> Installs the icon file indicated by <i>icon-file</i> to the desktop icon system under the name <i>icon-name</i>. Icon names do not have an extension. If <i>icon-name</i> is not provided the name is derived from <i>icon-file</i>. The icon file must have <i>.png</i> or <i>.xpm</i> as extension. If a corresponding <i>.icon</i> file exists in the same location as <i>icon-file</i> it will be installed as well.</dd></dl>
<p> uninstall</p>
<dl>
<dd> Removes the icon indicated by <i>icon-name</i> from the desktop icon system. Note that icon names do not have an extension.</dd></dl>
<p> forceupdate</p>
<dl>
<dd> Force an update of the desktop icon system. This is only useful if the last call to xdg-icon-resource included the <code>--noupdate</code> option.</dd></dl>
<h2>OPTIONS</h2>
<p> <code>--noupdate</code></p>
<dl>
<dd> Postpone updating the desktop icon system. If multiple icons are added in sequence this flag can be used to indicate that additional changes will follow and that it is not necessary to update the desktop icon system right away.</dd></dl>
<p> <code>--novendor</code></p>
<dl>
<dd> Normally, xdg-icon-resource checks to ensure that an icon file to be installed in the <i>apps</i> context has a proper vendor prefix. This option can be used to disable that check. </dd>
<p> A vendor prefix consists of alpha characters ([a-zA-Z]) and is terminated with a dash (&quot;-&quot;). Companies and organizations are encouraged to use a word or phrase, preferably the organizations name, for which they hold a trademark as their vendor prefix. The purpose of the vendor prefix is to prevent name conflicts.</dl>
<p> <code>--theme</code> <i>theme</i></p>
<dl>
<dd> Installs or removes the icon file as part of <i>theme</i>. If no theme is specified the icons will be installed as part of the default <i>hicolor</i> theme. Applications may install icons under multiple themes but should at least install icons for the default <i>hicolor</i> theme.</dd></dl>
<p> <code>--context</code> <i>context</i></p>
<dl>
<dd> Specifies the context for the icon. Icons to be used in the application menu and as desktop icon should use <i>apps</i> as context which is the default context. Icons to be used as file icons should use <i>mimetypes</i> as context. Other common contexts are <i>actions</i>, <i>devices</i>, <i>emblems</i>, <i>filesystems</i> and <i>stock</i>.</dd></dl>
<p> <code>--size</code> <i>size</i></p>
<dl>
<dd> Specifies the size of the icon. All icons must be square. Common sizes for icons in the apps context are: 16, 22, 32, 48, 64 and 128. Common sizes for icons in the mimetypes context are: 16, 22, 32, 48, 64 and 128</dd></dl>
<p> <code>--mode</code> <i>mode</i></p>
<dl>
<dd> <i>mode</i> can be <i>user</i> or <i>system</i>. In user mode the file is (un)installed for the current user only. In system mode the file is (un)installed for all users on the system. Usually only root is allowed to install in system mode. </dd>
<p> The default is to use system mode when called by root and to use user mode when called by a non-root user.</dl>
<p> <code>--help</code></p>
<dl>
<dd> Show command synopsis.</dd></dl>
<p> <code>--manual</code></p>
<dl>
<dd> Show this manual page.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Show the xdg-utils version information.</dd></dl>
<h2>ENVIRONMENT VARIABLES</h2>
<p> xdg-icon-resource honours the following environment variables: </p>
<p> XDG_UTILS_DEBUG_LEVEL</p>
<dl>
<dd> Setting this environment variable to a non-zero numerical value makes xdg-icon-resource do more verbose reporting on stderr. Setting a higher value increases the verbosity.</dd></dl>
<p> XDG_UTILS_INSTALL_MODE</p>
<dl>
<dd> This environment variable can be used by the user or administrator to override the installation mode. Valid values are <i>user</i> and <i>system</i>.</dd></dl>
<h2>EXIT CODES</h2>
<p> An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned: </p>
<p> <code>1</code></p>
<dl>
<dd> Error in command line syntax.</dd></dl>
<p> <code>2</code></p>
<dl>
<dd> One of the files passed on the command line did not exist.</dd></dl>
<p> <code>3</code></p>
<dl>
<dd> A required tool could not be found.</dd></dl>
<p> <code>4</code></p>
<dl>
<dd> The action failed.</dd></dl>
<p> <code>5</code></p>
<dl>
<dd> No permission to read one of the files passed on the command line.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-xdg-desktop-icon/">xdg-desktop-icon</a></code>(1), <code><a href="/docs/linux/man/1-xdg-desktop-menu/">xdg-desktop-menu</a></code>(1), <code><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></code>(1), m[blue]<code>Icon theme specification</code>m[][1]</p>
<h2>EXAMPLES</h2>
<p> To install an icon resource to depict a launcher for the application myfoobar, the company ShinyThings Inc. can use: </p>
<dl>
<dd>
<pre>
xdg-icon-resource install --size 64 shinythings-myfoobar.png
</pre>
</dd></dl>
<p> To install an icon for a new application/x-foobar file type one can use: </p>
<dl>
<dd>
<pre><code>
xdg - icon - resource install-- context mimetypes-- size 48./ mime - foobar - 48.png application - x - foobar xdg - icon - resource install-- context mimetypes-- size 64./ mime - foobar - 64.png application - x - foobar
</code></pre>
</dd></dl>
<p> This will install two icons with the name application-x-foobar but with different sizes.</p>
<h2>AUTHORS</h2>
<p> <code>Kevin Krammer</code></p>
<dl>
<dd> Author.</dd></dl>
<p> <code>Jeremy White</code></p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2006 </p>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> Icon theme specification</dd>
<dl>
<dd> <a rel="nofollow" href="http://www.freedesktop.org/wiki/Specifications/icon-theme-spec/">http://www.freedesktop.org/wiki/Specifications/icon-theme-spec/</a></dd></dl>
</dl>

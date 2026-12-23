---

title: "xdg-icon-resource(1)"
name: "xdg-icon-resource"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-icon-resource/"
description: "xdg-icon-resource – command line tool for (un)installing icon resources"
---

<p>xdg-icon-resource – command line tool for (un)installing icon resources</p> <h2>SYNOPSIS</h2>
<p>xdg-icon-resource install [--noupdate] [--novendor] [--theme theme] [--context context] [--mode mode] --size size icon-file [icon-name]</p><p>xdg-icon-resource uninstall [--noupdate] [--theme theme] [--context context] [--mode mode] --size size icon-name</p><p>xdg-icon-resource forceupdate [--theme theme] [--mode mode]</p><p>xdg-icon-resource {--help | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>The xdg-icon-resource program can be used to install icon resources into the desktop icon system in order to illustrate menu entries, to depict desktop icons or to graphically represent file types.</p>
<p>The desktop icon system identifies icons by name. Depending on the required size, the choice of icon theme and the context in which the icon is used, the desktop icon system locates an appropriate icon resource to depict an icon. Icon resources can be XPM files or PNG files.</p>
<p>The desktop icon system works according to the XDG Icon Theme Specification at <b>http://www.freedesktop.org/wiki/Specifications/icon-theme-spec</b></p> <h2>COMMANDS</h2>
<p>install</p>
<p>Installs the icon file indicated by <i>icon-file</i> to the desktop icon system under the name <i>icon-name</i>. Icon names do not have an extension. If <i>icon-name</i> is not provided the name is derived from <i>icon-file</i>. The icon file must have <i>.png</i> or <i>.xpm</i> as extension. If a corresponding <i>.icon</i> file exists in the same location as <i>icon-file</i> it will be installed as well.</p>
<p>uninstall</p>
<p>Removes the icon indicated by <i>icon-name</i> from the desktop icon system. Note that icon names do not have an extension.</p>
<p>forceupdate</p>
<p>Force an update of the desktop icon system. This is only useful if the last call to xdg-icon-resource included the <b>--noupdate</b> option.</p> <h2>OPTIONS</h2>
<p><b>--noupdate</b></p>
<p>Postpone updating the desktop icon system. If multiple icons are added in sequence this flag can be used to indicate that additional changes will follow and that it is not necessary to update the desktop icon system right away.</p>
<p><b>--novendor</b></p>
<p>Normally, xdg-icon-resource checks to ensure that an icon file to be installed in the <i>apps</i> context has a proper vendor prefix. This option can be used to disable that check.</p><p>A vendor prefix consists of alpha characters ([a-zA-Z]) and is terminated with a dash (&quot;-&quot;). Companies and organizations are encouraged to use a word or phrase, preferably the organizations name, for which they hold a trademark as their vendor prefix. The purpose of the vendor prefix is to prevent name conflicts.</p> <p><b>--theme</b> <i>theme</i></p>
<p>Installs or removes the icon file as part of <i>theme</i>. If no theme is specified the icons will be installed as part of the default <i>hicolor</i> theme. Applications may install icons under multiple themes but should at least install icons for the default <i>hicolor</i> theme.</p>
<p><b>--context</b> <i>context</i></p>
<p>Specifies the context for the icon. Icons to be used in the application menu and as desktop icon should use <i>apps</i> as context which is the default context. Icons to be used as file icons should use <i>mimetypes</i> as context. Other common contexts are <i>actions</i>, <i>devices</i>, <i>emblems</i>, <i>filesystems</i> and <i>stock</i>.</p>
<p><b>--size</b> <i>size</i></p>
<p>Specifies the size of the icon. All icons must be square. Common sizes for icons in the apps context are: 16, 22, 32, 48, 64 and 128. Common sizes for icons in the mimetypes context are: 16, 22, 32, 48, 64 and 128</p>
<p><b>--mode</b> <i>mode</i></p>
<p><i>mode</i> can be <i>user</i> or <i>system</i>. In user mode the file is (un)installed for the current user only. In system mode the file is (un)installed for all users on the system. Usually only root is allowed to install in system mode.</p><p>The default is to use system mode when called by root and to use user mode when called by a non-root user.</p> <p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>xdg-icon-resource honours the following environment variables:</p>
<p>XDG_UTILS_DEBUG_LEVEL</p>
<p>Setting this environment variable to a non-zero numerical value makes xdg-icon-resource do more verbose reporting on stderr. Setting a higher value increases the verbosity.</p>
<p>XDG_UTILS_INSTALL_MODE</p>
<p>This environment variable can be used by the user or administrator to override the installation mode. Valid values are <i>user</i> and <i>system</i>.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>2</b></p>
<p>One of the files passed on the command line did not exist.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p>
<p><b>5</b></p>
<p>No permission to read one of the files passed on the command line.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-desktop-icon/">xdg-desktop-icon</a></b>(1), <b><a href="/docs/linux/man/1-xdg-desktop-menu/">xdg-desktop-menu</a></b>(1), <b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1), <b>Icon theme specification</b>[1]</p> <h2>EXAMPLES</h2>
<p>To install an icon resource to depict a launcher for the application myfoobar, the company ShinyThings Inc. can use:</p>
 <pre>xdg-icon-resource install --size 64 shinythings-myfoobar.png</pre> <p>To install an icon for a new application/x-foobar file type one can use:</p>
 <pre>xdg-icon-resource install --context mimetypes --size 48 ./mime-foobar-48.png application-x-foobar
xdg-icon-resource install --context mimetypes --size 64 ./mime-foobar-64.png application-x-foobar</pre> <p>This will install two icons with the name application-x-foobar but with different sizes.</p> <h2>AUTHORS</h2>
<p><b>Kevin Krammer</b></p>
<p>Author.</p>
<p><b>Jeremy White</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Icon theme specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/icon-theme-spec/</p>

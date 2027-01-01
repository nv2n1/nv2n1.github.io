---
title: "icewm-menu-fdo(1)"
name: "icewm-menu-fdo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewm-menu-fdo/"
description: "icewm-menu-fdo [OPTIONS] [FILENAME]"
---

<h3>NAME</h3>
<pre> icewm-menu-fdo - menu generator for .desktop files
</pre> <h3>SYNOPSIS</h3>
<p><b>icewm-menu-fdo</b> [<i>OPTIONS</i>] [<i>FILENAME</i>]</p> <h3>DESCRIPTION</h3>
<p><b>icewm-menu-fdo</b> generates a menu for the <b>IceWM</b> window manager from XDG menu descriptors (aka FreeDesktop.Org <i>.desktop</i> files). By including this in the <b>icewm-menu</b>(1), the system applications become available in the icewm start menu.</p> <h3>ARGUMENTS</h3>
<dl> 
<dt>[<i>FILENAME</i>]</dt> 
<dd>The optional <i>FILENAME</i> argument is the location of a <i>.desktop</i> file. When given, <b>icewm-menu-fdo</b> launches the application using the &quot;Exec&quot; line from the desktop file.</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-g</b>, <b>--generic</b></dt> 
<dd>Include the generic name in parentheses in the title of <b>prog</b> entries.</dd> 
<dt><b>--seps</b></dt> 
<dd>Print a leading and a trailing separator.</dd> 
<dt><b>--sep-before</b></dt> 
<dd>Print a leading separator.</dd> 
<dt><b>--sep-after</b></dt> 
<dd>Print a trailing separator.</dd> 
<dt><b>--no-sub-cats</b></dt> 
<dd>Don't nest subcategories in submenus. The correctness of the pigeonholing depends on correct application description which shall always specify a main category. Incorrectly tagged descriptions will be sorted into the &quot;Other&quot; menu.</dd> 
<dt><b>-o</b>, <b>--output=FILE</b></dt> 
<dd>Write the output to <i>FILE</i>.</dd> 
<dt><b>-t</b>, <b>--terminal=NAME</b></dt> 
<dd>Use <i>NAME</i> to start a terminal emulator that supports the '-e' option.</dd> 
<dt><b>-s</b>, <b>--no-lone-app</b></dt> 
<dd>Attempt to detect a single application with no other content in lower submenus and move this one to the parent submenu. This also detects menus with just one submenu inside, attempting to move it's application items to the parent menu where possible.</dd> 
<dt><b>-S</b>, <b>--no-lone-hint</b></dt> 
<dd>Decorate app entries moved by the <b>-s</b> option with a hint about the original menu where it would be displayed otherwise. Implies <b>-s</b>.</dd> 
<dt><b>-d TIMEOUT</b>, <b>--deadline-apps=TIMEOUT</b></dt> 
<dd>Specifies a certain timeout value in milliseconds, so that the reading of *.desktop files (for applications) is aborted by that time (or soon after). This can help to avoid extended blocking of the caller. Also see <b>-D</b> for the subsequent operation.</dd> 
<dt><b>-D TIMEOUT</b>, <b>--deadline-all=TIMEOUT</b></dt> 
<dd>Specifies a total timeout in milliseconds after which the application has to terminate, regardless of the final menu construction and decoration reading (applied after *.desktop file reading) was finished or not. This would cause a printing of menu contents which were calculated so far, therefore the timeout should be set a certain time before the actual hard deadline by which the program should be terminated. The output may lack translations and icons.</dd> 
<dt><b>-l LANGUAGE</b>, <b>--lang=LANGUAGE</b></dt> 
<dd>Instead of the environment variable &quot;LANG&quot; use LANGUAGE for the locale.</dd> 
<dt><b>-L MAX</b>, <b>--limit-max-len=MAX</b></dt> 
<dd>Cut the calculated program titles (after translation and adding hints, see &quot;-C&quot; and &quot;-g&quot;) at &quot;MAX&quot; characters, followed by an ellipsis. This can help to restrict the width of the menus in cases where some entry length might get out of hand.</dd> 
<dt><b>--flat</b></dt> 
<dd>Display apps from all categories in one level with the title containing the category information as prefix.</dd> 
<dt><b>-F sep</b>, <b>--flat-sep=sep</b></dt> 
<dd>When used with &quot;--flat&quot;, the specified character sequence is used as separator between the section titles.</dd> 
<dt><b>-m filter</b>, <b>--match=filter</b></dt> 
<dd>Specifies a filter to show only apps that contain this as substring within their title.</dd> 
<dt><b>-M filter</b>, <b>--imatch=filter</b></dt> 
<dd>Like &quot;--match&quot; but applied with any letter case. Might deliver incorrect results with some locale settings.</dd> 
<dt><b>--match-sec</b></dt> 
<dd>Apply the filter from &quot;--match&quot; or &quot;--imatch&quot; to both, apps and section titles.</dd> 
<dt><b>--match-osec</b></dt> 
<dd>Apply the filter from &quot;--match&quot; or &quot;--imatch&quot; to only to section titles.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd>
</dl> <h3>USAGE</h3>
<p>This utility is not normally used directly. It is used as the executable in a <b>menuprog</b> entry in a <b>icewm-menu</b>(5).</p> <h3>EXAMPLES</h3>
<p>The following line in a <b>icewm-menu</b>(5) file will dynamically generate a comprehensive set of menus for easy access to <i>.desktop</i> files, added in a submenu called &quot;Desktop Apps&quot;.</p>

<pre>    menuprog &quot;Desktop Apps&quot; folder icewm-menu-fdo
</pre>
<p>It can also be embedded directly into the loading menu like in the following example. There could be a separator line added before or after (or both) in case where the program could generate useful content.</p>

<pre>    includeprog icewm-menu-fdo --seps
</pre> <h3>ENVIRONMENT</h3>
<p><b>XDG_DATA_HOME</b> or <b>XDG_DATA_DIRS</b> are considered as suggested by XDG Base Directory Specification.</p>
<p><b>TERMINAL</b> may define a terminal emulator that supports the '-e' option. The option is ignored if the specified command could not be found and a default is used instead.</p> <h3>CONFORMING TO</h3>
<p><b>icewm-menu-fdo</b> complies roughly to the XDG <i>.desktop</i> file and menu specification, see &quot;Desktop Entry Specification&quot; (Date: 2020-04-27, Version: Version 1.5) and &quot;Desktop Menu Specification&quot; (Date: 20 August 2016, Version: Version 1.1).</p> <h3>CAVEATS</h3>
<p>The <b>icewm-menu-fdo</b> program is only built when the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) package is configured with the <b>--enable-menus-fdo</b> option and only works with <b>--enable-i18n</b> option.</p>
<p>Integration of XDG menu files is somewhat of varying quality, heavily depending on the correctness of metadata like translations and sections (menu category) hints.</p> <h3>SEE ALSO</h3>
<p>Base Directory Specification, Desktop Entry Specification, Desktop Menu Specification, <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-menu</b>(5), <b>icewm-preferences</b>(5), <b>icewm-programs</b>(5).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Eduard Bloch &lt;mailto:edi@gmx.de&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>

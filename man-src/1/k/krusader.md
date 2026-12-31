---

title: "krusader(1)"
name: "krusader"
section: "1"
letter: "k"
url: "/docs/linux/man/1-krusader/"
description: "krusader – advanced twin-panel file manager and FTP client by KDE"
---

<p>krusader – advanced twin-panel file manager and FTP client by KDE</p> <h2>SYNOPSIS</h2>
<pre><code>krusader [Options] url</code></pre><h2>DESCRIPTION</h2>
<p>Krusader is an advanced twin panel (commander style) file manager for Plasma and other desktops in the *nix world, similar to Midnight or Total Commander. It provides all the file management features you could possibly want. Plus: extensive archive handling, mounted filesystem support, FTP, advanced search module, viewer/editor, folder synchronization (disabled by default), file content comparisons, powerful batch renaming and much much more. It supports the following archive formats: ace, arj, bzip2, deb, gzip, iso, lha, rar, rpm, tar, xz, zip, and 7-zip and can handle other KIOSlaves such as smb:// or fish:// It is (almost) completely customizable, very user friendly, fast and looks great on your desktop! :-) You should give it a try.</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b></p>
<p>this lists the options available at the command line</p>
<p><b>-v</b> <b>--version</b></p>
<p>lists version information for Krusader</p>
<p><b>--author</b></p>
<p>show the authors</p>
<p><b>--license</b></p>
<p>show the license</p>
<p><b>--left</b> <i></i><i>&lt;path&gt;</i></p>
<p>start left panel at <i>&lt;path&gt;</i></p>
<p><b>--right</b> <i></i><i>&lt;path&gt;</i></p>
<p>start right panel at <i>&lt;path&gt;</i></p>
<p><b>--profile </b><i></i><i>&lt;panel-profile&gt;</i></p>
<p>load <i>&lt;panel-profile&gt;</i> on startup</p>
<p><b>-d</b> <b>--debug</b></p>
<p>enables debug output</p>
<p><b>url</b></p>
<p>if there is already a tab open with that url, it is activated, otherwise a new tab is opened in the active panel</p> <h2>EXAMPLES</h2>
<p>•$ krusader --left=/mnt/cdrom --right=ftp://downloads@myserver.net</p>

<p>•$ krusader --left=/home,/usr,smb://workgroup.net --right=fish://myserver.net</p>

<p>•$ krusader --profile=ftp_management</p> <h2>FILES</h2>
<p>Configuration files:</p>
<p>~/.config/krusaderrc</p>
<p>~/.local/share/krusader/krbookmarks.xml or krusader/krbookmarks.xml in the folder which can be determined using the <b>qtpaths --paths GenericDataLocation</b> command</p>
<p>~/.local/share/krusader/useractions.xml or krusader/useractions.xml in the folder which can be determined using the <b>qtpaths --paths GenericDataLocation</b> command</p>
<p>/usr/share/kxmlgui5/krusader/krusaderui.rc</p>
<p>~/.local/share/kxmlgui5/krusader/krusaderui.rc or kxmlgui5/krusader/krusaderui.rc in the folder which can be determined using the <b>qtpaths --paths GenericDataLocation</b> command</p> <h2>PLATFORMS</h2>
<p>All POSIX: Linux, Solaris, All BSD Platforms: FreeBSD, MacOS-X</p>
<p><i>KDE 2.x</i></p>
<p>krusader v1.01 stable but there are no planned changes.</p>
<p><i>KDE 3.x</i></p>
<p>Krusader v1.01 needs KDElibs 2</p>
<p>Krusader v1.02 - 1.40 needs KDElibs 3</p>
<p>Krusader 1.40 prefers &gt;= KDE 3.2</p>
<p>Krusader v1.50 - v1.51: KDE 3.2 - KDE 3.3</p>
<p>Krusader v1.60.0- v1.70.0: KDE 3.3 - KDE 3.4</p>
<p>Krusader 1.70.x-1.80.x: KDE 3.4 - KDE 3.5</p>
<p><i>KDE 4.x</i></p>
<p>Krusader 2.0-2.4: KDE 4</p>
<p><i>KDE Frameworks 5</i></p>
<p>Krusader 2.5 and newer</p>
<p>The latest version of Krusader can be found at the <b>Krusader website</b>[1].</p> <h2>FEATURES</h2>
<p>OFM filemanager features.</p>
<p>Strong keyboard orientation.</p>
<p>Powerful internal viewer and editor.</p>
<p>Advanced search module that can search in archives. Supports: ace, arj, bzip2, deb, gzip, iso, lha, rar, rpm, tar, xz, zip, and 7-zip.</p>
<p>Directory comparison and filtering.</p>
<p>FTP/Samba client with a connection manager with SFTP/SCP support.</p>
<p>Synchronizer, UserActions, Embedded console.</p>
<p>Compare files by content. Easy editing of file permissions.</p>
<p>Diskusage, Calculate occupied space. Checksum creation-verification.</p>
<p>Fully MIME type-aware (with or without magic!).</p>
<p>Mountmanager, Locate, Krename support.</p>
<p>Root mode, Tabbed panels, Sidebar. Mouse selection modes.</p>
<p>Profiles for: Panels, Key-bindings, Colors.</p>
<p>For more features read <b>the Features page</b>[2].</p> <h2>LICENSE</h2>
<p>Krusader is distributed under the terms of the GNU General Public License.</p>
<p>License version 2 as published by the Free Software Foundation.</p>
<p>See the built-in help for details on the License and the lack of warranty.</p>
<p>The copyright for the project and its name are still held by Shie Erlich and Rafi Yanai.</p> <h2>I18N</h2>
<p>Krusader is translated into many languages.</p>
<p><b>https://l10n.kde.org/stats/gui/trunk-kf5/po/krusader.po/</b></p>
<p>Read the <b>KDE translation howto</b>[3] if you want translate Krusader in your native language.</p> <h2>FAQ</h2>
<p>The latest version of the KRUSADER FAQ can be found on <b>KDE documentation site</b>[4].</p> <h2>SEE ALSO</h2>
<p>The Krusader Handbook, at the krusader help menu.</p>
<p>kf5options(7)</p>
<p>qt5options(7)</p> <h2>AUTHORS</h2>
<p>Krusader is developed by a dedicated team of individuals, known as the Krusader Krew.</p>
<p>Shie Erlich, author [erlich {*} users {.} sourceforge {.} net] (retired)</p>
<p>Rafi Yanai, author [yanai {*} users {.} sourceforge {.} net] (retired)</p>
<p>Dirk Eschler, Webmaster [deschler {*} users {.} sourceforge {.} net] (retired)</p>
<p>Csaba Karai, Developer [ckarai {*} users {.} sourceforge {.} net] (retired)</p>
<p>Heiner Eichmann, Developer [h {.} eichmann {*} gmx.de] (retired)</p>
<p>Jonas Baehr, Developer [jonas.baehr {*} web.de] (retired)</p>
<p>Vaclav Juza, Developer [vaclavjuza {*} seznam {.} cz] (retired)</p>
<p>Jan Lepper, Developer [jan_lepper {*} gmx {.} de] (retired)</p>
<p>Andrey Matveyakin, Developer [a.matveyakin {*} gmail {.} com] (retired)</p>
<p>Davide Gianforte, Developer [davide {*} gengisdave {.} org]</p>
<p>Alexander Bikadorov, Developer [alex.bikadorov {*} kdemail {.} net]</p>
<p>Martin Kostolny, Developer [clearmartin {*} zoho {.} com]</p>
<p>Toni Asensi Esteve, Developer [toni.asensi {*} kdemail {.} net]</p>
<p>Nikita Melnichenko, Developer [nikita+kde {*} melnichenko {.} name]</p>
<p>Frank Schoolmeesters, Documentation &amp; Marketing Coordinator [frank_schoolmeesters {*} yahoo {.} com] (retired)</p>
<p>Richard Holt, Documentation &amp; Proofing [richard {.} holt {*} gmail {.} com] (retired)</p>
<p>Matej Urbancic, Marketing &amp; Product Research [matej {*} amis {.} net] (retired)</p>
<p>Yuri Chornoivan, Documentation &lt;yurchor@ukr.net&gt;</p>
<p>The project is written using KDevelop and Qt Designer.</p> <h2>BUGS</h2>
<p>See the TODO file in the distribution for information on what remains to be done.</p>
<p>For fixes, patches and comments mail to &lt;krusader-devel@googlegroups.com&gt;.</p>
<p>Krusader Krew</p> <h2>AUTHOR</h2>
<p><b>Krusader Krew</b> &lt;krusader-devel@googlegroups.com&gt;</p>
<p>Krusader man page.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Krusader website</dd>
</dl>
<p>https://krusader.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>the Features page</dd>
</dl>
<p>https://docs.kde.org/?application=krusader&amp;branch=stable5&amp;path=features.html</p>
<dl> 
<dt> 3.</dt> 
<dd>KDE translation howto</dd>
</dl>
<p>https://l10n.kde.org/docs/translation-howto/</p>
<dl> 
<dt> 4.</dt> 
<dd>KDE documentation site</dd>
</dl>
<p>https://docs.kde.org/?application=krusader&amp;branch=stable5&amp;path=faq.html</p>

---
title: "qt5options(7)"
name: "qt5options"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qt5options/"
description: "qt5options – Common commandline options for all applications based on the Qt(TM) toolkit"
---

<p>qt5options – Common commandline options for all applications based on the Qt(TM) toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>Qt application [-style= style / -style style] [-stylesheet= stylesheet / -stylesheet stylesheet] [-widgetcount] [-reverse] [-qmljsdebugger= port] [-platform platformName[:options]] [-platformpluginpath path] [-platformtheme platformTheme] [-plugin plugin] [-qwindowgeometry geometry] [-qwindowicon icon] [-qwindowtitle title] [-reverse] [-session session] [-display hostname:screen_number] [-geometry geometry] [-dialogs= [xp|none]] [-fontengine= freetype] [-h, --help and -? on Windows®] [-v --version]</code></pre><h2>OPTIONS</h2>
<p>The following options apply to all Qt(TM) applications:</p>
<p><b>-style=</b> <i>style</i> / <b>-style</b> <i>style</i></p>
<p>Set the application GUI style. Possible values depend on the system configuration. If Qt(TM) is compiled with additional styles or has additional styles as plugins these will be available to the <b>-style</b> command line option.</p>
<p><b>-stylesheet=</b> <i>stylesheet</i> / <b>-stylesheet</b> <i>stylesheet</i></p>
<p>Set the application styleSheet. The value must be a path to a file that contains the Style Sheet.</p>
<p><b>-widgetcount</b></p>
<p>Print debug message at the end about number of widgets left undestroyed and maximum number of widgets existed at the same time.</p>
<p><b>-reverse</b></p>
<p>Set the application's layout direction to Qt::RightToLeft. This option is intended to aid debugging and should not be used in production. The default value is automatically detected from the user's locale (see also QLocale::textDirection()).</p>
<p><b>-qmljsdebugger=</b> <i>port</i></p>
<p>Activate the QML/JS debugger with a specified port. The value must be of format port:1234[,block], where block is optional and will make the application wait until a debugger connects to it.</p>
<p><b>-platform</b> <i>platformName[:options]</i></p>
<p>Specify the Qt(TM) Platform Abstraction (QPA) plugin.</p>
<p><b>-platformpluginpath</b> <i>path</i></p>
<p>Specify the path to platform plugins.</p>
<p><b>-platformtheme</b> <i>platformTheme</i></p>
<p>Specify the platform theme.</p>
<p><b>-plugin</b> <i>plugin</i></p>
<p>Specify additional plugins to load. The argument may appear multiple times.</p>
<p><b>-qwindowgeometry</b> <i>geometry</i></p>
<p>Specify the window geometry for the main window using the X11-syntax. For example: -qwindowgeometry 100x100+50+50</p>
<p><b>-qwindowicon</b> <i>icon</i></p>
<p>Set the default window icon.</p>
<p><b>-qwindowtitle</b> <i>title</i></p>
<p>Set the title of the first window.</p>
<p><b>-session</b> <i>session</i></p>
<p>Restore the application from an earlier session.</p>
<p><b>-display</b> <i>hostname:screen_number</i></p>
<p>Switch displays on X11. Overrides the <b>DISPLAY</b> environment variable.</p>
<p><b>-geometry</b> <i>geometry</i></p>
<p>Specify the window geometry for the main window on X11. For example: -geometry 100x100+50+50</p>
<p><b>-dialogs=</b> <i>[xp|none]</i></p>
<p>Only available for the Windows® platform. XP uses native style dialogs and none disables them.</p>
<p><b>-fontengine=</b> <i>freetype</i></p>
<p>Use the FreeType font engine.</p>
<p><b>-h, --help and -? on </b><b>Windows®</b></p>
<p>Print all options and the application description.</p>
<p><b>-v --version</b></p>
<p>Display the version string of the application.</p> <h2>SEE ALSO</h2>
<p><i>kf5options</i>(7)</p> <h2>AUTHORS</h2>
<p>Man page originally written by Lauri Watts &lt;lauri@kde.org&gt;</p>
<p>Updated to Frameworks 5 by Burkhard Lück &lt;lueck@hube-lueck.de&gt;</p>
<p>The infos for this man page are from <b>QApplication documentation</b>[1], <b>QGuiApplication documentation</b>[2] and <b>QCommandLineParser documentation</b>[3].</p> <h2>AUTHORS</h2>
<p><b>Lauri Watts</b> &lt;lauri@kde.org&gt;</p>
<p>Author.</p>
<p><b>Burkhard Lück</b> &lt;lueck@hube-lueck.de&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>QApplication documentation</dd>
</dl>
<p>https://doc.qt.io/qt-5/qapplication.html#QApplication</p>
<dl> 
<dt> 2.</dt> 
<dd>QGuiApplication documentation</dd>
</dl>
<p>https://doc.qt.io/qt-5/qguiapplication.html#QGuiApplication</p>
<dl> 
<dt> 3.</dt> 
<dd>QCommandLineParser documentation</dd>
</dl>
<p>https://doc.qt.io/qt-5/qcommandlineparser.html</p>

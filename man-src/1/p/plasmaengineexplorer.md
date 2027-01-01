---

title: "plasmaengineexplorer(1)"
name: "plasmaengineexplorer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plasmaengineexplorer/"
description: "plasmaengineexplorer – Provides direct access to plasma data engines"
---

<p>plasmaengineexplorer – Provides direct access to plasma data engines</p> <h2>SYNOPSIS</h2>
<p>plasmaengineexplorer [-v, --version] [-h, --help] [--list] [--heightpixels] [--widthpixels] [-xpixels] [-ypixels] [--enginedata engine] [--sourcedata engine] [--intervalms] [--appapplication]</p><p>plasmaengineexplorer [KDE Generic Options] [Qt Generic Options]</p><h2>DESCRIPTION</h2>
<p><b>plasmaengineexplorer</b> is a graphical tool allowing developers to test Plasma data engines without writing a Plasma applet.</p>
<p>If no options are given, it will start without any data engine selected. The required data engine can be selected from a drop-down list.</p>
<p>Only installed data engines will be found. <b>kbuildsycoca4</b> may need to be run for newly-installed data engines to be found.</p> <h2>OPTIONS</h2>
<p><b>-v, --version</b></p>
<p>Displays version information.</p>
<p><b>-h, --help</b></p>
<p>Displays this help.</p>
<p><b>--list </b><b></b><i>pixels</i></p>
<p>Displays a list of known engines and their descriptions.</p>
<p><b>--height</b></p>
<p>Sets the height of the window, in pixels.</p>
<p><b>--width </b><b></b><i>pixels</i></p>
<p>Sets the width of the window, in pixels.</p>
<p><b>-x </b><b></b><i>pixels</i></p>
<p>Sets the x (horizontal) co-ordinate of the top left corner of the window, in pixels.</p>
<p><b>-y </b><b></b><i>pixels</i></p>
<p>Sets the y (vertical) co-ordinate of the top left corner of the window, in pixels.</p>
<p><b>--engine </b><b></b><i>data engine</i></p>
<p>Start <b>plasmaengineexplorer</b> with the given data engine selected. <i>data engine</i> is the internal name of the data engine given by the X-KDE-PluginInfo-Name key of the desktop file.</p>
<p><b>--source </b><b></b><i>data engine</i></p>
<p>Only valid in conjunction with <b>--engine</b>. Requests a specific source from the data engine when <b>plasmaengineexplorer</b> is started.</p>
<p><b>--interval </b><b></b><i>time</i></p>
<p>Sets the default update interval for requested sources to <i>time</i> milliseconds. If not set, the source will update on demand (for some sources, this will be when new data is available).</p><p>If <b>--source</b> is specified, this is the update interval that will be used when requesting that source.</p> <p><b>--app </b><b></b><i>application</i></p>
<p>Only show engines associated with the parent application; maps to the X-KDE-ParentApp entry in the DataEngine's .desktop file.</p> <h2>SEE ALSO</h2>
<p>More detailed user documentation is available from <b>help:/plasma-desktop</b> (either enter this URL into Konqueror, or run <b></b><b>khelpcenter</b><b> </b><b></b><i>help:/plasma-desktop</i>).</p> <h2>EXAMPLES</h2>
<p>Load the time data engine, showing the local time and updating every second:</p>
 <pre><b></b><b>plasmaengineexplorer</b><b> </b><b></b><b>--engine time</b><b> </b><b></b><b>--source Local</b><b> </b><b></b><b>--interval 1000</b></pre> <h2>AUTHORS</h2>
<p><b>plasmaengineexplorer</b> was written by Aaron Seigo &lt;aseigo@kde.org&gt;.</p>

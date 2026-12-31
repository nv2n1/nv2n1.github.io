---

title: "kdocker(1)"
name: "kdocker"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdocker/"
description: "kdocker"
---

<pre> kdocker - dock any application in the system tray
</pre> <h2>SYNOPSIS</h2>
<pre><code>kdocker [options]</code></pre><h2>DESCRIPTION</h2>
<pre> KDocker is a program that will dock any application to the system tray
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd> <pre> Show author information
    </pre> </dd> 
<dt><b>-b</b></dt> 
<dd> <pre> Suppress the warning dialog when docking non-normal windows (blind mode)
    </pre> </dd> 
<dt><b>-d</b> <i>secs</i></dt> 
<dd> <pre> Maximum time in seconds to allow for a command to start and open a window
 [default: 5 seconds]
    </pre> </dd> 
<dt><b>-e</b> <i>type</i></dt> 
<dd> <pre> Name matching syntax. Choices are:
  n = normal, substring matching [default]
  r = regex (regular expression)
  u = unix wildcard
  w = wildcard
  x = W3C XML Schema 1.1
    </pre> </dd> 
<dt><b>-f</b></dt> 
<dd> <pre> Dock window that has focus (active window)
    </pre> </dd> 
<dt><b>-h</b></dt> 
<dd> <pre> Display this help, then exit
    </pre> </dd> 
<dt><b>-i</b> <i>file</i></dt> 
<dd> <pre> Custom icon path
    </pre> </dd> 
<dt><b>-I</b> <i>file</i></dt> 
<dd> <pre> Custom attention icon path. This icon is set if the title
 of the application window changes while it is iconified.
    </pre> </dd> 
<dt><b>-j</b></dt> 
<dd> <pre> Case sensitive name (title) matching
    </pre> </dd> 
<dt><b>-k</b></dt> 
<dd> <pre> Regex minimal matching
    </pre> </dd> 
<dt><b>-l</b></dt> 
<dd> <pre> Iconify when focus lost
    </pre> </dd> 
<dt><b>-m</b></dt> 
<dd> <pre> Keep application window showing (don't hide on dock)
    </pre> </dd> 
<dt><b>-n</b> <i>name</i></dt> 
<dd> <pre> Match window based on its title
    </pre> </dd> 
<dt><b>-o</b></dt> 
<dd> <pre> Iconify when obscured by other windows
    </pre> </dd> 
<dt><b>-p</b> <i>secs</i></dt> 
<dd> <pre> By default, when the title of the application changes,
 a popup is displayed from the system tray for 4 seconds
 Works well with music players
    </pre> </dd> 
<dt><b>-q</b></dt> 
<dd> <pre> Disable ballooning title changes (quiet)
    </pre> </dd> 
<dt><b>-r</b></dt> 
<dd> <pre> Remove this application from the pager
    </pre> </dd> 
<dt><b>-s</b></dt> 
<dd> <pre> Make the window sticky (appears on all desktops)
    </pre> </dd> 
<dt><b>-t</b></dt> 
<dd> <pre> Remove this application from the taskbar
    </pre> </dd> 
<dt><b>-v, --version</b></dt> 
<dd> <pre> Show the KDocker version string, then exit
    </pre> </dd> 
<dt><b>-w</b> <i>wid</i></dt> 
<dd> <pre> Window id of the application to dock
 Assumes hex number of the form 0x###...
    </pre> </dd> 
<dt><b>-x</b> <i>pid</i></dt> 
<dd> <pre> Process id of the application to dock
 Assumes decimal number of the form ###...
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<pre> KDocker was written by Girish Ramakrishnan
 Revised and maintained by John Schember
</pre> <h2>REPORTING BUGS</h2>
<p>Bugs and wishes to the KDocker Home Page &lt;https://github.com/user-none/KDocker&gt;</p>

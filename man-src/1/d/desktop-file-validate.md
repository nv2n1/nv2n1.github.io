---

title: "desktop-file-validate(1)"
name: "desktop-file-validate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-desktop-file-validate/"
description: "desktop-file-validate – Validate desktop entry files"
---

<p>desktop-file-validate – Validate desktop entry files</p> <h2>SYNOPSIS</h2>
<pre><code>desktop-file-validate [--no-hints] [--no-warn-deprecated] [--warn-kde] FILE...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>desktop-file-validate</i> program is a tool to validate desktop entry files according to the Desktop Entry specification 1.5.</p>
<p>The specification describes a file format to provide information such as name, icon and description for an application. Such a file can then be used as an application launcher and to display the application in the applications menu.</p>
<p>For information about the Desktop Entry specification, see <i>http://freedesktop.org/wiki/Specifications/desktop-entry-spec</i>.</p>
<p>The desktop entry files are commonly called <b>desktop files</b>.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><i>--no-hints</i></dt> 
<dd>Do not output hints about things that might be improved in the desktop file.</dd> 
<dt><i>--no-warn-deprecated</i></dt> 
<dd>Do not warn about usage of deprecated items that were defined in previous versions of the specification.</dd> 
<dt><i>--warn-kde</i></dt> 
<dd>Warn about usage of KDE extensions to the specification. This includes the use of the <b>KDE Desktop Entry</b> group, of the <b>ServiceTypes</b>, <b>DocPath</b>, <b>Keywords</b>, <b>InitialPreference</b>, <b>Dev</b>, <b>FSType</b>, <b>MountPoint</b>, <b>ReadOnly</b>, <b>UnmountIcon</b> keys, or of the <b>Service</b>, <b>ServiceType</b> and <b>FSDevice</b> types.</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs in the <i>desktop-file-validate</i> program, please report these on https://bugs.freedesktop.org.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-desktop-file-edit/">desktop-file-edit</a>(1)</b> <b><a href="/docs/linux/man/1-desktop-file-install/">desktop-file-install</a>(1)</b></p>

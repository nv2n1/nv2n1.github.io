---

title: "xdg-open(1)"
name: "xdg-open"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-open/"
description: "xdg-open – opens a file or URL in the user's preferred application"
---

<p>xdg-open – opens a file or URL in the user's preferred application</p> <h2>SYNOPSIS</h2>
<p>xdg-open {file | URL}</p><p>xdg-open {--help | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>xdg-open opens a file or URL in the user's preferred application. If a URL is provided the URL will be opened in the user's preferred web browser. If a file is provided the file will be opened in the preferred application for files of that type. xdg-open supports file, ftp, http and https URLs.</p>
<p>xdg-open is for use inside a desktop session only. It is not recommended to use xdg-open as root.</p>
<p>As xdg-open can not handle arguments that begin with a “-” it is recommended to pass filepaths in one of the following ways:</p>

<p>•Pass absolute paths, i.e. by using <b>realpath</b> as a preprocessor.</p>

<p>•Prefix known relative filepaths with a “./”. For example using sed -E 's|^[^/]|./\0|'.</p>

<p>•Pass a file URL.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>2</b></p>
<p>One of the files passed on the command line did not exist.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p>
<p>In case of success the process launched from the .desktop file will not be forked off and therefore may result in xdg-open running for a very long time. This behaviour intentionally differs from most desktop specific openers to allow terminal based applications to run using the same terminal xdg-open was called from.</p> <h2>REPORTING ISSUES</h2>
<p>Please keep in mind <b>xdg-open</b> inherits most of the flaws of its configuration and the underlying opener.</p>
<p>In case the command xdg-mime query default &quot;$(xdg-mime query filetype path/to/troublesome_file)&quot; names the program responsible for any unexpected behaviour you can fix that by setting a different handler. (If the program is broken let the developers know)</p>
<p>Also see the security note on <b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1) for the default subcommand.</p>
<p>If a flaw is reproducible using the desktop specific opener (and isn't a configuration issue): Please report to whoever is responsible for that first (reporting to xdg-utils is better than not reporting at all, but since the xdg-utils are maintained in very little spare time a fix will take much longer)</p>
<p>In case an issue specific to xdg-open please report it to https://gitlab.freedesktop.org/xdg/xdg-utils/-/issues .</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1), <b><a href="/docs/linux/man/1-xdg-settings/">xdg-settings</a></b>(1), <b>MIME applications associations specification</b>[1]</p> <h2>EXAMPLES</h2> <pre>xdg-open 'http://www.freedesktop.org/'</pre> <p>Opens the freedesktop.org website in the user's default browser.</p>
 <pre>xdg-open /tmp/foobar.png</pre> <p>Opens the PNG image file /tmp/foobar.png in the user's default image viewing application.</p> <h2>AUTHORS</h2>
<p><b>Kevin Krammer</b></p>
<p>Author.</p>
<p><b>Jeremy White</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>MIME applications associations specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/mime-apps-spec/</p>

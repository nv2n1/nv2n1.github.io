---

title: "xdg-settings(1)"
name: "xdg-settings"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-settings/"
description: "xdg-settings – get various settings from the desktop environment"
---

<p>xdg-settings – get various settings from the desktop environment</p> <h2>SYNOPSIS</h2>
<p>xdg-settings {get | check | set} {property} [subproperty] [value]</p><p>xdg-settings {--help | --list | --manual | --version}</p><h2>DESCRIPTION</h2>
<p>xdg-settings gets various settings from the desktop environment. For instance, desktop environments often provide proxy configuration and default web browser settings. Using xdg-settings these parameters can be extracted for use by applications that do not use the desktop environment's libraries (which would use the settings natively).</p>
<p>xdg-settings is for use inside a desktop session only. It is not recommended to use xdg-settings as root.</p> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show command synopsis.</p>
<p><b>--list</b></p>
<p>List all properties xdg-settings knows about.</p>
<p><b>--manual</b></p>
<p>Show this manual page.</p>
<p><b>--version</b></p>
<p>Show the xdg-utils version information.</p> <h2>PROPERTIES</h2>
<p>When using xdg-settings to get, check or set a desktop setting, properties and possibly sub-properties are used to specify the setting to be changed.</p>
<p>Some properties (such as default-web-browser) fully describe the setting to be changed. Other properties (such as default-url-scheme-handler) require more information (in this case the actual scheme to set the default handler for) which must be provided in a sub-property.</p> <h2>EXIT CODES</h2>
<p>An exit code of 0 indicates success while a non-zero exit code indicates failure. The following failure codes can be returned:</p>
<p><b>1</b></p>
<p>Error in command line syntax.</p>
<p><b>2</b></p>
<p>One of the files passed on the command line did not exist.</p>
<p><b>3</b></p>
<p>A required tool could not be found.</p>
<p><b>4</b></p>
<p>The action failed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-mime/">xdg-mime</a></b>(1), <b><a href="/docs/linux/man/1-xdg-open/">xdg-open</a></b>(1), <b>MIME applications associations specification</b>[1]</p> <h2>EXAMPLES</h2>
<p>Get the desktop file name of the current default web browser</p>
 <pre>        xdg-settings get default-web-browser
      </pre> <p>Check whether the default web browser is firefox.desktop, which can be false even if &quot;get default-web-browser&quot; says that is the current value (if only some of the underlying settings actually reflect that value)</p>
 <pre>        xdg-settings check default-web-browser firefox.desktop
      </pre> <p>Set the default web browser to google-chrome.desktop</p>
 <pre>        xdg-settings set default-web-browser google-chrome.desktop
      </pre> <p>Set the default mailto URL scheme handler to be evolution.desktop</p>
 <pre>        xdg-settings set default-url-scheme-handler mailto evolution.desktop
      </pre>  <h2>AUTHOR</h2>
<p><b>Mike Mammarella</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2011</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>MIME applications associations specification</dd>
</dl>
<p>http://www.freedesktop.org/wiki/Specifications/mime-apps-spec/</p>

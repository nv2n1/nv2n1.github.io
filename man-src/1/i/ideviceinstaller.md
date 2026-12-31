---

title: "ideviceinstaller(1)"
name: "ideviceinstaller"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ideviceinstaller/"
description: "ideviceinstaller – Manage apps on iOS devices."
---

<p>ideviceinstaller – Manage apps on iOS devices.</p> <h2>SYNOPSIS</h2>
<pre><code>ideviceinstaller [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Allows to enumerate, install, upgrade, and uninstall apps on iOS devices.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>list</b></dt> 
<dd>List installed apps on the device. Options:</dd>
</dl> <dl> 
<dt><b>--user</b></dt> 
<dd>List user apps only (apps installed by the user). <b>This is the default.</b></dd> 
<dt><b>--system</b></dt> 
<dd>List system apps only (apps available from the system firmware).</dd> 
<dt><b>--all</b></dt> 
<dd>List all types of apps.</dd> 
<dt><b>--xml</b></dt> 
<dd>Print output as XML Property List.</dd> 
<dt><b>-a, --attribute ATTR</b></dt> 
<dd>Specify attribute to return. This argument can be passed multiple times. If omitted and <b>--xml</b> is *not* specified, the default attributes <b>CFBundleIdentifier</b>, <b>CFBundleShortVersionString</b>, and <b>CFBundleDisplayName</b> will be used. The attributes can be found in the app's Info.plist, but also some extra attributes exist. Some examples:</dd>
</dl> <dl> 
<dt><b>StaticDiskUsage</b> disk usage of installed app</dt> 
 
<dt><b>DynamicDiskUsage</b> app user data disk usage</dt> 
 
<dt><b>Path</b> app installation location</dt> 
 
<dt><b>SignerIdentity</b> code signing identity</dt> 
 
<dt>NOTE: It is suggested to always add CFBundleIdentifier to allow unique identification of the apps.</dt> 

</dl> <dl> 
<dt><b>-b, --bundle-identifier BUNDLEID</b></dt> 
<dd>Only query given bundle identifier. This argument can be passed multiple times.</dd>
</dl> <dl> 
<dt><b>install PATH</b></dt> 
<dd>Install app from a package file specified by PATH. PATH can also be a .ipcc file for carrier bundle installation or a .app directory for developer app installation.</dd>
</dl> <dl> 
<dt><b>-s, --sinf PATH</b></dt> 
<dd>Pass an external SINF file located at PATH.</dd> 
<dt><b>-m, --metadata PATH</b></dt> 
<dd>Pass an external iTunesMetadata file located at PATH.</dd>
</dl> 
<dl> 
<dt><b>uninstall BUNDLEID</b></dt> 
<dd>Uninstall app specified by BUNDLEID.  </dd> 
<dt><b>upgrade PATH</b></dt> 
<dd>Upgrade app from a package file specified by PATH.  </dd>
</dl> <h2>LEGACY COMMANDS</h2>
<p>The following commands are non-functional with iOS 7 or later.</p>
<dl> 
<dt><b>archive BUNDLEID</b></dt> 
<dd>Archive app specified by BUNDLEID. Options:</dd>
</dl> <dl> 
<dt><b>--uninstall</b></dt> 
<dd>Uninstall the package after making an archive</dd> 
<dt><b>--app_only</b></dt> 
<dd>Archive application data only</dd> 
<dt><b>--docs_only</b></dt> 
<dd>Archive documents (user data) only</dd> 
<dt><b>--copy=PATH</b></dt> 
<dd>Copy the app archive to directory PATH when done</dd> 
<dt><b>--remove</b></dt> 
<dd>Only valid when copy=PATH is used: remove after copy</dd>
</dl> 
<dl> 
<dt><b>restore BUNDLEID</b></dt> 
<dd>Restore archived app specified by BUNDLEID.  </dd> 
<dt><b>list-archives</b></dt> 
<dd>List archived apps on the device. Options:</dd>
</dl> <dl> 
<dt><b>--xml</b></dt> 
<dd>Print output as XML Property List.</dd>
</dl> 
<dl> 
<dt><b>remove-archive BUNDLEID</b></dt> 
<dd>Remove app archive specified by BUNDLEID.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>Target specific device by UDID.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>Connect to network device.</dd> 
<dt><b>-w, --notify-wait</b></dt> 
<dd>Wait for app installed/uninstalled notification before reporting success of operation.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage information.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable communication debugging.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Nikias Bassen</p>
<p>Martin Szulecki</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/ideviceinstaller</p>

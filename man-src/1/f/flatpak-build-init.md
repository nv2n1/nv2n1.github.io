---

title: "flatpak-build-init(1)"
name: "flatpak-build-init"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-init/"
description: "flatpak-build-init – Initialize a build directory"
---

<p> flatpak-build-init &#8211; Initialize a build directory </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak build-init</code> [OPTION&#8230;] DIRECTORY APPNAME SDK RUNTIME [BRANCH]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Initializes a directory for building an application. DIRECTORY is the name of the directory. APPNAME is the application id of the app that will be built. SDK and RUNTIME specify the sdk and runtime that the application should be built against and run in. </dd>
<p> The result of this command is that a metadata file is created inside the given directory. Additionally, empty files and var subdirectories are created. </p>
<p> It is an error to run build-init on a directory that has already been initialized as a build directory.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> The architecture to use. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>-v</code>, <code>--var=RUNTIME</code></p>
<dl>
<dd> Initialize var from the named runtime.</dd></dl>
<p> <code>-w</code>, <code>--writable-sdk</code></p>
<dl>
<dd> Initialize /usr with a copy of the sdk, which is writable during flatpak build. This can be used if you need to install build tools in /usr during the build. This is stored in the usr subdirectory of the app dir, but will not be part of the final app.</dd></dl>
<p> <code>--tag=TAG</code></p>
<dl>
<dd> Add a tag to the metadata file. This option can be used multiple times.</dd></dl>
<p> <code>--sdk-extension=EXTENSION</code></p>
<dl>
<dd> When using <code>--writable-sdk</code>, in addition to the sdk, also install the specified extension. This option can be used multiple times.</dd></dl>
<p> <code>--extension=NAME=VARIABLE[=VALUE]</code></p>
<dl>
<dd> Add extension point info.</dd></dl>
<p> <code>--sdk-dir</code></p>
<dl>
<dd> Specify a custom subdirectory to use instead of usr for <code>--writable-sdk</code>.</dd></dl>
<p> <code>--update</code></p>
<dl>
<dd> Re-initialize the sdk and var, don&#8217;t fail if already initialized.</dd></dl>
<p> <code>--base=APP</code></p>
<dl>
<dd> Initialize the application with files from another specified application.</dd></dl>
<p> <code>--base-version=VERSION</code></p>
<dl>
<dd> Specify the version to use for <code>--base</code>. If not specified, will default to &quot;master&quot;.</dd></dl>
<p> <code>--base-extension=EXTENSION</code></p>
<dl>
<dd> When using <code>--base</code>, also install the specified extension from the app. This option can be used multiple times.</dd></dl>
<p> <code>--type=TYPE</code></p>
<dl>
<dd> This can be used to build different types of things. The default is &quot;app&quot; which is a regular app, but &quot;runtime&quot; creates a runtime based on an existing runtime, and &quot;extension&quot; creates an extension for an app or runtime.</dd></dl>
<p> <code>--extension-tag=EXTENSION_TAG</code></p>
<dl>
<dd> If building an extension, the tag to use when searching for the mount point of the extension.</dd></dl>
<p> <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak build-init /build/my-app org.gnome.Sdk org.gnome.Platform 3.16</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></code>(1) </p>

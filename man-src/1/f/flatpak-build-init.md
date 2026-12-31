---

title: "flatpak-build-init(1)"
name: "flatpak-build-init"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-init/"
description: "flatpak-build-init – Initialize a build directory"
---

<p>flatpak-build-init – Initialize a build directory</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-init [OPTION...] DIRECTORY APPNAME SDK RUNTIME [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Initializes a separate build directory. DIRECTORY is the name of the directory. APPNAME is the application id of the app that will be built. SDK and RUNTIME specify the sdk and runtime that the application should be built against and run in. BRANCH specify the version of sdk and runtime</p>
<p>Initializes a directory as build directory which can be used as target directory of <b>flatpak build</b>. It creates a metadata inside the given directory. Additionally, empty files and var subdirectories are created.</p>
<p>It is an error to run build-init on a directory that has already been initialized as a build directory.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to use. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>-v</b>, <b>--var=RUNTIME</b></p>
<p>Initialize var from the named runtime.</p>
<p><b>-w</b>, <b>--writable-sdk</b></p>
<p>Initialize /usr with a copy of the sdk, which is writable during flatpak build. This can be used if you need to install build tools in /usr during the build. This is stored in the usr subdirectory of the app dir, but will not be part of the final app.</p>
<p><b>--tag=TAG</b></p>
<p>Add a tag to the metadata file. This option can be used multiple times.</p>
<p><b>--sdk-extension=EXTENSION</b></p>
<p>When using <b>--writable-sdk</b>, in addition to the sdk, also install the specified extension. This option can be used multiple times.</p>
<p><b>--extension=NAME=VARIABLE[=VALUE]</b></p>
<p>Add extension point info.</p>
<p><b>--sdk-dir</b></p>
<p>Specify a custom subdirectory to use instead of usr for <b>--writable-sdk</b>.</p>
<p><b>--update</b></p>
<p>Re-initialize the sdk and var, don't fail if already initialized.</p>
<p><b>--base=APP</b></p>
<p>Initialize the application with files from another specified application.</p>
<p><b>--base-version=VERSION</b></p>
<p>Specify the version to use for <b>--base</b>. If not specified, will default to &quot;master&quot;.</p>
<p><b>--base-extension=EXTENSION</b></p>
<p>When using <b>--base</b>, also install the specified extension from the app. This option can be used multiple times.</p>
<p><b>--type=TYPE</b></p>
<p>This can be used to build different types of things. The default is &quot;app&quot; which is a regular app, but &quot;runtime&quot; creates a runtime based on an existing runtime, and &quot;extension&quot; creates an extension for an app or runtime.</p>
<p><b>--extension-tag=EXTENSION_TAG</b></p>
<p>If building an extension, the tag to use when searching for the mount point of the extension.</p>
<p><b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build-init /build/my-app org.example.myapp org.gnome.Sdk org.gnome.Platform 3.36</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></b>(1)</p>

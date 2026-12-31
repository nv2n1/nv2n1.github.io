---

title: "flatpak-install(1)"
name: "flatpak-install"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-install/"
description: "flatpak-install – Install an application or runtime"
---

<p>flatpak-install – Install an application or runtime</p> <h2>SYNOPSIS</h2>
<p>flatpak install [OPTION...] [REMOTE] REF...</p><p>flatpak install [OPTION...] [--from|--bundle|--image] LOCATION</p><h2>DESCRIPTION</h2>
<p>Installs an application or runtime. The primary way to install is to specify a REMOTE name as the source and one or more REFs to specify the application or runtime to install. If REMOTE is omitted, the configured remotes are searched for the first REF and the user is asked to confirm the resulting choice.</p>
<p>Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is in the remote, and if there are multiple matches you will be prompted to choose one of them. You will also be prompted with choices if REF doesn't match anything in the remote exactly but is similar to one or more refs in the remote (e.g. &quot;devhelp&quot; is similar to &quot;org.gnome.Devhelp&quot;), but this fuzzy matching behavior is disabled if REF contains any slashes or periods.</p>
<p>By default this looks for both apps and runtimes with the given REF in the specified REMOTE, but you can limit this by using the <b>--app</b> or <b>--runtime</b> option, or by supplying the initial element in the REF.</p>
<p>If REMOTE is a uri or a path (absolute or relative starting with ./) to a local repository, then that repository will be used as the source, and a temporary remote will be created for the lifetime of the REF.</p>
<p>If the specified REMOTE has a collection ID configured on it, Flatpak will search the sideload-repos directories configured either with the <b>--sideload-repo</b> option, or on a per-installation or system-wide basis (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)).</p>
<p>For OCI remotes, sideload repositories can also be specified as <b>--sideload-repo=oci:PATH</b> or <b>--sideload-repo=oci-archive:PATH</b>, where path points to an OCI image layout or archive of an OCI image layout. (See <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a></b>(5).) When specified in this fashion, the images found in the image layout are available for all OCI remotes, without regard to collection ID. For this reason, there is no directory equivalent - it can only be specified on the command line.</p>
<p>The alternative form of the command (with <b>--from</b>, <b>--bundle</b>, or <b>--image</b>) allows to install directly from a source. The source can be a .flatpak single-file bundle, .flatpakref application description, or a reference to an OCI image. The options are optional if the first argument has the expected filename extension or prefix.</p>
<p>Note that flatpak allows to have multiple branches of an application and runtimes installed and used at the same time. However, only one version of an application can be current, meaning its exported files (for instance desktop files and icons) are visible to the host. The last installed version is made current by default, but this can manually changed with flatpak make-current.</p>
<p>Unless overridden with the <b>--user</b> or the <b>--installation</b> option, this command installs the application or runtime in the default system-wide installation.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--bundle</b></p>
<p>Treat LOCATION as a single-bundle file. This is assumed if the argument ends with .flatpak.</p>
<p><b>--from</b></p>
<p>Treat LOCATION as an application description file. This is assumed if the argument ends with .flatpakref.</p>
<p><b>--image</b></p>
<p>Treat LOCATION as the location of a Flatpak in OCI image format. [LOCATION] is in the format of <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a></b>(5). Supported schemes are docker://, oci:, and oci-archive:. This is assumed if the argument starts with one of these schemes.</p>
<p><b>--reinstall</b></p>
<p>Uninstall first if already installed.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Install the application or runtime in a per-user installation.</p>
<p><b>--system</b></p>
<p>Install the application or runtime in the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Install the application or runtime in a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>The default architecture to install for, if not given explicitly in the REF. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--subpath=PATH</b></p>
<p>Install only a subpath of REF. This is mainly used to install a subset of locales. This can be added multiple times to install multiple subpaths.</p>
<p><b>--gpg-file=FILE</b></p>
<p>Check bundle signatures with GPG key from FILE (- for stdin).</p>
<p><b>--no-deploy</b></p>
<p>Download the latest version, but don't deploy it.</p>
<p><b>--no-pull</b></p>
<p>Don't download the latest version, deploy whatever is locally available.</p>
<p><b>--no-related</b></p>
<p>Don't download related extensions, such as the locale data.</p>
<p><b>--no-deps</b></p>
<p>Don't verify runtime dependencies when installing.</p>
<p><b>--or-update</b></p>
<p>Normally install just ignores things that are already installed (printing a warning), but if --or-update is specified it silently turns it into an update operation instead.</p>
<p><b>--app</b></p>
<p>Assume that all REFs are apps if not explicitly specified.</p>
<p><b>--runtime</b></p>
<p>Assume that all REFs are runtimes if not explicitly specified.</p>
<p><b>--sideload-repo=PATH</b></p>
<p>Adds an extra local ostree repo as a source for installation. This is equivalent to using the sideload-repos directories (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)), but can be done on a per-command basis. Any path added here is used in addition to ones in those directories.</p>
<p><b>--include-sdk</b></p>
<p>For each app being installed, also installs the SDK that was used to build it. Implies <b>--or-update</b>; incompatible with <b>--no-deps</b>.</p>
<p><b>--include-debug</b></p>
<p>For each ref being installed, as well as all dependencies, also installs its debug info. Implies <b>--or-update</b>; incompatible with <b>--no-deps</b>.</p>
<p><b>-y</b>, <b>--assumeyes</b></p>
<p>Automatically answer yes to all questions (or pick the most prioritized answer). This is useful for automation.</p>
<p><b>--noninteractive</b></p>
<p>Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak install gedit</b></p>
<p><b>$ flatpak install flathub org.gnome.gedit</b></p>
<p><b>$ flatpak --installation=default install flathub org.gnome.gedit</b></p>
<p><b>$ flatpak --user install flathub org.gnome.gedit//3.30</b></p>
<p><b>$ flatpak --user install https://flathub.org/repo/appstream/org.gnome.gedit.flatpakref</b></p>
<p><b>$ flatpak --system install org.gnome.gedit.flatpakref</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-update/">flatpak-update</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-list/">flatpak-list</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-bundle/">flatpak-build-bundle</a></b>(1), <b>flatpakref</b>(5), <b><a href="/docs/linux/man/1-flatpak-make-current/">flatpak-make-current</a></b>(1), <b>ostree-find-remotes</b>(1)</p>

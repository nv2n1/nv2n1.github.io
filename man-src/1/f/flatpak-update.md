---

title: "flatpak-update(1)"
name: "flatpak-update"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-update/"
description: "flatpak-update – Update an application or runtime"
---

<p>flatpak-update – Update an application or runtime</p> <h2>SYNOPSIS</h2>
<p>flatpak update [OPTION...] [REF...]</p><p>flatpak update [OPTION...] --appstream [REMOTE]</p><h2>DESCRIPTION</h2>
<p>Updates applications and runtimes. REF is a reference to the application or runtime to update. If no REF is given, everything is updated, as well as appstream info for all remotes.</p>
<p>Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is installed, and if there are multiple matches an error message will list the alternatives.</p>
<p>By default this looks for both apps and runtimes with the given REF, but you can limit this by using the <b>--app</b> or <b>--runtime</b> option, or by supplying the initial element in the REF.</p>
<p>Normally, this command updates the application to the tip of its branch. But it is possible to check out another commit, with the <b>--commit</b> option.</p>
<p>If the configured remote for a ref being updated has a collection ID configured on it, Flatpak will search the sideload-repos directories configured either with the <b>--sideload-repo</b> option, or on a per-installation or system-wide basis (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)).</p>
<p>For OCI remotes, sideload repositories can also be specified as <b>--sideload-repo=oci:PATH</b> or <b>--sideload-repo=oci-archive:PATH</b>, where path points to an OCI image layout or archive of an OCI image layout. (See <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a></b>(5).) When specified in this fashion, the images found in the image layout are available for all OCI remotes, without regard to collection ID. For this reason, there is no directory equivalent - it can only be specified on the command line.</p>
<p>Note that updating a runtime is different from installing a different branch, and runtime updates are expected to keep strict compatibility. If an application update does cause a problem, it is possible to go back to the previous version, with the <b>--commit</b> option.</p>
<p>In addition to updates, this command will offer to uninstall any unused end-of-life runtimes. Runtimes that were explicitly installed (not as a dependency) or explicitly pinned (see <b>flatpak-pin</b>(1)) are left installed even if unused and end-of-life.</p>
<p>Unless overridden with the <b>--user</b>, <b>--system</b> or <b>--installation</b> option, this command updates any matching refs in the standard system-wide installation and the per-user one.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Update a per-user installation.</p>
<p><b>--system</b></p>
<p>Update the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Updates a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to update for. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--subpath=PATH</b></p>
<p>Install only a subpath of the ref. This is mainly used to install a subset of locales. This can be added multiple times to install multiple subpaths. If this is not specified the subpaths specified at install time are reused.</p>
<p><b>--commit=COMMIT</b></p>
<p>Update to this commit, instead of the tip of the branch. You can find commits using <b>flatpak remote-info --log REMOTE REF</b>.</p>
<p><b>--no-deploy</b></p>
<p>Download the latest version, but don't deploy it.</p>
<p><b>--no-pull</b></p>
<p>Don't download the latest version, deploy whatever is locally available.</p>
<p><b>--no-related</b></p>
<p>Don't download related extensions, such as the locale data.</p>
<p><b>--no-deps</b></p>
<p>Don't update or install runtime dependencies when installing.</p>
<p><b>--app</b></p>
<p>Only look for an app with the given name.</p>
<p><b>--appstream</b></p>
<p>Update appstream for REMOTE, or all remotes if no remote is specified.</p>
<p><b>--runtime</b></p>
<p>Only look for a runtime with the given name.</p>
<p><b>--sideload-repo=PATH</b></p>
<p>Adds an extra local ostree repo as a source for installation. This is equivalent to using the sideload-repos directories (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)), but can be done on a per-command basis. Any path added here is used in addition to ones in those directories.</p>
<p><b>-y</b>, <b>--assumeyes</b></p>
<p>Automatically answer yes to all questions (or pick the most prioritized answer). This is useful for automation.</p>
<p><b>--noninteractive</b></p>
<p>Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</p>
<p><b>--force-remove</b></p>
<p>Remove old files even if they're in use by a running application.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user update org.gnome.gedit</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-list/">flatpak-list</a></b>(1), <b>ostree-find-remotes</b>(1)</p>

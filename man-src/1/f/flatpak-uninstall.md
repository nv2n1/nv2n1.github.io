---

title: "flatpak-uninstall(1)"
name: "flatpak-uninstall"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-uninstall/"
description: "flatpak-uninstall – Uninstall an application or runtime"
---

<p>flatpak-uninstall – Uninstall an application or runtime</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak uninstall [OPTION...] [REF...]</code></pre><h2>DESCRIPTION</h2>
<p>Uninstalls an application or runtime. REF is a reference to the application or runtime to uninstall.</p>
<p>Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is installed, and if there are multiple matches you will be prompted to choose between them. You will also be prompted if REF doesn't match any installed ref exactly but is similar (e.g. &quot;gedit&quot; is similar to &quot;org.gnome.gedit&quot;), but this fuzzy matching behavior is disabled if REF contains any slashes or periods.</p>
<p>By default this looks for both installed apps and runtimes with the given REF, but you can limit this by using the <b>--app</b> or <b>--runtime</b> option, or by supplying the initial element in the REF.</p>
<p>Normally, this command removes the ref for this application/runtime from the local OSTree repository and purges any objects that are no longer needed to free up disk space. If the same application is later reinstalled, the objects will be pulled from the remote repository again. The <b>--keep-ref</b> option can be used to prevent this.</p>
<p>When <b>--delete-data</b> is specified while removing an app, its data directory in ~/.var/app and any permissions it might have are removed. When <b>--delete-data</b> is used without a REF, all 'unowned' app data is removed.</p>
<p>Unless overridden with the <b>--system</b>, <b>--user</b>, or <b>--installation</b> options, this command searches both the system-wide installation and the per-user one for REF and errors out if it exists in more than one.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--keep-ref</b></p>
<p>Keep the ref for the application and the objects belonging to it in the local repository.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Uninstalls from a per-user installation.</p>
<p><b>--system</b></p>
<p>Uninstalls from the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Uninstalls from a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to uninstall, instead of the architecture of the host system. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--all</b></p>
<p>Remove all refs on the system.</p>
<p><b>--unused</b></p>
<p>Remove unused refs on the system.</p>
<p><b>-y</b>, <b>--assumeyes</b></p>
<p>Automatically answer yes to all questions. This is useful for automation.</p>
<p><b>--noninteractive</b></p>
<p>Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</p>
<p><b>--app</b></p>
<p>Only look for an app with the given name.</p>
<p><b>--runtime</b></p>
<p>Only look for a runtime with the given name.</p>
<p><b>--no-related</b></p>
<p>Don't uninstall related extensions, such as the locale data.</p>
<p><b>--force-remove</b></p>
<p>Remove files even if they're in use by a running application.</p>
<p><b>--delete-data</b></p>
<p>Remove app data in ~/.var/app and in the permission store.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user uninstall org.gnome.gedit</b></p>

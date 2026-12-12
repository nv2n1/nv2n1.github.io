---

title: "flatpak-uninstall(1)"
name: "flatpak-uninstall"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-uninstall/"
description: "flatpak-uninstall – Uninstall an application or runtime"
---

<p> flatpak-uninstall &#8211; Uninstall an application or runtime </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak uninstall</code> [OPTION&#8230;] [REF&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Uninstalls an application or runtime. REF is a reference to the application or runtime to uninstall. </dd>
<p> Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is installed, and if there are multiple matches you will be prompted to choose between them. You will also be prompted if REF doesn&#8217;t match any installed ref exactly but is similar (e.g. &quot;gedit&quot; is similar to &quot;org.gnome.gedit&quot;). </p>
<p> By default this looks for both installed apps and runtimes with the given REF, but you can limit this by using the <code>--app</code> or <code>--runtime</code> option, or by supplying the initial element in the REF. </p>
<p> Normally, this command removes the ref for this application/runtime from the local OSTree repository and purges any objects that are no longer needed to free up disk space. If the same application is later reinstalled, the objects will be pulled from the remote repository again. The <code>--keep-ref</code> option can be used to prevent this. </p>
<p> When <code>--delete-data</code> is specified while removing an app, its data directory in ~/.var/app and any permissions it might have are removed. When <code>--delete-data</code> is used without a REF, all &#8216;unowned&#8217; app data is removed. </p>
<p> Unless overridden with the <code>--system</code>, <code>--user</code>, or <code>--installation</code> options, this command searches both the system-wide installation and the per-user one for REF and errors out if it exists in more than one.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--keep-ref</code></p>
<dl>
<dd> Keep the ref for the application and the objects belonging to it in the local repository.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Uninstalls from a per-user installation.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Uninstalls from the default system-wide installation.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Uninstalls from a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> The architecture to uninstall, instead of the architecture of the host system. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>--all</code></p>
<dl>
<dd> Remove all refs on the system.</dd></dl>
<p> <code>--unused</code></p>
<dl>
<dd> Remove unused refs on the system.</dd></dl>
<p> <code>-y</code>, <code>--assumeyes</code></p>
<dl>
<dd> Automatically answer yes to all questions. This is useful for automation.</dd></dl>
<p> <code>--noninteractive</code></p>
<dl>
<dd> Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</dd></dl>
<p> <code>--app</code></p>
<dl>
<dd> Only look for an app with the given name.</dd></dl>
<p> <code>--runtime</code></p>
<dl>
<dd> Only look for a runtime with the given name.</dd></dl>
<p> <code>--no-related</code></p>
<dl>
<dd> Don&#8217;t uninstall related extensions, such as the locale data.</dd></dl>
<p> <code>--force-remove</code></p>
<dl>
<dd> Remove files even if they&#8217;re in use by a running application.</dd></dl>
<p> <code>--delete-data</code></p>
<dl>
<dd> Remove app data in ~/.var/app and in the permission store.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak --user uninstall org.gnome.gedit</code> </p>

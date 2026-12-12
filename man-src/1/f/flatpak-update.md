---

title: "flatpak-update(1)"
name: "flatpak-update"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-update/"
description: "flatpak-update – Update an application or runtime"
---

<p> flatpak-update &#8211; Update an application or runtime </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak update</code> [OPTION&#8230;] [REF&#8230;]</dt>
<dt> <code>flatpak update</code> [OPTION&#8230;] &#8211;appstream [REMOTE]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Updates applications and runtimes. REF is a reference to the application or runtime to update. If no REF is given, everything is updated, as well as appstream info for all remotes. </dd>
<p> Each REF argument is a full or partial identifier in the flatpak ref format, which looks like &quot;(app|runtime)/ID/ARCH/BRANCH&quot;. All elements except ID are optional and can be left out, including the slashes, so most of the time you need only specify ID. Any part left out will be matched against what is installed, and if there are multiple matches an error message will list the alternatives. </p>
<p> By default this looks for both apps and runtimes with the given REF, but you can limit this by using the <code>--app</code> or <code>--runtime</code> option, or by supplying the initial element in the REF. </p>
<p> Normally, this command updates the application to the tip of its branch. But it is possible to check out another commit, with the &#8211;commit option. </p>
<p> If the configured remote for a ref being updated has a collection ID configured on it, flatpak will search mounted filesystems such as USB drives as well as Avahi services advertised on the local network for the needed refs, in order to support offline updates. See <code>ostree-find-remotes</code>(1) for more information. </p>
<p> Note that updating a runtime is different from installing a different branch, and runtime updates are expected to keep strict compatibility. If an application update does cause a problem, it is possible to go back to the previous version, with the <code>--commit</code> option. </p>
<p> Unless overridden with the <code>--user</code>, <code>--system</code> or <code>--installation</code> option, this command updates any matching refs in the standard system-wide installation and the per-user one.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Update a per-user installation.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Update the default system-wide installation.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Updates a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--arch=ARCH</code></p>
<dl>
<dd> The architecture to update for. See <code>flatpak --supported-arches</code> for architectures supported by the host.</dd></dl>
<p> <code>--subpath=PATH</code></p>
<dl>
<dd> Install only a subpath of the ref. This is mainly used to install a subset of locales. This can be added multiple times to install multiple subpaths. If this is not specified the subpaths specified at install time are reused.</dd></dl>
<p> <code>--commit=COMMIT</code></p>
<dl>
<dd> Update to this commit, instead of the tip of the branch. You can find commits using <code>flatpak remote-info --log REMOTE REF</code>.</dd></dl>
<p> <code>--no-deploy</code></p>
<dl>
<dd> Download the latest version, but don&#8217;t deploy it.</dd></dl>
<p> <code>--no-pull</code></p>
<dl>
<dd> Don&#8217;t download the latest version, deploy whatever is locally available.</dd></dl>
<p> <code>--no-related</code></p>
<dl>
<dd> Don&#8217;t download related extensions, such as the locale data.</dd></dl>
<p> <code>--no-deps</code></p>
<dl>
<dd> Don&#8217;t update or install runtime dependencies when installing.</dd></dl>
<p> <code>--app</code></p>
<dl>
<dd> Only look for an app with the given name.</dd></dl>
<p> <code>--appstream</code></p>
<dl>
<dd> Update appstream for REMOTE, or all remotes if no remote is specified.</dd></dl>
<p> <code>--runtime</code></p>
<dl>
<dd> Only look for a runtime with the given name.</dd></dl>
<p> <code>-y</code>, <code>--assumeyes</code></p>
<dl>
<dd> Automatically answer yes to all questions (or pick the most prioritized answer). This is useful for automation.</dd></dl>
<p> <code>--noninteractive</code></p>
<dl>
<dd> Produce minimal output and avoid most questions. This is suitable for use in non-interactive situations, e.g. in a build script.</dd></dl>
<p> <code>--force-remove</code></p>
<dl>
<dd> Remove old files even if they&#8217;re in use by a running application.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak --user update org.gnome.gedit</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-list/">flatpak-list</a></code>(1), <code>ostree-find-remotes</code>(1) </p>

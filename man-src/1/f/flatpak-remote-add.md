---

title: "flatpak-remote-add(1)"
name: "flatpak-remote-add"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-add/"
description: "flatpak-remote-add – Add a remote repository"
---

<p> flatpak-remote-add &#8211; Add a remote repository </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-add</code> [OPTION&#8230;] NAME LOCATION</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Adds a remote repository to the flatpak repository configuration. NAME is the name for the new remote, and LOCATION is a url or pathname. The LOCATION is either a flatpak repository, or a .flatpakrepo file which describes a repository. In the former case you may also have to specify extra options, such as the gpg key for the repo. </dd>
<p> Unless overridden with the <code>--user</code> or <code>--installation</code> options, this command changes the default system-wide installation.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--from</code></p>
<dl>
<dd> Assume the URI is a .flatpakrepo file rather than the repository itself. This is enabled by default if the extension is .flatpakrepo, so generally you don&#8217;t need this option.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Modify the per-user configuration.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Modify the default system-wide configuration.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Modify a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--no-gpg-verify</code></p>
<dl>
<dd> Disable GPG verification for the added remote.</dd></dl>
<p> <code>--prio=PRIO</code></p>
<dl>
<dd> Set the priority for the remote. Default is 1, higher is more prioritized. This is mainly used for graphical installation tools.</dd></dl>
<p> <code>--no-enumerate</code></p>
<dl>
<dd> Mark the remote as not enumerated. This means the remote will not be used to list applications, for instance in graphical installation tools.</dd></dl>
<p> <code>--no-use-for-deps</code></p>
<dl>
<dd> Mark the remote as not to be used for automatic runtime dependency resolution.</dd></dl>
<p> <code>--if-not-exists</code></p>
<dl>
<dd> Do nothing if the provided remote already exists.</dd></dl>
<p> <code>--disable</code></p>
<dl>
<dd> Disable the added remote.</dd></dl>
<p> <code>--title=TITLE</code></p>
<dl>
<dd> A title for the remote, e.g. for display in a UI.</dd></dl>
<p> <code>--comment=COMMENT</code></p>
<dl>
<dd> A single-line comment for the remote, e.g. for display in a UI.</dd></dl>
<p> <code>--description=DESCRIPTION</code></p>
<dl>
<dd> A full-paragraph description for the remote, e.g. for display in a UI.</dd></dl>
<p> <code>--homepage=URL</code></p>
<dl>
<dd> URL for a website for the remote, e.g. for display in a UI.</dd></dl>
<p> <code>--icon=URL</code></p>
<dl>
<dd> URL for an icon for the remote, e.g. for display in a UI.</dd></dl>
<p> <code>--default-branch=BRANCH</code></p>
<dl>
<dd> A default branch for the remote, mainly for use in a UI.</dd></dl>
<p> <code>--filter=PATH</code></p>
<dl>
<dd> Add a local filter to the remote. A filter file is a list of lines, each file starting with &quot;allow&quot; or &quot;deny&quot;, and then a glob for the ref to allow or disallow. The globs specify a partial ref (i.e. you can leave out trailing parts which will then match everything), but otherwise only &quot;*&quot; is special, matching anything in that part of the ref. </dd>
<p> By default all refs are allowed, but if a ref matches a deny rule it is disallowed unless it specifically matches an allow rule. This means you can use this to implement both whitelisting and blacklisting. </p>
<p> Here is an example filter file: </p>
<dl>
<dd>
<pre>
# This is a whitelist style filter as it denies all first
deny *
allow runtime/org.freedesktop.*
allow org.some.app/arm
allow org.signal.Signal/*/stable
allow org.signal.Signal.*/*/stable
</pre>
</dd></dl>
</dl>
<p> <code>--gpg-import=FILE</code></p>
<dl>
<dd> Import gpg keys from the specified keyring file as trusted for the new remote. If the file is &#8211; the keyring is read from standard input.</dd></dl>
<p> <code>--authenticator-name=NAME</code></p>
<dl>
<dd> Specify the authenticator to use for the remote.</dd></dl>
<p> <code>--authenticator-option=KEY=VALUE</code></p>
<dl>
<dd> Specify an authenticator option for the remote.</dd></dl>
<p> <code>--authenticator-install</code></p>
<dl>
<dd> Enable auto-installation of authenticator.</dd></dl>
<p> <code>--no-authenticator-install</code></p>
<dl>
<dd> Disable auto-installation of authenticator.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak remote-add gnome <a rel="nofollow" href="https://sdk.gnome.org/gnome.flatpakrepo">https://sdk.gnome.org/gnome.flatpakrepo</a></code> </p>
<p> <code>$ flatpak --user remote-add --no-gpg-verify test-repo <a rel="nofollow" href="https://people.gnome.org/~alexl/gnome-sdk/repo/">https://people.gnome.org/~alexl/gnome-sdk/repo/</a></code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-delete/">flatpak-remote-delete</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></code>(1), <code><a href="/docs/linux/man/5-flatpak-flatpakrepo/">flatpak-flatpakrepo</a></code>(5) </p>

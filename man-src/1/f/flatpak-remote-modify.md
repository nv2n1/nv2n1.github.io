---

title: "flatpak-remote-modify(1)"
name: "flatpak-remote-modify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-modify/"
description: "flatpak-remote-modify – Modify a remote repository"
---

<p> flatpak-remote-modify &#8211; Modify a remote repository </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-modify</code> [OPTION&#8230;] NAME</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Modifies options for an existing remote repository in the flatpak repository configuration. NAME is the name for the remote. </dd>
<p> Unless overridden with the <code>--system</code>, <code>--user</code>, or <code>--installation</code> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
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
<p> <code>--gpg-verify</code></p>
<dl>
<dd> Enable GPG verification for the added remote.</dd></dl>
<p> <code>--prio=PRIO</code></p>
<dl>
<dd> Set the priority for the remote. Default is 1, higher is more prioritized. This is mainly used for graphical installation tools.</dd></dl>
<p> <code>--no-enumerate</code></p>
<dl>
<dd> Mark the remote as not enumerated. This means the remote will not be used to list applications, for instance in graphical installation tools.</dd></dl>
<p> <code>--no-use-for-deps</code></p>
<dl>
<dd> Mark the remote as not to be used for automatic runtime dependency resolution.</dd></dl>
<p> <code>--disable</code></p>
<dl>
<dd> Disable the remote. Disabled remotes will not be automatically updated from.</dd></dl>
<p> <code>--enable</code></p>
<dl>
<dd> Enable the remote.</dd></dl>
<p> <code>--enumerate</code></p>
<dl>
<dd> Mark the remote as enumerated. This means the remote will be used to list applications, for instance in graphical installation tools.</dd></dl>
<p> <code>--use-for-deps</code></p>
<dl>
<dd> Mark the remote as to be used for automatic runtime dependency resolution.</dd></dl>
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
<p> <code>--collection-id=COLLECTION-ID</code></p>
<dl>
<dd> The globally unique identifier of the remote repository, to allow mirrors to be grouped. This must only be set to the collection ID provided by the remote, and must not be set if the remote does not provide a collection ID.</dd></dl>
<p> <code>--url=URL</code></p>
<dl>
<dd> Set a new URL.</dd></dl>
<p> <code>--update-metadata</code></p>
<dl>
<dd> Update the remote&#8217;s extra metadata from the OSTree repository&#8217;s summary file. Only xa.title and xa.default-branch are supported at the moment.</dd></dl>
<p> <code>--no-filter</code>, <code>--filter=FILE</code></p>
<dl>
<dd> Modify the path (or unset) for the local filter used for this remote. See <code><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></code>(1) for details about the filter file format.</dd></dl>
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
<p> <code>$ flatpak --user remote-modify --no-gpg-verify test-repo</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-delete/">flatpak-remote-delete</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></code>(1) </p>

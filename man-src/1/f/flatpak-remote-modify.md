---

title: "flatpak-remote-modify(1)"
name: "flatpak-remote-modify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-modify/"
description: "flatpak-remote-modify – Modify a remote repository"
---

<p>flatpak-remote-modify – Modify a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remote-modify [OPTION...] NAME</code></pre><h2>DESCRIPTION</h2>
<p>Modifies options for an existing remote repository in the flatpak repository configuration. NAME is the name for the remote.</p>
<p>Unless overridden with the <b>--system</b>, <b>--user</b>, or <b>--installation</b> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Modify the per-user configuration.</p>
<p><b>--system</b></p>
<p>Modify the default system-wide configuration.</p>
<p><b>--installation=NAME</b></p>
<p>Modify a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--no-gpg-verify</b></p>
<p>Disable GPG verification for the added remote.</p>
<p><b>--gpg-verify</b></p>
<p>Enable GPG verification for the added remote.</p>
<p><b>--prio=PRIO</b></p>
<p>Set the priority for the remote. Default is 1, higher is more prioritized. This is mainly used for graphical installation tools.</p>
<p><b>--subset=SUBSET</b></p>
<p>Limit the refs available from the remote to those that are part of the named subset.</p>
<p><b>--no-enumerate</b></p>
<p>Mark the remote as not enumerated. This means the remote will not be used to list applications, for instance in graphical installation tools. It will also not be used for runtime dependency resolution (as with <b>--no-use-for-deps</b>).</p>
<p><b>--no-use-for-deps</b></p>
<p>Mark the remote as not to be used for automatic runtime dependency resolution.</p>
<p><b>--disable</b></p>
<p>Disable the remote. Disabled remotes will not be automatically updated from.</p>
<p><b>--enable</b></p>
<p>Enable the remote.</p>
<p><b>--enumerate</b></p>
<p>Mark the remote as enumerated. This means the remote will be used to list applications, for instance in graphical installation tools.</p>
<p><b>--use-for-deps</b></p>
<p>Mark the remote as to be used for automatic runtime dependency resolution.</p>
<p><b>--title=TITLE</b></p>
<p>A title for the remote, e.g. for display in a UI.</p>
<p><b>--comment=COMMENT</b></p>
<p>A single-line comment for the remote, e.g. for display in a UI.</p>
<p><b>--description=DESCRIPTION</b></p>
<p>A full-paragraph description for the remote, e.g. for display in a UI.</p>
<p><b>--homepage=URL</b></p>
<p>URL for a website for the remote, e.g. for display in a UI.</p>
<p><b>--icon=URL</b></p>
<p>URL for an icon for the remote, e.g. for display in a UI.</p>
<p><b>--default-branch=BRANCH</b></p>
<p>A default branch for the remote, mainly for use in a UI.</p>
<p><b>--collection-id=COLLECTION-ID</b></p>
<p>The globally unique identifier of the remote repository, to allow mirrors to be grouped. This must only be set to the collection ID provided by the remote, and must not be set if the remote does not provide a collection ID.</p>
<p><b>--url=URL</b></p>
<p>Set a new URL.</p>
<p><b>--update-metadata</b></p>
<p>Update the remote's extra metadata from the OSTree repository's summary file. Only xa.title and xa.default-branch are supported at the moment.</p>
<p><b>--no-filter</b>, <b>--filter=FILE</b></p>
<p>Modify the path (or unset) for the local filter used for this remote. See <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1) for details about the filter file format.</p>
<p><b>--gpg-import=FILE</b></p>
<p>Import gpg keys from the specified keyring file as trusted for the new remote. If the file is - the keyring is read from standard input.</p>
<p><b>--signature-lookaside=URL</b></p>
<p>Specify an URL to be used to look up signatures for this remote (OCI remotes only).</p>
<p><b>--authenticator-name=NAME</b></p>
<p>Specify the authenticator to use for the remote.</p>
<p><b>--authenticator-option=KEY=VALUE</b></p>
<p>Specify an authenticator option for the remote.</p>
<p><b>--authenticator-install</b></p>
<p>Enable auto-installation of authenticator.</p>
<p><b>--no-authenticator-install</b></p>
<p>Disable auto-installation of authenticator.</p>
<p><b>--follow-redirect</b></p>
<p>Follow xa.redirect-url defined in the summary file.</p>
<p><b>--no-follow-redirect</b></p>
<p>Do not follow xa.redirect-url defined in the summary file.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user remote-modify --no-gpg-verify test-repo</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-delete/">flatpak-remote-delete</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></b>(1)</p>

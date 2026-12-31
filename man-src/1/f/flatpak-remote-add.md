---

title: "flatpak-remote-add(1)"
name: "flatpak-remote-add"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-add/"
description: "flatpak-remote-add – Add a remote repository"
---

<p>flatpak-remote-add – Add a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remote-add [OPTION...] NAME LOCATION</code></pre><h2>DESCRIPTION</h2>
<p>Adds a remote repository to the flatpak repository configuration. NAME is the name for the new remote, and LOCATION is a url or pathname. The LOCATION is either a flatpak repository, or a .flatpakrepo file which describes a repository. In the former case you may also have to specify extra options, such as the gpg key for the repo.</p>
<p>Unless overridden with the <b>--user</b> or <b>--installation</b> options, this command changes the default system-wide installation.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--from</b></p>
<p>Assume the URI is a .flatpakrepo file rather than the repository itself. This is enabled by default if the extension is .flatpakrepo, so generally you don't need this option.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Modify the per-user configuration.</p>
<p><b>--system</b></p>
<p>Modify the default system-wide configuration.</p>
<p><b>--installation=NAME</b></p>
<p>Modify a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--no-gpg-verify</b></p>
<p>Disable GPG verification for the added remote.</p>
<p><b>--prio=PRIO</b></p>
<p>Set the priority for the remote. Default is 1, higher is more prioritized. This is mainly used for graphical installation tools. It is also used when searching for a remote to provide an app's runtime. The app's origin is checked before other remotes with the same priority.</p>
<p><b>--subset=SUBSET</b></p>
<p>Limit the refs available from the remote to those that are part of the named subset.</p>
<p><b>--no-enumerate</b></p>
<p>Mark the remote as not enumerated. This means the remote will not be used to list applications, for instance in graphical installation tools.</p>
<p><b>--no-use-for-deps</b></p>
<p>Mark the remote as not to be used for automatic runtime dependency resolution.</p>
<p><b>--if-not-exists</b></p>
<p>Do nothing if the provided remote already exists.</p>
<p><b>--disable</b></p>
<p>Disable the added remote.</p>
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
<p><b>--filter=PATH</b></p>
<p>Add a local filter to the remote. A filter file is a list of lines, each file starting with &quot;allow&quot; or &quot;deny&quot;, and then a glob for the ref to allow or disallow. The globs specify a partial ref (i.e. you can leave out trailing parts which will then match everything), but otherwise only &quot;*&quot; is special, matching anything in that part of the ref.</p><p>By default all refs are allowed, but if a ref matches a deny rule it is disallowed unless it specifically matches an allow rule. This means you can use this to implement both allowlisting and blocklisting.</p>
<p>Here is an example filter file:</p>
 <pre># This is an allowlist style filter as it denies all first
deny *
allow runtime/org.freedesktop.*
allow org.some.app/arm
allow org.signal.Signal/*/stable
allow org.signal.Signal.*/*/stable</pre>  <p><b>--gpg-import=FILE</b></p>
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
<p><b>--no-follow-redirect</b></p>
<p>Do not follow xa.redirect-url defined in the summary file.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak remote-add gnome https://sdk.gnome.org/gnome.flatpakrepo</b></p>
<p><b>$ flatpak --user remote-add --no-gpg-verify test-repo https://people.gnome.org/~alexl/gnome-sdk/repo/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-delete/">flatpak-remote-delete</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></b>(1), <b>flatpakrepo</b>(5)</p>

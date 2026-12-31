---
title: "flatpak-remote(5)"
name: "flatpak-remote"
section: "5"
letter: "f"
url: "/docs/linux/man/5-flatpak-remote/"
description: "flatpak-remote – Configuration for a remote"
---

<p>flatpak-remote – Configuration for a remote</p> <h2>DESCRIPTION</h2>
<p>Flatpak stores information about configured remotes for an installation location in $installation/repo/config. For example, the remotes for the default system-wide installation are in $prefix/var/lib/flatpak/repo/config, and the remotes for the per-user installation are in $HOME/.local/share/flatpak/repo/config.</p>
<p>Normally, it is not necessary to edit remote config files directly, the <b>flatpak remote-modify</b> command should be used to change properties of remotes.</p>
<p>System-wide remotes can be statically preconfigured by dropping <b>flatpakrepo</b>(5) files into /usr/share/flatpak/remotes.d/ and /etc/flatpak/remotes.d/. Ifa file with the same name exists in both, the file under /etc will take precedence.</p> <h2>FILE FORMAT</h2>
<p>The remote config file format is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[remote ...]</h3>
<p>All the configuration for the the remote with name NAME is contained in the [remote &quot;NAME&quot;] group.</p>
<p>The following keys are recognized by OSTree, among others:</p>
<p><b>url</b> (string)</p>
<p>The url for the remote. An URL of the form oci+https:// or oci+http:// is a Flatpak extension that indicates that the remote is not an ostree repository, but is rather an URL to an index of OCI images that are stored within a container image registry.</p><p>For OCI remotes, client and CA certificates are read from /etc/containers/certs.d and ~/.config/containers/certs.d as documented in <b><a href="/docs/linux/man/5-containers-certs-d/">containers-certs.d</a></b>(5).</p> <p><b>gpg-verify</b> (boolean)</p>
<p>Whether to use GPG verification for content from this remote.</p>
<p><b>gpg-verify-summary</b> (boolean)</p>
<p>Whether to use GPG verification for the summary of this remote.</p><p>This is ignored if <b>collection-id</b> is set, as refs are verified in commit metadata in that case. Enabling <b>gpg-verify-summary</b> would break peer to peer distribution of refs.</p> <p><b>collection-id</b> (string)</p>
<p>The globally unique identifier for the upstream collection repository, to allow mirrors to be grouped.</p>
<p>All flatpak-specific keys have a xa. prefix:</p>
<p><b>xa.disable</b> (boolean)</p>
<p>Whether the remote is disabled. Defaults to false.</p>
<p><b>xa.prio</b> (integer)</p>
<p>The priority for the remote. This is used when listing remotes, and when searching them for the runtime needed by an app. The remote providing the app is searched for its runtime before others with equal priority. Defaults to 1.</p>
<p><b>xa.noenumerate</b> (boolean)</p>
<p>Whether this remote should be ignored when presenting available apps/runtimes, or when searching for a runtime dependency. Defaults to false.</p>
<p><b>xa.nodeps</b> (boolean)</p>
<p>Whether this remote should be excluded when searching for dependencies. Defaults to false.</p>
<p><b>xa.title</b> (string)</p>
<p>An optional title to use when presenting this remote in a UI.</p>
<p><b>xa.title-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.title</b> has been explicitly set.</p>
<p><b>xa.comment</b> (string)</p>
<p>An optional single-line comment to use when presenting this remote in a UI.</p>
<p><b>xa.comment-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.comment</b> has been explicitly set.</p>
<p><b>xa.description</b> (string)</p>
<p>An optional full-paragraph of text to use when presenting this remote in a UI.</p>
<p><b>xa.description-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.description</b> has been explicitly set.</p>
<p><b>xa.homepage</b> (string)</p>
<p>An optional URL that points to a website for this repository to use when presenting this remote in a UI.</p>
<p><b>xa.homepage-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.homepage</b> has been explicitly set.</p>
<p><b>xa.icon</b> (string)</p>
<p>An optional URL that points to an icon for this repository to use when presenting this remote in a UI.</p>
<p><b>xa.icon-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.icon</b> has been explicitly set.</p>
<p><b>xa.default-branch</b> (string)</p>
<p>The default branch to use when installing from this remote.</p>
<p><b>xa.default-branch-is-set</b> (boolean)</p>
<p>This key is set to true if <b>xa.default-branch</b> has been explicitly set.</p>
<p><b>xa.main-ref</b> (string)</p>
<p>The main reference served by this remote. This is used for origin remotes of applications installed via a flatpakref file.</p>
<p><b>xa.signature-lookaside</b> (string)</p>
<p>URL to load signatures from (OCI remotes only), using the <b>containers/image separate storage mechanism.</b>[1]</p> <h2>EXAMPLES</h2> <pre>[remote &quot;gnome-nightly-apps&quot;]
gpg-verify=true
gpg-verify-summary=true
url=https://sdk.gnome.org/nightly/repo-apps/
xa.title=GNOME Applications</pre>  <pre>[remote &quot;flathub&quot;]
gpg-verify=true
gpg-verify-summary=false
collection-id=org.flathub.Stable
url=https://dl.flathub.org/repo/
xa.title=Flathub</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>containers/image separate storage mechanism.</dd>
</dl>
<p>https://github.com/containers/image/blob/main/docs/signature-protocols.md</p>

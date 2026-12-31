---
title: "flatpak-flatpakrepo(5)"
name: "flatpak-flatpakrepo"
section: "5"
letter: "f"
url: "/docs/linux/man/5-flatpak-flatpakrepo/"
description: "flatpakrepo – Reference to a remote"
---

<p>flatpakrepo – Reference to a remote</p> <h2>DESCRIPTION</h2>
<p>Flatpak uses flatpakrepo files to share information about remotes. The flatpakrepo file contains enough information to add the remote. Use the <b>flatpak remote-add --from</b> command to do so.</p>
<p>flatpakrepo files may also contain additional information that is useful when displaying a remote to the user, e.g. in an app store.</p>
<p>The filename extension commonly used for flatpakrepo files is .flatpakrepo.</p>
<p>flatpakrepo files can also be placed in /usr/share/flatpak/remotes.d/ and /etc/flatpak/remotes.d/ to statically preconfigure system-wide remotes. Such files must use the .flatpakrepo extension. If a file with the same name exists in both, the file under /etc will take precedence.</p> <h2>FILE FORMAT</h2>
<p>The flatpakrepo file is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[Flatpak Repo]</h3>
<p>All the information is contained in the [Flatpak Repo] group.</p>
<p>The following keys can be present in this group:</p>
<p><b>Version</b> (uint64)</p>
<p>The version of the file format, must be 1 if present.</p>
<p><b>Url</b> (string)</p>
<p>The url for the remote. This key is mandatory.</p>
<p><b>GPGKey</b> (string)</p>
<p>The base64-encoded gpg key for the remote.</p>
<p><b>DefaultBranch</b> (string)</p>
<p>The default branch to use for this remote.</p>
<p><b>Subset</b> (string)</p>
<p>Limit the remote to the named subset of refs.</p>
<p><b>Title</b> (string)</p>
<p>The title of the remote. This should be a user-friendly name that can be displayed e.g. in an app store.</p>
<p><b>Comment</b> (string)</p>
<p>A short summary of the remote, for display e.g. in an app store.</p>
<p><b>Description</b> (string)</p>
<p>A longer description of the remote, for display e.g. in an app store.</p>
<p><b>Icon</b> (string)</p>
<p>The url for an icon that can be used to represent the remote.</p>
<p><b>Homepage</b> (string)</p>
<p>The url of a webpage describing the remote.</p>
<p><b>Filter</b> (string)</p>
<p>The path of a local file to use to filter remote refs. See <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1) for details on the format of the file.</p><p>Note: This field is treated a bit special by flatpak remote-add. If you install a remote with --if-not-exists then and the remote is already configured, then the filter field of the remote configuration will be update anyway. And, if the filter field is *not* specified then any existing filters are cleared. The goal here is to allow a pre-configured filtered remote to be replaced with the regular one if you add the normal upstream (unfiltered) flatpakrepo file.</p> <p><b>DeploySideloadCollectionID</b> (string)</p>
<p>The collection ID of the remote, if it has one. This uniquely identifies the collection of apps in the remote, to allow peer to peer redistribution (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)). It is recommended to use this key over DeployCollectionID or CollectionID because only newer clients (Flatpak 1.12.8 or later) pay attention to it (and older clients don't handle collection IDs properly).</p>
<p><b>DeployCollectionID</b> (string)</p>
<p>This is deprecated but still supported for backwards compatibility. Use DeploySideloadCollectionID instead.</p>
<p><b>CollectionID</b> (string)</p>
<p>This is deprecated but still supported for backwards compatibility. Use DeploySideloadCollectionID instead.</p> <h2>EXAMPLE</h2> <pre>[Flatpak Repo]
Title=gedit
Url=http://sdk.gnome.org/repo-apps/
GPGKey=mQENBFUUCGcBCAC/K9WeV4xCaKr3NKRqPXeY5mpaXAJyasLqCtrDx92WUgbu0voWrhohNAKpqizod2dvzc/XTxm3rHyIxmNfdhz1gaGhynU75Qw4aJVcly2eghTIl++gfDtOvrOZo/VuAq30f32dMIgHQdRwEpgCwz7WyjpqZYltPAEcCNL4MTChAfiHJeeiQ5ibystNBW8W6Ymf7sO4m4g5+/aOxI54oCOzD9TwBAe+yXcJJWtc2rAhMCjtyPJzxd0ZVXqIzCe1xRvJ6Rq7YCiMbiM2DQFWXKnmYQbj4TGNMnwNdAajCdrcBWEMSbzq7EzuThIJRd8Ky4BkEe1St6tuqwFaMZz+F9eXABEBAAG0KEdub21lIFNESyAzLjE2IDxnbm9tZS1vcy1saXN0QGdub21lLm9yZz6JATgEEwECACIFAlUUCGcCGwMGCwkIBwMCBhUIAgkKCwQWAgMBAh4BAheAAAoJEArkz6VV0VKBa5cH/0vXa31YgEjNk78gGFXqnQxdD1WYA87OYxDi189l4lA802EFTF4wCBuZyDOqdd5BhS3Ab0cR778DmZXRUP2gwe+1zTJypU2JMnDpkwJ4NK1VP6/tE4SAPrznBtmb76BKaWBqUfZ9Wq1zg3ugvqkZB/Exq+usypIOwQVp1KL58TrjBRda0HvRctzkNhr0qYAtkfLFe0GvksBp4vBm8uGwAx7fw/HbhIjQ9pekTwvB+5GwDPO/tSip/1bQfCS+XJB8Ffa04HYPLGedalnWBrwhYY+G/kn5Zh9L/AC8xeLwTJTHM212rBjPa9CWs9C6a57MSaeGIEHLC1hEyiJJ15w8jmY=
DeployCollectionID=org.gnome.Apps</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1), <b>flatpakref</b>(5)</p>

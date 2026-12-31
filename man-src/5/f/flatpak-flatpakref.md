---
title: "flatpak-flatpakref(5)"
name: "flatpak-flatpakref"
section: "5"
letter: "f"
url: "/docs/linux/man/5-flatpak-flatpakref/"
description: "flatpakref – Reference to a remote for an application or runtime"
---

<p>flatpakref – Reference to a remote for an application or runtime</p> <h2>DESCRIPTION</h2>
<p>Flatpak uses flatpakref files to share information about a remote for a single application. The flatpakref file contains enough information to add the remote and install the application. Use the <b>flatpak install --from</b> command to do so.</p>
<p>flatpakref files may also contain additional information that is useful when displaying the application to the user, e.g. in an app store.</p>
<p>The filename extension commonly used for flatpakref files is .flatpakref.</p>
<p>A flatpakref file can also refer to a remote for a runtime.</p> <h2>FILE FORMAT</h2>
<p>The flatpakref file is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[Flatpak Ref]</h3>
<p>All the information is contained in the [Flatpak Ref] group.</p>
<p>The following keys can be present in this group:</p>
<p><b>Version</b> (uint64)</p>
<p>The version of the file format, must be 1 if present.</p>
<p><b>Name</b> (string)</p>
<p>The fully qualified name of the runtime or application. This key is mandatory.</p>
<p><b>Url</b> (string)</p>
<p>The url for the remote. This key is mandatory.</p>
<p><b>Branch</b> (string)</p>
<p>The name of the branch from which to install the application or runtime. If this key is not specified, the &quot;master&quot; branch is used.</p>
<p><b>Title</b> (string)</p>
<p>The title of the application or runtime. This should be a user-friendly name that can be displayed e.g. in an app store.</p>
<p><b>Comment</b> (string)</p>
<p>A short summary of the application or runtime, for display e.g. in an app store.</p>
<p><b>Description</b> (string)</p>
<p>A longer description of the application or runtime, for display e.g. in an app store.</p>
<p><b>Icon</b> (string)</p>
<p>The url for an icon that can be used to represent the application or runtime.</p>
<p><b>Homepage</b> (string)</p>
<p>The url of a webpage describing the application or runtime.</p>
<p><b>DeploySideloadCollectionID</b> (string)</p>
<p>The collection ID of the remote, if it has one. This uniquely identifies the collection of apps in the remote, to allow peer to peer redistribution (see <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)). It is recommended to use this key over DeployCollectionID or CollectionID because only newer clients (Flatpak 1.12.8 or later) pay attention to it (and older clients don't handle collection IDs properly).</p>
<p><b>DeployCollectionID</b> (string)</p>
<p>This is deprecated but still supported for backwards compatibility. Use DeploySideloadCollectionID instead.</p>
<p><b>CollectionID</b> (string)</p>
<p>This is deprecated but still supported for backwards compatibility. Use DeploySideloadCollectionID instead.</p>
<p><b>IsRuntime</b> (boolean)</p>
<p>Whether this file refers to a runtime. If this key is not specified, the file is assumed to refer to an application.</p>
<p><b>GPGKey</b> (string)</p>
<p>The base64-encoded gpg key for the remote.</p>
<p><b>SignatureLookaside</b> (string)</p>
<p>URL to use to look up signatures (OCI remotes only)</p>
<p><b>RuntimeRepo</b> (string)</p>
<p>The url for a .flatpakrepo file for the remote where the runtime can be found. Note that if the runtime is available in the remote providing the app, that remote may be used instead but the one specified by this option will still be added.</p>
<p><b>SuggestRemoteName</b> (string)</p>
<p>A suggested name for the remote.</p> <h2>EXAMPLE</h2> <pre>[Flatpak Ref]
Title=gedit
Name=org.gnome.gedit
Branch=stable
Url=http://sdk.gnome.org/repo-apps/
IsRuntime=false
GPGKey=mQENBFUUCGcBCAC/K9WeV4xCaKr3NKRqPXeY5mpaXAJyasLqCtrDx92WUgbu0voWrhohNAKpqizod2dvzc/XTxm3rHyIxmNfdhz1gaGhynU75Qw4aJVcly2eghTIl++gfDtOvrOZo/VuAq30f32dMIgHQdRwEpgCwz7WyjpqZYltPAEcCNL4MTChAfiHJeeiQ5ibystNBW8W6Ymf7sO4m4g5+/aOxI54oCOzD9TwBAe+yXcJJWtc2rAhMCjtyPJzxd0ZVXqIzCe1xRvJ6Rq7YCiMbiM2DQFWXKnmYQbj4TGNMnwNdAajCdrcBWEMSbzq7EzuThIJRd8Ky4BkEe1St6tuqwFaMZz+F9eXABEBAAG0KEdub21lIFNESyAzLjE2IDxnbm9tZS1vcy1saXN0QGdub21lLm9yZz6JATgEEwECACIFAlUUCGcCGwMGCwkIBwMCBhUIAgkKCwQWAgMBAh4BAheAAAoJEArkz6VV0VKBa5cH/0vXa31YgEjNk78gGFXqnQxdD1WYA87OYxDi189l4lA802EFTF4wCBuZyDOqdd5BhS3Ab0cR778DmZXRUP2gwe+1zTJypU2JMnDpkwJ4NK1VP6/tE4SAPrznBtmb76BKaWBqUfZ9Wq1zg3ugvqkZB/Exq+usypIOwQVp1KL58TrjBRda0HvRctzkNhr0qYAtkfLFe0GvksBp4vBm8uGwAx7fw/HbhIjQ9pekTwvB+5GwDPO/tSip/1bQfCS+XJB8Ffa04HYPLGedalnWBrwhYY+G/kn5Zh9L/AC8xeLwTJTHM212rBjPa9CWs9C6a57MSaeGIEHLC1hEyiJJ15w8jmY=
DeployCollectionID=org.gnome.Apps</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-install/">flatpak-install</a></b>(1) <b>flatpakrepo</b>(5),</p>

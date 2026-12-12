---

title: "flatpak-build-update-repo(1)"
name: "flatpak-build-update-repo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-update-repo/"
description: "flatpak-build-update-repo – Create a repository from a build directory"
---

<p> flatpak-build-update-repo &#8211; Create a repository from a build directory </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak build-update-repo</code> [OPTION&#8230;] LOCATION</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Updates repository metadata for the repository at LOCATION. This command generates an OSTree summary file that lists the contents of the repository. The summary is used by flatpak remote-ls and other commands to display the contents of remote repositories. </dd>
<p> After this command, LOCATION can be used as the repository location for flatpak remote-add, either by exporting it over http, or directly with a file: url.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--redirect-url=URL</code></p>
<dl>
<dd> Redirect this repo to a new URL.</dd></dl>
<p> <code>--title=TITLE</code></p>
<dl>
<dd> A title for the repository, e.g. for display in a UI. The title is stored in the repository summary.</dd></dl>
<p> <code>--comment=COMMENT</code></p>
<dl>
<dd> A single-line comment for the remote, e.g. for display in a UI. The comment is stored in the repository summary.</dd></dl>
<p> <code>--description=DESCRIPTION</code></p>
<dl>
<dd> A full-paragraph description for the remote, e.g. for display in a UI. The description is stored in the repository summary.</dd></dl>
<p> <code>--homepage=URL</code></p>
<dl>
<dd> URL for a website for the remote, e.g. for display in a UI. The url is stored in the repository summary.</dd></dl>
<p> <code>--icon=URL</code></p>
<dl>
<dd> URL for an icon for the remote, e.g. for display in a UI. The url is stored in the repository summary.</dd></dl>
<p> <code>--default-branch=BRANCH</code></p>
<dl>
<dd> A default branch for the repository, mainly for use in a UI.</dd></dl>
<p> <code>--gpg-import=FILE</code></p>
<dl>
<dd> Import a new default GPG public key from the given file.</dd></dl>
<p> <code>--collection-id=COLLECTION-ID</code></p>
<dl>
<dd> The globally unique identifier of the remote repository, to allow mirrors to be grouped. This must be set to a globally unique reverse DNS string if the repository is to be made publicly available. If a collection ID is already set on an existing repository, this will update it. If not specified, the existing collection ID will be left unchanged.</dd></dl>
<p> <code>--deploy-collection-id</code></p>
<dl>
<dd> Deploy the collection ID (set using <code>--collection-id</code>) in the static remote configuration for all clients. This is irrevocable once published in a repository. Use it to decide when to roll out a collection ID to users of an existing repository. If constructing a new repository which has a collection ID, you should typically always pass this option.</dd></dl>
<p> <code>--gpg-sign=KEYID</code></p>
<dl>
<dd> Sign the commit with this GPG key. This option can be used multiple times.</dd></dl>
<p> <code>--gpg-homedir=PATH</code></p>
<dl>
<dd> GPG Homedir to use when looking for keyrings</dd></dl>
<p> <code>--generate-static-deltas</code></p>
<dl>
<dd> Generate static deltas for all references. This generates from-empty and delta static files that allow for faster download.</dd></dl>
<p> <code>--static-delta-jobs=NUM-JOBS</code></p>
<dl>
<dd> Limit the number of parallel jobs creating static deltas. The default is the number of cpus.</dd></dl>
<p> <code>--static-delta-ignore-ref=PATTERN</code></p>
<dl>
<dd> Don&#8217;t generate deltas for runtime or application id matching this pattern. For instance, &#8211;static-delta-ignore-ref=*.Sources means there will not be any deltas for source refs.</dd></dl>
<p> <code>--prune</code></p>
<dl>
<dd> Remove unreferenced objects in repo.</dd></dl>
<p> <code>--prune-depth</code></p>
<dl>
<dd> Only keep at most this number of old versions for any particular ref. Default is -1 which means infinite.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code>ostree</code>(1), <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-ls/">flatpak-remote-ls</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></code>(1) </p>

---

title: "flatpak-build-update-repo(1)"
name: "flatpak-build-update-repo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-update-repo/"
description: "flatpak-build-update-repo – Create a repository from a build directory"
---

<p>flatpak-build-update-repo – Create a repository from a build directory</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-update-repo [OPTION...] LOCATION</code></pre><h2>DESCRIPTION</h2>
<p>Updates repository metadata for the repository at LOCATION. This command generates an OSTree summary file that lists the contents of the repository. The summary is used by flatpak remote-ls and other commands to display the contents of remote repositories.</p>
<p>After this command, LOCATION can be used as the repository location for flatpak remote-add, either by exporting it over http, or directly with a file: url.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--redirect-url=URL</b></p>
<p>Redirect this repo to a new URL.</p>
<p><b>--title=TITLE</b></p>
<p>A title for the repository, e.g. for display in a UI. The title is stored in the repository summary.</p>
<p><b>--comment=COMMENT</b></p>
<p>A single-line comment for the remote, e.g. for display in a UI. The comment is stored in the repository summary.</p>
<p><b>--description=DESCRIPTION</b></p>
<p>A full-paragraph description for the remote, e.g. for display in a UI. The description is stored in the repository summary.</p>
<p><b>--homepage=URL</b></p>
<p>URL for a website for the remote, e.g. for display in a UI. The url is stored in the repository summary.</p>
<p><b>--icon=URL</b></p>
<p>URL for an icon for the remote, e.g. for display in a UI. The url is stored in the repository summary.</p>
<p><b>--default-branch=BRANCH</b></p>
<p>A default branch for the repository, mainly for use in a UI.</p>
<p><b>--gpg-import=FILE</b></p>
<p>Import a new default GPG public key from the given file.</p>
<p><b>--collection-id=COLLECTION-ID</b></p>
<p>The globally unique identifier of the remote repository, to allow mirrors to be grouped. This must be set to a globally unique reverse DNS string if the repository is to be made publicly available. If a collection ID is already set on an existing repository, this will update it. If not specified, the existing collection ID will be left unchanged.</p>
<p><b>--deploy-collection-id</b></p>
<p>Deploy the collection ID (set using <b>--collection-id</b>) in the static remote configuration for all clients. This is irrevocable once published in a repository. Use it to decide when to roll out a collection ID to users of an existing repository. If constructing a new repository which has a collection ID, you should typically always pass this option.</p>
<p><b>--deploy-sideload-collection-id</b></p>
<p>This is similar to --deploy-collection-id, but it only applies the deploy to clients newer than flatpak 1.7 which supports the new form of sideloads.</p>
<p><b>--gpg-sign=KEYID</b></p>
<p>Sign the commit with this GPG key. This option can be used multiple times.</p>
<p><b>--gpg-homedir=PATH</b></p>
<p>GPG Homedir to use when looking for keyrings</p>
<p><b>--generate-static-deltas</b></p>
<p>Generate static deltas for all references. This generates from-empty and delta static files that allow for faster download.</p>
<p><b>--static-delta-jobs=NUM-JOBS</b></p>
<p>Limit the number of parallel jobs creating static deltas. The default is the number of cpus.</p>
<p><b>--static-delta-ignore-ref=PATTERN</b></p>
<p>Don't generate deltas for runtime or application id matching this pattern. For instance, --static-delta-ignore-ref=*.Sources means there will not be any deltas for source refs.</p>
<p><b>--prune</b></p>
<p>Remove unreferenced objects in repo.</p>
<p><b>--prune-depth</b></p>
<p>Only keep at most this number of old versions for any particular ref. Default is -1 which means infinite.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-ls/">flatpak-remote-ls</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></b>(1)</p>

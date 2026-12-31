---

title: "reposync(1)"
name: "reposync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reposync/"
description: "reposync – redirecting to DNF reposync Plugin"
---

<p>reposync – redirecting to DNF reposync Plugin</p>
<p>Synchronize packages of a remote DNF repository to a local directory.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf reposync [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>reposync</i> makes local copies of remote repositories. Packages that are already present in the local directory are not downloaded again.</p> <h2>OPTIONS</h2>
<p>All general DNF options are accepted. Namely, the <b>--repoid</b> option can be used to specify the repositories to synchronize. See <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>-a &lt;architecture&gt;, --arch=&lt;architecture&gt;</b></b></dt> 
<dd>Download only packages of given architectures (default is all architectures). Can be used multiple times.</dd> 
<dt><b><b>--delete</b></b></dt> 
<dd>Delete local packages no longer present in repository.</dd> 
<dt><b><b>--download-metadata</b></b></dt> 
<dd>Download all repository metadata. Downloaded copy is instantly usable as a repository, no need to run createrepo_c on it. When the option is used with <i>–newest-only</i>, only latest packages will be downloaded, but metadata will still contain older packages. It might be useful to update metadata using <i>createrepo_c –update</i> to remove the packages with missing RPM files from metadata. Otherwise, DNF ends with an error due to the missing files whenever it tries to download older packages.</dd> 
<dt><b><b>-g, --gpgcheck</b></b></dt> 
<dd>Remove packages that fail GPG signature checking after downloading. Exit code is <b>1</b> if at least one package was removed. Note that for repositories with <b>gpgcheck=0</b> set in their configuration the GPG signature is not checked even with this option used.</dd> 
<dt><b><b>-m, --downloadcomps</b></b></dt> 
<dd>Also download and uncompress comps.xml. Consider using <b>--download-metadata</b> option which will download all available repository metadata.</dd> 
<dt><b><b>--metadata-path</b></b></dt> 
<dd>Root path under which the downloaded metadata are stored. It defaults to <b>--download-path</b> value if not given.</dd> 
<dt><b><b>-n, --newest-only</b></b></dt> 
<dd>Download only newest packages per-repo.</dd> 
<dt><b><b>--norepopath</b></b></dt> 
<dd>Don’t add the reponame to the download path. Can only be used when syncing a single repository (default is to add the reponame).</dd> 
<dt><b><b>-p &lt;download-path&gt;, --download-path=&lt;download-path&gt;</b></b></dt> 
<dd>Root path under which the downloaded repositories are stored, relative to the current working directory. Defaults to the current working directory. Every downloaded repository has a subdirectory named after its ID under this path.</dd> 
<dt><b><b>--safe-write-path</b></b></dt> 
<dd>Specify the filesystem path prefix under which the reposync is allowed to write. If not specified it defaults to download path of the repository. Useful for repositories that use relative locations of packages out of repository directory (e.g. “../packages_store/foo.rpm”). Use with care, any file under the <b>safe-write-path</b> can be overwritten. Can be only used when syncing a single repository.</dd> 
<dt><b><b>--remote-time</b></b></dt> 
<dd>Try to set the timestamps of the downloaded files to those on the remote side.</dd> 
<dt><b><b>--source</b></b></dt> 
<dd>Download only source packages.</dd> 
<dt><b><b>-u, --urls</b></b></dt> 
<dd>Just print urls of what would be downloaded, don’t download.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf reposync --repoid=the_repo</b></b></dt> 
<dd>Synchronize all packages from the repository with id “the_repo”. The synchronized copy is saved in “the_repo” subdirectory of the current working directory.</dd> 
<dt><b><b>dnf reposync -p /my/repos/path --repoid=the_repo</b></b></dt> 
<dd>Synchronize all packages from the repository with id “the_repo”. In this case files are saved in “/my/repos/path/the_repo” directory.</dd> 
<dt><b><b>dnf reposync --repoid=the_repo --download-metadata</b></b></dt> 
<dd>Synchronize all packages and metadata from “the_repo” repository.</dd>
</dl><p>Repository synchronized with <b>--download-metadata</b> option can be directly used in DNF for example by using <b>--repofrompath</b> option:</p>
<p><b>dnf --repofrompath=syncedrepo,the_repo --repoid=syncedrepo list --available</b></p> <h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b>, DNF Command Reference</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>

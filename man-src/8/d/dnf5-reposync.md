---
title: "dnf5-reposync(8)"
name: "dnf5-reposync"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-reposync/"
description: "dnf5-reposync – Reposync Command"
---

<p>dnf5-reposync – Reposync Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 [GLOBAL OPTIONS] reposync [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>reposync</b> command creates local copies of remote repositories. It avoids re-downloading packages that are already present in the local directory.</p>
<p>By default, <b>reposync</b> synchronizes all enabled repositories. However, you can customize the set of repositories to be synchronized using standard DNF5 options such as <b>--repo</b>, <b>--enable-repo</b>, or <b>--disable-repo</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--arch=&lt;architecture&gt;, -a &lt;architecture&gt;</b></b></dt> 
<dd>Download only packages for the specified architecture. This option can be specified multiple times. The default behavior is to download packages for all architectures.</dd> 
<dt><b><b>--delete</b></b></dt> 
<dd>Remove local packages that are no longer present in the remote repository.</dd> 
<dt><b><b>--destdir=&lt;path&gt;</b></b></dt> 
<dd>Specifies the root path where downloaded repositories are stored, relative to the current working directory. Defaults to the current working directory. Each downloaded repository will have a subdirectory named after its ID within this path.</dd> 
<dt><b><b>--download-metadata</b></b></dt> 
<dd>Download all repository metadata. The downloaded copy is instantly usable as a repository without the need to run <b>createrepo_c</b>. When used with <b>--newest-only</b>, only the latest package versions are downloaded. However, the metadata will still reference also older packages. To avoid issues caused by missing RPM files, consider updating the metadata using <b>createrepo_c --update</b>. Otherwise, DNF will encounter errors when attempting to install older packages.</dd> 
<dt><b><b>--gpgcheck, -g</b></b></dt> 
<dd>Remove packages that fail OpenPGP signature verification after downloading. The command exits with a code of <b>1</b> if at least one package is removed. <p>Note: For repositories configured with <b>gpgcheck=0</b>, OpenPGP signatures are not checked, even when this option is used.</p> </dd> 
<dt><b><b>--metadata-path=&lt;path&gt;</b></b></dt> 
<dd>Specifies the root path where downloaded metadata files are stored. If not specified, it defaults to the value of <b>--destdir</b>.</dd> 
<dt><b><b>--min-buildtime &lt;YYYY-MM-DD&gt;</b></b></dt> 
<dd>Download only packages with buildtime newer or equal to <b>YYYY-MM-DD 00:00:00 UTC</b>. Note that this option may result in partially synchronized repositories and the missing packages can cause dependency issues.</dd> 
<dt><b><b>--newest-only, -n</b></b></dt> 
<dd>Download only the latest package versions from each repository.</dd> 
<dt><b><b>--norepopath</b></b></dt> 
<dd>Prevents the repository id from being added to the download path. This option can only be used when syncing a single repository. (The default behavior adds the repository id to the path.)</dd> 
<dt><b><b>--remote-time</b></b></dt> 
<dd>Attempts to set the timestamps of local downloaded files to match those on the remote side.</dd> 
<dt><b><b>--safe-write-path=&lt;path&gt;</b></b></dt> 
<dd>Defines the filesystem path prefix where reposync is allowed to write files. If not specified, it defaults to the repository's download path. This option is useful for repositories that use relative locations of packages leading outside of the repository directory (e.g., <b>../packages_store/foo.rpm</b>). <p>Caution: Any file under the <b>safe-write-path</b> can be overwritten. This option can only be used when syncing a single repository.</p> </dd> 
<dt><b><b>--srpm</b></b></dt> 
<dd>Downloads source packages. Equivalent to using <b>--arch=src</b>.</dd> 
<dt><b><b>--urls, -u</b></b></dt> 
<dd>Prints the URLs of the files that would be downloaded without actually downloading them.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf reposync --repoid=the_repo</b></b></dt> 
<dd>Synchronize all packages from the repository with id <b>the_repo</b>. The synchronized copy is saved in <b>the_repo</b> subdirectory of the current working directory.</dd> 
<dt><b><b>dnf reposync --destdir=/my/repos/path --repoid=the_repo</b></b></dt> 
<dd>Synchronize all packages from the repository with id <b>the_repo</b>. In this case files are saved in <b>/my/repos/path/the_repo</b> directory.</dd> 
<dt><b><b>dnf reposync --repoid=the_repo --download-metadata</b></b></dt> 
<dd>Synchronize all packages and metadata from <b>the_repo</b> repository. <p>Repository synchronized with <b>--download-metadata</b> option can be directly used with DNF for example by using <b>--repofrompath</b> option:</p> <p><b>dnf --repofrompath=syncedrepo,the_repo --repoid=syncedrepo list --available</b></p> </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>

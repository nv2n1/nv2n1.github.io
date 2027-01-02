---
title: "git-ubuntu-import(1)"
name: "git-ubuntu-import"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-ubuntu-import/"
description: "git-ubuntu-import – Import Launchpad publishing history to Git"
---

<p>git-ubuntu-import – Import Launchpad publishing history to Git</p> <h2>SYNOPSIS</h2>
<pre><code>git ubuntu import [-o | --lp-owner &lt;owner&gt;] [-l | --lp-user &lt;user&gt;] [--dl-cache &lt;dl_cache&gt;] [--no-fetch] [--push] [--no-clean] [-d | --directory &lt;directory&gt;] [--active-series-only] [--skip-applied] [--skip-orig] [--reimport] [--allow-applied-failures] &lt;package&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Import a source package's publication history from Launchpad into a local <b><a href="/docs/linux/man/1-git/">git</a></b>(1) repository and push it to a remote repository.</p>
<p>The importer algorithm roughly looks like:</p>
<p>Fetch the <b>owner</b> repository for <b>&lt;package&gt;</b>.</p><p>For &lt;distribution&gt; in &quot;Debian&quot;, &quot;Ubuntu&quot;:</p> <p>For each &lt;publish&gt; in &lt;distribution&gt; since the most recent patches-unapplied import in the local repository:</p> <p>Import the orig tarballs for &lt;publish&gt; using &quot;gbp import-orig --pristine-tar&quot;, unless they have already been imported and the imported tarballs are identical.</p>
<p>Find a &lt;changelog parent&gt;: the most recent changelog entry with a corresponding patches-unapplied import.</p>
<p>Find an &lt;upload parent&gt;: an upload-tag in the repository for the same version as &lt;publish&gt; with git-tree-identical contents as &lt;publish&gt;.</p>
<p>Commit the git tree corresponding to a patches-unapplied extraction of &lt;publish&gt; using &lt;changelog parent&gt; and &lt;upload parent&gt; as parents.</p>
<p>If this is the first patches-unapplied import of a given version, create a tag in refs/tags/import/ pointing to the new commit.</p>
<p>Update the patches-applied &lt;distribution&gt;/&lt;publish's series&gt;/&lt;publish's pocket&gt; branch to the new commit.</p> 
<p>For &lt;distribution&gt; in &quot;Debian&quot;, &quot;Ubuntu&quot;:</p><p>For each &lt;publish&gt; in &lt;distribution&gt; since the most recent patches-applied import in the local repository:</p> <p>Find a &lt;changelog parent&gt;: the most recent changelog entry with a corresponding patches-applied import.</p>
<p>Find an &lt;unapplied parent&gt;: the corresponding patches-unapplied import of &lt;publish&gt;'s version.</p>
<p>Commit each git tree corresponding to the application of the next quilt patch in &lt;publish&gt; using &lt;changelog parent&gt; and &lt;unapplied parent&gt; as parents. As each quilt patch is applied, the &lt;unapplied parent&gt; becomes the result of the immediately prior patch's application.</p>
<p>If this is the first patches-applied import of a given version, create a tag in refs/tags/applied/ pointing to the commit corresponding to the application of the final quilt patch.</p>
<p>Update the patches-applied &lt;distribution&gt;/&lt;publish&gt;'s series/&lt;publish&gt;'s pocket branch to the new commit.</p> <h2>OPTIONS</h2>
<p>-o &lt;owner&gt;, --lp-owner &lt;owner&gt;</p>
<p>The Launchpad owner of the remote repository to fetch the current repository from and push the resulting import to.</p>
<p>-l &lt;user&gt;, --lp-user &lt;user&gt;</p>
<p>The Launchpad user to authenticate as for push URLs as well as the default personal remote to create. If not specified, this value is obtained from &quot;git config --global gitubuntu.lpuser&quot;. If that config value is not set, a prompt is shown to obtain the value.</p>
<p>--dl-cache &lt;dl_cache&gt;</p>
<p>The path to use for caching downloads from Launchpad. By default, downloads are cached inside the repository's GIT_DIR.</p>
<p>--no-fetch</p>
<p>Do not fetch the <b>&lt;owner&gt;</b>'s repository before importing.</p>
<p>--push</p>
<p>Confirm that you want to push the resulting import to the &lt;<b>&lt;owner&gt;</b>'s repository after importing. This is not the default since for local purposes operating outside the importer service this is not usually wanted.</p>
<p>--no-clean</p>
<p>Do not delete local directory used for the import upon completion.</p>
<p>-d &lt;directory&gt;, --directory &lt;directory&gt;</p>
<p>The local directory to perform the import in. Implies --no-clean. If not specified, use a temporary directory.</p>
<p>--active-series-only</p>
<p>Rather than importing all publications from Launchpad, only consider those for the currently active series. This can be useful to just get a quick view of the current state in the archive, as a full import can take a very long time.</p>
<p>--skip-applied</p>
<p>Only perform the patches-unapplied portion of the algorithm in <b>DESCRIPTION</b>. This can be useful to just get a quick view of the current state in the archive, as a full import can take a very long time.</p>
<p>--skip-orig</p>
<p>Do not attempt to import the orig tarballs. This can be useful to just get a quick view of the current state in the archive, as a full import can take a very long time. This option can be useful for <b>git-ubuntu</b>(1) developers when debugging issues with &quot;gbp&quot; or &quot;pristine-tar&quot;.</p>
<p>--reimport</p>
<p>Reimport the given source package from scratch. The reimport will still incorporate upload tags as currently present in the remote repository. This option is only intended for <b>git-ubuntu</b>(1) developers and is used when the SHA1s of commits must change due to an implementation change in <i>git ubuntu-import</i>. A typical reimport of a repository (for safety) will look like:</p>
<p>git ubuntu import --reimport --no-clean &lt;package&gt;</p><p>This will leave a local directory with the resulting reimport. The local directory should be examined for the reimport's success; in particular, that upload tags are reincorporated in the new history.</p>
<p>git ubuntu import --reimport --no-fetch --directory &lt;tempdir from prior command&gt;</p>
<p>This will use the local directory, which is current as of the prior reimport, ensure it is still current (in case new publishes have occurred) and forcibly <b>git-push</b> the resulting repository to <b>&lt;owner&gt;</b>'s remote repository.</p> <p>--allow-applied-failures</p>
<p>Do not treat a patch application as a hard failure when importing the patches-applied history. As <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1)'s (or other tool's) behavior has evolved over time, it is possible that the version used by <b>git ubuntu import</b> is not able to reproduce the patch application of a historical publication. By default, such a failure will stop the historical import for the patches-applied branch, to allow a <b>git ubuntu</b> developer to investigate. After investigation, this flag can be used to indicate the importer is allowed to ignore such a failure.</p>
<p>&lt;package&gt;</p>
<p>The name of the source package to import.</p> <h2>EXIT STATUS</h2>
<p><i>git ubuntu import</i> exits with status 0 if the import completes successfully. <i>git ubuntu import</i> exits with nonzero exit status on errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/git-ubuntu">https://bugs.launchpad.net/git-ubuntu</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1)</p> <h2>GIT-UBUNTU</h2>
<p>Part of the <b>git-ubuntu</b>(1) suite</p>

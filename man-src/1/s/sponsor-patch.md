---
title: "sponsor-patch(1)"
name: "sponsor-patch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sponsor-patch/"
description: "sponsor-patch – Prepare, test-build, and sponsor an upload."
---

<p>sponsor-patch – Prepare, test-build, and sponsor an upload.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sponsor-patch [options] bug
sponsor-patch -h</code></pre><h2>DESCRIPTION</h2>
<p><b>sponsor-patch</b> downloads the patch or Bazaar branch linked to an Ubuntu bug, applies it, generates a review diff, (optionally) test builds it, runs <b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1) and, after review and confirmation, can upload it.</p>
<p><b>sponsor-patch</b> can be used for sponsoring patches, syncs and merges from Debian, SRUs, and creating debdiffs from patches. If <i>bug</i> has multiple patches or branches linked, it will prompt the user to select one. The same applies to bug tasks. If the attached patch is not a debdiff, <b><a href="/docs/linux/man/1-edit-patch/">edit-patch</a></b>(1) is used to apply it.</p>
<p>Some obvious checks are performed, in particular:</p>
<dl> 
<dt>1.</dt> 
<dd><b>update-maintainer</b>(1) is run on the source package to ensure that the <b>Maintainer</b> field meets the Ubuntu policy.</dd> 
<dt>2.</dt> 
<dd>The version number must be greater than the current version in the archive. The <b>changes</b> file is also correctly generated to list all changes since the current version in the archive.</dd> 
<dt>3.</dt> 
<dd>The changelog must automatically close the sponsorship bug.</dd> 
<dt>4.</dt> 
<dd>The changelog target must be valid.</dd> 
<dt>5.</dt> 
<dd>The changelog timestamp is touched.  </dd>
</dl>
<p>Should any checks (or the build) fail, the user has an option to edit the patched source and try building it again.</p>
<p>Unless a working directory is specified, the sources and patches will be downloaded into a temporary directory in <b>/tmp</b>, which is removed once the script finishes running. The output of the build tool will be placed in <i>workdir</i>/<b>buildresult/</b>.</p>

<p>One of <b>--upload</b>, <b>--workdir</b>, or <b>--sponsor</b> must be specified.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--build</b></dt> 
<dd>Build the package with the specified builder. Note for <b>pbuilder</b>(8) and <b>cowbuilder</b>(8) users: This assumes the common configuration, where the <b>ARCH</b> and <b>DIST</b> environment is read by <b>pbuilderrc</b>(5) to select the correct base image.</dd> 
<dt><b>-B <i>BUILDER</i>, <b>--builder</b>=<i>BUILDER</i></b></dt> 
<dd>Use the specify builder to build the package. Supported are <b>cowbuilder</b>(8), <b>cowbuilder-dist</b>(1), <b>pbuilder</b>(8), <b>pbuilder-dist</b>(1), and <b>sbuild</b>(1). The default is <b>pbuilder</b>(8).</dd> 
<dt><b>-e</b>, <b>--edit</b></dt> 
<dd>Launch a sub-shell to allow editing of the patched source before building.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-k <i>KEY</i>, <b>--key</b>=<i>KEY</i></b></dt> 
<dd>Specify a key ID for signing the upload.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd> 
<dt><b>-s</b>, <b>--sponsor</b></dt> 
<dd>Shortcut for sponsored uploads. Equivalent to <b>-b -u ubuntu</b>.</dd> 
<dt><b>-u <i>DEST</i>, <b>--upload</b>=<i>DEST</i></b></dt> 
<dd>Upload to <i>DEST</i> with <b>dput</b>(1) (after confirmation).</dd> 
<dt><b>-U</b>, <b>--update</b></dt> 
<dd>Update the build environment before attempting to build.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print more information.</dd> 
<dt><b>-w <i>DIR</i>, <b>--workdir</b>=<i>DIR</i></b></dt> 
<dd>Use the specified working directory, creating it if necessary. If <i>WORKDIR</i> is not specified, a temporary directory is created, which is deleted before <i>sponsor-patch</i> exits.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>All of the <b>CONFIGURATION VARIABLES</b> below are also supported as environment variables. Variables in the environment take precedence to those in configuration files.</p>
 <h2>CONFIGURATION VARIABLES</h2>
<p>The following variables can be set in the environment or in <b>ubuntu-dev-tools</b>(5) configuration files. In each case, the script-specific variable takes precedence over the package-wide variable.</p>
<dl> 
<dt><b>SPONSOR_PATCH_BUILDER</b>, <b>UBUNTUTOOLS_BUILDER</b></dt> 
<dd>The default value for <b>--builder</b>.</dd> 
<dt><b>SPONSOR_PATCH_LPINSTANCE</b>, <b>UBUNTUTOOLS_LPINSTANCE</b></dt> 
<dd>The default value for <b>--lpinstance</b>.</dd> 
<dt><b>SPONSOR_PATCH_UPDATE_BUILDER</b>, <b>UBUNTUTOOLS_UPDATE_BUILDER</b></dt> 
<dd>The default value for <b>--update</b>.</dd> 
<dt><b>SPONSOR_PATCH_WORKDIR</b>, <b>UBUNTUTOOLS_WORKDIR</b></dt> 
<dd>The default value for <b>--workdir</b>.</dd> 
<dt><b>SPONSOR_PATCH_KEYID</b>, <b>UBUNTUTOOLS_KEYID</b></dt> 
<dd>The default value for <b>--key</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Test-building and sponsoring an upload of bug <b>1234</b>:</p>
<dl> 
 
<dd> <pre><b>sponsor-patch -s 1234</b></pre>  </dd>
</dl>
<p>Performing a test build of bug <b>1234</b> in your PPA:</p>
<dl> 
 
<dd> <pre><b>sponsor-patch -u ppa:<i>user</i>/<i>ppa</i><b> 1234</b></b></pre>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bzr/">bzr</a></b>(1), <b><a href="/docs/linux/man/1-debchange/">debchange</a></b>(1), <b><a href="/docs/linux/man/1-debdiff/">debdiff</a></b>(1), <b>dput</b>(1), <b><a href="/docs/linux/man/1-edit-patch/">edit-patch</a></b>(1), <b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), <b>cowbuilder</b>(8), <b>cowbuilder-dist</b>(1), <b>pbuilder</b>(8), <b>pbuilder-dist</b>(1), <b>sbuild</b>(1), <b>ubuntu-dev-tools</b>(5), <b>update-maintainer</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>sponsor-patch</b> was written by Benjamin Drung &lt;bdrung@ubuntu.com&gt;, and this manual page was written by Stefano Rivera &lt;stefanor@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the ISC License.</p>

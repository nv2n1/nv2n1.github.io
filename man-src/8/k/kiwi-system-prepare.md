---
title: "kiwi::system::prepare(8)"
name: "kiwi-system-prepare"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-system-prepare/"
description: "kiwi::system::prepare – Prepare image root system"
---

<p>kiwi::system::prepare – Prepare image root system</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng system prepare -h | --help
kiwi-ng system prepare --description=&lt;directory&gt; --root=&lt;directory&gt;
    [--allow-existing-root]
    [--clear-cache]
    [--ignore-repos]
    [--ignore-repos-used-for-build]
    [--set-repo=&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;]
    [--set-repo-credentials=&lt;user:pass_or_filename&gt;]
    [--add-repo=&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;...]
    [--add-repo-credentials=&lt;user:pass_or_filename&gt;...]
    [--add-package=&lt;name&gt;...]
    [--add-bootstrap-package=&lt;name&gt;...]
    [--ca-cert=&lt;cert-file&gt;...]
    [--ca-target-distribution=&lt;suse,redhat,debian,archlinux&gt;]
    [--delete-package=&lt;name&gt;...]
    [--set-container-derived-from=&lt;uri&gt;]
    [--set-container-tag=&lt;name&gt;]
    [--add-container-label=&lt;label&gt;...]
    [--set-type-attr=&lt;attribute=value&gt;...]
    [--set-release-version=&lt;version&gt;]
    [--signing-key=&lt;key-file&gt;...]
kiwi-ng system prepare help</code></pre><h2>DESCRIPTION</h2>
<p>Create a new image root directory. The prepare step sets up a new image root directory from the specified XML description. The specified directory acts as the root directory of the new image root system. You can enter the system as root via chroot using the following command:</p> 
<pre>$ chroot &lt;directory&gt; bash
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>--add-bootstrap-package<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specify a package to install as part of the early KIWI NG bootstrap phase. The option can be specified multiple times.</dd> 
<dt><b>--add-container-label<b>=</b></b><i><b>&lt;name=value&gt;</b></i></dt> 
<dd>Add a container label to the container configuration metadata. It overwrites the label with the provided key-value pair if it was already defined in the XML description.</dd> 
<dt><b>--add-package<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specify a package to add (install). The option can be specified multiple times.</dd> 
<dt><b>--add-repo<b>=</b></b><i><b>&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;</b></i></dt> 
<dd>Adds a new repository to the existing repository setup in the XML description. This option can be specified multiple times. For details about the supported option values, see the <b>--set-repo</b> information below.</dd> 
<dt><b>--add-repo-credentials<b>=</b></b><i><b>&lt;user:pass_or_filename&gt;</b></i></dt> 
<dd>For <b>uri://user:pass@location</b>-type repositories, set the user and password connected with an add-repo specification. If the provided value is a filename in the filesystem, the first line of the file is used as credentials.</dd> 
<dt><b>--allow-existing-root</b></dt> 
<dd>Allows you to re-use an existing image root directory.</dd> 
<dt><b>--clear-cache</b></dt> 
<dd>Deletes the repository cache for each of the used repositories before installing any package. This is useful if an image build validates the signature of the package from the original repository source for any build. Some package managers unconditionally trust the contents of the cache, which works for cache data dedicated to one build. In the case of KIWI NG, the cache is shared between multiple image builds on the host for performance reasons.</dd> 
<dt><b>--ca-cert<b>=</b></b><i><b>&lt;cert-file&gt;</b></i></dt> 
<dd>Adds a cert file to the directory storing additional local CA certificates. The import will occur immediately after the bootstrap process, where the required CA update tooling is expected to be installed. This option is useful for situations where certificates are not packaged, or the certificates are required during the build process, e.g., due to proxy servers in the build environment that need certificates in chroot. The option can be specified multiple times.</dd> 
<dt><b>--ca-target-distribution<b>=</b></b><i><b>&lt;suse|redhat|debian|archlinux&gt;</b></i></dt> 
<dd>Specifies the target distribution for the import of certificates via the <b>--ca-cert</b> option(s) and/or the provided <b>&lt;certificates&gt;</b> from the image description. The selected distribution is used in KIWI to map the distribution-specific CA storage path and update tool for the import process.</dd> 
<dt><b>--delete-package<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Specify a package to delete. The option can be specified multiple times.</dd> 
<dt><b>--description<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The path to the KIWI NG XML description. The directory must contain at least a <b>config.xml</b> or <b>*.kiwi</b> XML description.</dd> 
<dt><b>--ignore-repos</b></dt> 
<dd>Ignores all repository configurations in the XML description. This option is normally used in combination with the <b>--add-repo</b> option. Otherwise, an image build operation results in an error.</dd> 
<dt><b>--ignore-repos-used-for-build</b></dt> 
<dd>Works the same way as <b>--ignore-repos</b>, but the repository configurations that have the <b>imageonly</b> attribute set to <b>true</b> are not ignored.</dd> 
<dt><b>--root<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The path to the new root system.</dd> 
<dt><b>--set-repo<b>=</b></b><i><b>&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;</b></i></dt> 
<dd>Overwrites the first repository entry in the XML description with the provided information:</dd>
</dl> <ul> <li><b>source</b> <p>Source URL pointing to a package repository that must be in a format supported by the selected package manager. See the URI_TYPES section for details about the supported source locators.</p> </li> <li><b>type</b> <p>Repository type: <b>rpm-md</b>, <b>apt-deb</b>.</p> </li> <li><b>alias</b> <p>An alias name for the repository. If not specified, KIWI NG generates an alias name based on a hex representation of uuid4. While the hex is used to uniquely identify the repository, it is not descriptive. We recommend using a descriptive and unique alias name.</p> </li> <li><b>priority</b> <p>A number indicating the repository priority. How the value is evaluated depends on the selected package manager. Refer to the package manager documentation for details about the supported priority ranges and their meaning.</p> </li> <li><b>imageinclude</b> <p>Set to either <b>true</b> or <b>false</b> to specify if the repository is part of the system image repository setup or not.</p> </li> <li><b>package_gpgcheck</b> <p>Set to either <b>true</b> or <b>false</b> to specify if the repository must validate the package signatures.</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>{signing_keys}</b></dd>
</dl>
<p>A list of signing_keys enclosed in curly brackets and delimited by a semicolon. The reference to a signing key must be provided in the URI format.</p>
<ul> <li><b>components</b> <p>A component list for Debian-based repos as a space-delimited string.</p> </li> <li><b>distribution</b> <p>The main distribution name for Debian-based repos.</p> </li> <li><b>repo_gpgcheck</b> <p>Set to either <b>true</b> or <b>false</b> to specify if the repository must validate the repository signature.</p> </li> <li><b>repo_sourcetype</b> <p>Specifies the source type of the repository path. Supported values are <b>baseurl</b>, <b>metalink</b>, or <b>mirrorlist</b>. With <b>baseurl</b>, the source path is interpreted as a simple URI. If <b>metalink</b> is set, the source path is resolved as a metalink URI, and if <b>mirrorlist</b> is set, the source path is resolved as a mirrorlist file. If not specified, <b>baseurl</b> is the default.</p> </li>
</ul>
<dl> 
<dt><b>--set-repo-credentials<b>=</b></b><i><b>&lt;user:pass_or_filename&gt;</b></i></dt> 
<dd>For <b>uri://user:pass@location</b>-type repositories, sets the user and password connected to the set-repo specification. If the provided value is a filename in the filesystem, the first line of that file is used as credentials.</dd> 
<dt><b>--set-container-derived-from<b>=</b></b><i><b>&lt;uri&gt;</b></i></dt> 
<dd>Overwrites the source location of the base container for the selected image type. The setting is only effective if the configured image type is set up with an initial derived_from reference.</dd> 
<dt><b>--set-container-tag<b>=</b></b><i><b>&lt;name&gt;</b></i></dt> 
<dd>Overwrites the container tag in the container configuration. The setting applies only if the container configuration provides an initial tag value.</dd> 
<dt><b>--set-type-attr<b>=</b></b><i><b>&lt;attribute=value&gt;</b></i></dt> 
<dd>Overwrites/sets the attribute with the provided value in the selected build type section. Example: <b>--set-type-attr volid=some</b>.</dd> 
<dt><b>--set-release-version<b>=</b></b><i><b>&lt;version&gt;</b></i></dt> 
<dd>Overwrites/sets the release-version element in the selected build type preferences section.</dd> 
<dt><b>--signing-key<b>=</b></b><i><b>&lt;key-file&gt;</b></i></dt> 
<dd>Sets the key file to be trusted and imported into the package manager database before performing any operation. This is useful if an image build validates repository and package signatures during build time. This option can be specified multiple times.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>

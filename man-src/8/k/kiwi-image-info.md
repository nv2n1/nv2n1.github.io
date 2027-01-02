---
title: "kiwi::image::info(8)"
name: "kiwi-image-info"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-image-info/"
description: "kiwi::image::info – Provide detailed information about an image description"
---

<p>kiwi::image::info – Provide detailed information about an image description</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng image info -h | --help
kiwi-ng image info --description=&lt;directory&gt;
    [--resolve-package-list]
    [--list-profiles]
    [--print-kiwi-env]
    [--ignore-repos]
    [--add-repo=&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;...]
    [--add-repo-credentials=&lt;user:pass_or_filename&gt;...]
    [--print-xml|--print-yaml|--print-toml]
kiwi-ng image info help</code></pre><h2>DESCRIPTION</h2>
<p>Provides information about the specified image description. If no specific info option is provided, the command lists basic information about the image. This information is also available in the image XML description file. Specifying an extension option like <b>resolve-package-list</b> makes a dependency resolver run through the list of packages, providing more detailed information about the image description.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--add-repo<b>=</b></b><i><b>&lt;source,type,alias,priority,imageinclude,package_gpgcheck,{signing_keys},components,distribution,repo_gpgcheck,repo_sourcetype&gt;</b></i></dt> 
<dd>Adds a new repository to the existing repository setup in the XML description. This option can be specified multiple times.</dd>
</dl> <ul> <li><b>source</b> <p>Source URL pointing to a package repository that must be in a format supported by the selected package manager. See the URI_TYPES section for details about the supported source locators.</p> </li> <li><b>type</b> <p>Repository type: <b>rpm-md</b>, <b>apt-deb</b>.</p> </li> <li><b>alias</b> <p>An alias name for the repository. If not specified, KIWI NG generates an alias name as a result of a hex representation from uuid4. While the hex is used to uniquely identify the repository, it is not descriptive. We recommend using descriptive aliases.</p> </li> <li><b>priority</b> <p>A number indicating the repository priority. How the value is evaluated depends on the selected package manager. Refer to the package manager documentation for details about the supported priority ranges and their meaning.</p> </li> <li><b>imageinclude</b> <p>Set to either <b>true</b> or <b>false</b> to indicate if the repository is part of the system image repository setup or not.</p> </li> <li><b>package_gpgcheck</b> <p>Set to either <b>true</b> or <b>false</b> to indicate if the repository should validate the package signatures.</p> </li> <li><b>{signing_keys}</b> <p>A list of <b>signing_keys</b> enclosed in curly brackets and delimited by a semicolon. The reference to a signing key must be provided in the URI format.</p> </li> <li><b>components</b> <p>A component list for Debian-based repos as a space-delimited string.</p> </li> <li><b>distribution</b> <p>The main distribution name for Debian-based repos.</p> </li> <li><b>repo_gpgcheck</b> <p>Set to either <b>true</b> or <b>false</b> to indicate if the repository should validate the repository signature.</p> </li> <li><b>repo_sourcetype</b> <p>Specifies the source type of the repository path. Supported values are <b>baseurl</b>, <b>metalink</b>, or <b>mirrorlist</b>. With <b>baseurl</b>, the source path is interpreted as a simple URI. If <b>metalink</b> is set, the source path is resolved as a metalink URI, and if <b>mirrorlist</b> is set, the source path is resolved as a mirrorlist file. If not specified, <b>baseurl</b> is the default.</p> </li>
</ul>
<dl> 
<dt><b>--add-repo-credentials<b>=</b></b><i><b>&lt;user:pass_or_filename&gt;</b></i></dt> 
<dd>For <b>uri://user:pass@location</b> repositories, set the user and password associated with an add-repo specification. If the provided value describes a filename in the filesystem, the first line of that file is used as credentials.</dd> 
<dt><b>--description<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>The description must be a directory containing a kiwi XML description and optional metadata files.</dd> 
<dt><b>--ignore-repos</b></dt> 
<dd>Ignores all repository configurations from the XML description. This option is usually used together with the <b>--add-repo</b> option. Otherwise, there are no repositories available for processing the requested image information, which could lead to an error.</dd> 
<dt><b>--list-profiles</b></dt> 
<dd>Lists profiles available for the selected/default type. <p>NOTE: If the image description is designed in a way that there is no default build type configured and/or the main build type is also profiled, it's required to provide this information to kiwi to list further profiles for this type. For example: kiwi-ng --profile top_level_entry_profile image info ...</p> </dd> 
<dt><b>--print-kiwi-env</b></dt> 
<dd>Prints kiwi profile environment variables. The listed variables are available in the shell environment of the kiwi hook scripts. <p>NOTE: The kiwi profile environment grows during the build process. When used in early stages, e.g., in a <b>post_bootstrap.sh</b> script, it can happen that not all variables have a value. The setup of the kiwi profile environment in the image info output can therefore also only list the static configuration values that are known at the beginning of a build process.</p> </dd> 
<dt><b>--resolve-package-list</b></dt> 
<dd>Solves package dependencies and returns a list of all packages, including their attributes, for example, size, shasum, and more.</dd> 
<dt><b>--print-xml</b></dt> 
<dd>Prints the image description in the XML format. The specified image description is converted to XML and sent to the XSLT stylesheet processor. The result is then validated using the RelaxNG schema and the schematron rules. The command is normally used to convert an old image description to the latest schema.</dd> 
<dt><b>--print-yaml</b></dt> 
<dd>Behaves similarly to <b>--print-xml</b>, but after validation, the result is converted to the YAML format. The command can be used for different operations:</dd>
</dl> <ul> <li>Conversion of the specified image description from or into different formats. This requires the <b>anymarkup</b> Python module to be installed. The module is not a hard requirement and is loaded on demand. If the module is missing, requests to convert to a format other than XML will fail.</li> <li>Updates an old image description to the latest schema.</li>
</ul>
<dl> 
<dt><b>--print-toml</b></dt> 
<dd>Behaves like <b>--print-yaml</b>, but the validated result is converted into TOML. This also requires the <b>anymarkup</b> Python module.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>

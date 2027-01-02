---
title: "kas-project-config(1)"
name: "kas-project-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-project-config/"
description: "kas-project-config – kas project configuration"
---

<p>kas-project-config – kas project configuration</p>  <h2>PROJECT CONFIGURATION</h2>
<p>Currently, JSON and YAML 1.1 are supported as the base file formats. Since YAML is arguably easier to read, this documentation focuses on the YAML format.</p> 
<pre># Every file needs to contain a header, that provides kas with information
# about the context of this file.
header:
  # The `version` entry in the header describes for which configuration
  # format version this file was created for. It is used by kas to figure
  # out if it is compatible with this file. The version is an integer that
  # is increased on every format change.
  version: x
# The machine as it is written into the `local.conf` of bitbake.
machine: qemux86-64
# The distro name as it is written into the `local.conf` of bitbake.
distro: poky
repos:
  # This entry includes the repository where the config file is located
  # to the bblayers.conf:
  meta-custom:
  # Here we include a list of layers from the poky repository to the
  # bblayers.conf:
  poky:
    url: &quot;https://git.yoctoproject.org/git/poky&quot;
    commit: 89e6c98d92887913cadf06b2adb97f26cde4849b
    layers:
      meta:
      meta-poky:
      meta-yocto-bsp:
</pre>
<p>A minimal input file consists out of the <b>header</b>, <b>machine</b>, <b>distro</b>, and <b>repos</b>.</p>
<p>Additionally, you can add <b>bblayers_conf_header</b> and <b>local_conf_header</b> which are strings that are added to the head of the respective files (<b>bblayers.conf</b> or <b>local.conf</b>):</p> 
<pre>bblayers_conf_header:
  meta-custom: |
    POKY_BBLAYERS_CONF_VERSION = &quot;2&quot;
    BBPATH = &quot;${TOPDIR}&quot;
    BBFILES ?= &quot;&quot;
local_conf_header:
  meta-custom: |
    PATCHRESOLVE = &quot;noop&quot;
    CONF_VERSION = &quot;1&quot;
    IMAGE_FSTYPES = &quot;tar&quot;
</pre>
<p><b>meta-custom</b> in these examples should be a unique name for this configuration entries.</p>
<p>We recommend that this unique name is the <b>same</b> as the name of the containing repository/layer to ease cross-project referencing.</p>
<p>In given examples we assume that your configuration file is part of a <b>meta-custom</b> repository/layer. This way it is possible to overwrite or append entries in files that include this configuration by naming an entry the same (overwriting) or using an unused name (appending).</p>
<p><b>Note:</b></p> <p>kas internally uses <b>PyYAML</b> to parse YAML documents, inheriting its limitations. Notably, <b>PyYAML</b> only supports YAML 1.1 and does not correctly handle non-string keys in mappings. To avoid this issue, we recommend quoting keys of other types, such as octal numbers (<b>0001</b>), integers (<b>42</b>), booleans (<b>false</b>) and special values (<b>no</b>).</p><h3>Including in-tree configuration files</h3>
<p>It's currently possible to include kas configuration files from the same repository/layer like this:</p> 
<pre>header:
  version: x
  includes:
    - base.yml
    - bsp.yml
    - product.yml
</pre>
<p>If the configuration file is inside a repository, then path is relative to the repositories base directory. If the configuration file is not in a repository, then the path is relative to the parent directory of the file.</p> <h3>Including configuration files from other repos</h3>
<p>It's also possible to include configuration files from other repos like this:</p> 
<pre>header:
  version: x
  includes:
    - repo: poky
      file: kas-poky.yml
    - repo: meta-bsp-collection
      file: hw1/kas-hw-bsp1.yml
    - repo: meta-custom
      file: products/product.yml
repos:
  meta-custom:
  meta-bsp-collection:
    url: &quot;https://www.example.com/git/meta-bsp-collection&quot;
    commit: 3f786850e387550fdab836ed7e6dc881de23001b
    layers:
      # Additional to the layers that are added from this repository
      # in the hw1/kas-hw-bsp1.yml, we add here an additional bsp
      # meta layer:
      meta-custom-bsp:
  poky:
    url: &quot;https://git.yoctoproject.org/git/poky&quot;
    commit: 89e6c98d92887913cadf06b2adb97f26cde4849b
    layers:
      # If `kas-poky.yml` adds the `meta-yocto-bsp` layer and we
      # do not want it in our bblayers for this project, we can
      # overwrite it by setting:
      meta-yocto-bsp: excluded
</pre>
<p>The files are addressed relative to the git repository path and must not traverse outside of the referenced repo.</p>
<p>The include mechanism collects and merges the content from top to bottom and depth first. That means that settings in one include file are overwritten by settings in a latter include file and entries from the last include file can be overwritten by the current file.</p>
<p><b>Warning:</b></p> <p>The include mechanism does not support circular references with respect to the <b>repos</b> entries. By that, a (transitive) include file must not change the reference of the repository it is included from.</p><p>While merging, all the dictionaries are merged recursively while preserving the order in which the entries are added to the dictionary. This means that <b>local_conf_header</b> entries are added to the <b>local.conf</b> file in the same order in which they are defined in the different include files. The <b>header.version</b> property is always set to the highest version number found in the config files.</p>
<p><b>Note:</b></p> <p>Internally kas iterates the repository checkout step until all referenced repositories are resolved (checked out). After each iteration, the (partial) configuration is merged and the next iteration is started. Once all repositories are available, the final configuration is build. Then, all remaining repositories are checked out.</p><h3>Including configuration files via the command line</h3>
<p>When specifying the kas configuration file on the command line, additional configurations can be included ad-hoc:</p> 
<pre>$ kas build kas-base.yml:debug-image.yml:board.yml
</pre>
<p>This is equivalent to static inclusion from some <b>kas-combined.yml</b> like this:</p> 
<pre>header:
  version: x
  includes:
    - kas-base.yml
    - debug.image.yml
    - board.yml
</pre>
<p>Command line inclusion allows one to create configurations on-demand, without the need to write a kas configuration file for each possible combination.</p>
<p>All configuration files combined via the command line either have to come from the same repository or have to live outside of any versioning control. kas will refuse any other combination in order to avoid complications and configuration flaws that can easily emerge from them.</p>
<p><b>Note:</b></p> <p>Git submodules are considered to be part of the main repository. Hence, including config files from a submodule is supported. The repository root is always the root of the main repository (if under VCS) or the directory of the first kas config file otherwise.</p><h3>Working with lockfiles</h3>
<p>kas supports the use of lockfiles to pinpoint repositories to exact commit ID (e.g. SHA-1 refs for git). A lockfile hereby only overrides the commit ID defined in a kas file. When performing the checkout operation (or any other operation that performs a checkout), kas checks if a file named <b>&lt;filename&gt;.lock.&lt;ext&gt;</b> is found next to the currently processed kas file. If this is found, kas loads this file right before processing the current one (similar to an include file).</p>
<p><b>Note:</b></p> <p>The locking logic applies to both files on the kas cmdline and include files.</p><p>The following example shows this mechanism for a file <b>kas/kas-isar.yml</b> and its corresponding lockfile <b>kas/kas-isar.lock.yml</b>.</p>
<p><b>kas/kas-isar.yml</b>:</p> 
<pre># [...]
repos:
  isar:
    url: https://github.com/ilbers/isar.git
    branch: next
</pre>
<p><b>kas/kas-isar.lock.yml</b>:</p> 
<pre>header:
  version: 14
overrides:
  repos:
    isar:
      commit: 0336610df8bb0adce76ef8c5a921c758efed9f45
</pre>
<p>The <b>lock</b> plugin provides helpers to simplify the creation and update of lockfiles. For details, see the plugins documentation: <b>kas.plugins.lock</b>.</p> <h3>Configuration reference</h3> <dl> 
<dt><b><b>header</b>: dict [required]</b></dt> 
<dd>Header of every kas configuration file. It contains information about the context of the file.</dd>
</dl> <dl> 
<dt><b><b>version</b>: integer [required]</b></dt> 
<dd>Version of the configuration file format. See the configuration format changelog for the format history and the latest available version.</dd> 
<dt><b><b>includes</b>: list [optional]</b></dt> 
<dd>List of configuration files to include (parsed depth-first). They are merged in order they are stated. So a latter one could overwrite settings from previous files. The current file can overwrite settings from every included file. An item in this list can have one of two types:</dd>
</dl> <dl> 
<dt><b>item: string</b></dt> 
<dd>Path to a kas configuration file, relative to the repository root of the current file.</dd> 
<dt><b>item: dict</b></dt> 
<dd>If files from other repositories should be included, choose this (dict) representation.</dd>
</dl> <dl> 
<dt><b><b>repo</b>: string [required]</b></dt> 
<dd>Repository <b>key</b> the configuration file is located in. The repo needs to be defined in the <b>repos</b> dictionary as <b>&lt;repo-id&gt;</b>.</dd> 
<dt><b><b>file</b>: string [required]</b></dt> 
<dd>Path to the configuration file relative to the repository.</dd>
</dl>
<dl> 
<dt><b><b>build_system</b>: string [optional]</b></dt> 
<dd>Defines the bitbake-based build system. <b>openembedded</b> and <b>oe</b> are equivalent. <b>isar</b> is deprecated, use <b>isar-privileged</b> or <b>isar-rootless</b> instead. <p><b>Default: </b><b>openembedded</b></p> <p><b>Supported values: </b><b>openembedded</b>, <b>oe</b>, <b>isar</b>, <b>isar-privileged</b>, <b>isar-rootless</b></p> <p>This value determines which init script is searched for in the configured repositories (<b>oe-init-build-env</b> or <b>isar-init-build-env</b>, respectively). <b>kas-container</b> evaluates this property in the top-level kas configuration file only (includes are not evaluated) to select the required container image and invocation mode.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Modern versions of isar support a rootless mode, whereby builds can be executed as non-privileged user. To distinguish the two modes, use <b>isar-rootless</b> or <b>isar-privileged</b>. Whether the rootless mode is supported depends on your layers.</p><dl> 
<dt><b><b>defaults</b>: dict [optional]</b></dt> 
<dd>Default values applied to all configuration nodes. This may help you to avoid repeating the same property assignment in multiple places if, for example, you wish to use the same branch for all repositories.</dd>
</dl> <dl> 
<dt><b><b>repos</b>: dict [optional]</b></dt> 
<dd>Default values for some repository properties. If a default value is set for a repository property it may still be overridden by setting the same property to a different value in a given repository.</dd>
</dl> <dl> 
<dt><b><b>branch</b>: string [optional]</b></dt> 
<dd>Default <b>branch</b> property applied to all repositories that do not override this.</dd> 
<dt><b><b>tag</b>: string [optional]</b></dt> 
<dd>Default <b>tag</b> property applied to all repositories that do not override this.</dd> 
<dt><b><b>patches</b>: dict [optional]</b></dt> 
<dd>Default patches to apply to all repositories. If a default value is set for a patch property it may still be overridden by setting the same property to a different value in a given patch.</dd>
</dl> <dl> 
<dt><b><b>repo</b>: string [optional]</b></dt> 
<dd>Sets the default <b>repo</b> property applied to all repository patches that do not override this.</dd>
</dl>
<dl> 
<dt><b><b>machine</b>: string [optional]</b></dt> 
<dd>Value of the <b>MACHINE</b> variable that is written into the <b>local.conf</b>. Can be overwritten by the <b>KAS_MACHINE</b> environment variable. <p><b>Default: </b><b>qemux86-64</b></p>  </dd> 
<dt><b><b>distro</b>: string [optional]</b></dt> 
<dd>Value of the <b>DISTRO</b> variable that is written into the <b>local.conf</b>. Can be overwritten by the <b>KAS_DISTRO</b> environment variable. <p><b>Default: </b><b>nodistro</b></p>  </dd> 
<dt><b><b>target</b>: string [optional] or list [optional]</b></dt> 
<dd>Single target or a list of targets to build by bitbake. Can be overwritten by the <b>KAS_TARGET</b> environment variable. Space is used as a delimiter if multiple targets should be specified via the environment variable. For targets prefixed with <b>multiconfig:</b> or <b>mc:</b>, corresponding entries are added to the <b>BBMULTICONFIG</b> in <b>local.conf</b>. <p><b>Default: </b><b>core-image-minimal</b></p>  </dd> 
<dt><b><b>env</b>: dict [optional]</b></dt> 
<dd>Environment variables to forward and their default values (set to nulltype to only forward if set). These variables are made available to bitbake via <b>BB_ENV_PASSTHROUGH_ADDITIONS</b> (<b>BB_ENV_EXTRAWHITE</b> in older Bitbake versions) and can be overwritten by the variables of the environment in which kas is started. Either a string or nothing (<b>null</b>) can be assigned as value. The former one serves as a default value whereas the latter one will lead to add the variable only to <b>BB_ENV_PASSTHROUGH_ADDITIONS</b> and not to the environment where kas is started. Please note, that <b>null</b> needs to be assigned as the nulltype (e.g. <b>MYVAR: null</b>), not as 'null'.</dd> 
<dt><b><b>task</b>: string [optional]</b></dt> 
<dd>Task to build by bitbake. Can be overwritten by the <b>KAS_TASK</b> environment variable. <p><b>Default: </b><b>build</b></p>  </dd> 
<dt><b><b>repos</b>: dict [optional]</b></dt> 
<dd>Definitions of all available repos and layers. The layers are appended to the <b>bblayers.conf</b> sorted by the layer priority first (descending), then repository name and then by the layer name (ascending).</dd>
</dl> <dl> 
<dt><b><b>&lt;repo-id&gt;</b>: dict [optional]</b></dt> 
<dd>Definition of a repository and the layers, that should be part of the build. If the value is <b>None</b>, the repository, where the current configuration file is located is defined as <b>&lt;repo-id&gt;</b> and added as a layer to the build. It is recommended that the <b>&lt;repo-id&gt;</b> is related to the containing repository/layer to ease cross-project referencing.</dd>
</dl> <dl> 
<dt><b><b>name</b>: string [optional]</b></dt> 
<dd>Defines under which name the repository is stored. If its missing the <b>&lt;repo-id&gt;</b> will be used.</dd> 
<dt><b><b>url</b>: string [optional]</b></dt> 
<dd>URL of the repository. If this is missing, no version control operations are performed.</dd> 
<dt><b><b>type</b>: string [optional]</b></dt> 
<dd>Type of version control repository. <p><b>Default: </b><b>git</b></p> <p><b>Supported values: </b><b>git</b>, <b>hg</b></p>  </dd> 
<dt><b><b>commit</b>: string [optional]</b></dt> 
<dd>Full-length commit ID (all-lowercase, no branch names, no symbolic refs, no tags) that should be used. If <b>url</b> was specified but no <b>commit</b>, <b>branch</b> or <b>tag</b>, the revision you get depends on the defaults of the version control system used.</dd> 
<dt><b><b>branch</b>: string or nothing (<b>null</b>) [optional]</b></dt> 
<dd>Upstream branch that should be tracked. If <b>commit</b> was specified, kas checks that the branch contains the commit. If no <b>commit</b> was specified, the head of the upstream branch is checked out. The nothing (<b>null</b>) value is used to remove a possible default value.</dd> 
<dt><b><b>tag</b>: string or nothing (<b>null</b>) [optional]</b></dt> 
<dd>Tag that should be checked out. If a <b>commit</b> was specified, kas checks that the tag points to this commit. This must not be combined with <b>branch</b>. The nothing (<b>null</b>) value is used to remove a possible default value.</dd> 
<dt><b><b>path</b>: string [optional]</b></dt> 
<dd>Path where the repository is stored. If the <b>url</b> and <b>path</b> is missing, the repository where the current configuration file is located is defined. If the <b>url</b> is missing and the path defined, this entry references the directory the path points to. If the <b>url</b> as well as the <b>path</b> is defined, the path is used to overwrite the checkout directory, that defaults to <b>kas_work_dir</b> + <b>repo.name</b>. In case of a relative path name <b>kas_work_dir</b> is prepended.</dd> 
<dt><b><b>signed</b>: boolean [optional]</b></dt> 
<dd>Whether the commit / tag must be signed. If enabled, 'allowed_signers' must be defined. If both tag and commit are specified, only the signature of the tag is checked. Git only. <p><b>Default: </b><b>False</b></p>  </dd> 
<dt><b><b>allowed_signers</b>: list [optional]</b></dt> 
<dd>List of signer-ids to verify the signature against. Must be non-empty if 'signed=true'. Git only.</dd> 
<dt><b><b>layers</b>: dict [optional]</b></dt> 
<dd>List of layers to append to the <b>bblayers.conf</b>. If this is missing or <b>None</b> or an empty dictionary, the path to the repo itself is added as a layer. Additionally, <b>.</b> is a valid value if the repo itself should be added as a layer. This allows combinations:</dd>
</dl> 
<pre>repos:
  meta-foo:
    url: https://github.com/bar/meta-foo.git
    path: layers/meta-foo
    branch: master
    layers:
      .:
      contrib:
</pre>
<p>This adds both <b>layers/meta-foo</b> and <b>layers/meta-foo/contrib</b> from the <b>meta-foo</b> repository to <b>bblayers.conf</b>.</p> <dl> 
<dt><b><b>&lt;layer-path&gt;</b>: enum | dict [optional]</b></dt> 
<dd>Adds the layer with <b>&lt;layer-path&gt;</b> that is relative to the repository root directory, to the <b>bblayers.conf</b> if the value of this entry is not <b>disabled</b>. This way it is possible to overwrite the inclusion of a layer in later loaded configuration files. To re-enable it, set it to nothing (<b>null</b>).</dd>
</dl> <dl> 
<dt><b><b>prio</b>: integer [optional]</b></dt> 
<dd>Include order priority, higher means earlier. The include priority is global, hence it is applied across all repositories. <p><b>Default: </b><b>0</b></p> <p><b>Range: </b><b>[-99, 99]</b></p>  </dd>
</dl>
<dl> 
<dt><b><b>patches</b>: dict [optional]</b></dt> 
<dd>Patches to apply to the repository.</dd>
</dl> <dl> 
<dt><b><b>&lt;patches-id&gt;</b>: dict [optional]</b></dt> 
<dd>One entry in patches with its specific and unique id. All available patch entries are applied in the order of their sorted <b>&lt;patches-id&gt;</b>.</dd>
</dl> <dl> 
<dt><b><b>repo</b>: string [required]</b></dt> 
<dd>The identifier of the repo where the path of this entry is relative to.</dd> 
<dt><b><b>path</b>: string [required]</b></dt> 
<dd>The path to one patch file or a quilt formatted patchset directory.</dd>
</dl>
<dl> 
<dt><b><b>overrides</b>: dict [optional]</b></dt> 
<dd>Overrides for specific configuration nodes. By that, only items that already exist are overridden. Note that the lock plugin uses overrides to manage pinning of commits. Manually added overrides can interfere with lock file generated by the plugin.</dd>
</dl> <dl> 
<dt><b><b>repos</b>: dict [optional]</b></dt> 
<dd>Maps to the top-level <b>repos</b> entry.</dd>
</dl> <dl> 
<dt><b><b>&lt;repo-id&gt;</b>: dict [optional]</b></dt> 
<dd>Maps to the <b>&lt;repo-id&gt;</b> entry.</dd>
</dl> <dl> 
<dt><b><b>branch</b>: string [optional]</b></dt> 
<dd>Branch in which to find the overridden commit. Can be Null.</dd> 
<dt><b><b>commit</b>: string [optional]</b></dt> 
<dd>Pinned commit ID which overrides the <b>commit</b> of the corresponding repo. Can be Null.</dd> 
<dt><b><b>url</b>: string [optional]</b></dt> 
<dd>Alternative URL for the corresponding repo.</dd>
</dl>
<dl> 
<dt><b><b>bblayers_conf_header</b>: dict [optional]</b></dt> 
<dd>Header to prepend to the <b>bblayers.conf</b> before any layers are included.</dd>
</dl> <dl> 
<dt><b><b>&lt;bblayers-conf-id&gt;</b>: string [optional]</b></dt> 
<dd>A string that is added to the <b>bblayers.conf</b>. The entry id (<b>&lt;bblayers-conf-id&gt;</b>) should be unique if lines should be added and can be the same from another included file, if this entry should be overwritten. The lines are added to <b>bblayers.conf</b> in alphabetic order of <b>&lt;bblayers-conf-id&gt;</b> to ensure deterministic generation of config files.</dd>
</dl>
<dl> 
<dt><b><b>local_conf_header</b>: dict [optional]</b></dt> 
<dd>Header to prepend to the <b>local.conf</b>.</dd>
</dl> <dl> 
<dt><b><b>&lt;local-conf-id&gt;</b>: string [optional]</b></dt> 
<dd>A string that is added to the <b>local.conf</b>. It operates in the same way as the <b>bblayers_conf_header</b> entry.</dd>
</dl>
<dl> 
<dt><b><b>menu_configuration</b>: dict [optional]</b></dt> 
<dd>Menu configuration, auto-generated by menu plugin. Each variable corresponds to a Kconfig configuration variable and can be of the types string, boolean or integer. The content of this key is typically maintained by the <b>kas menu</b> plugin in a <b>.config.yaml</b> file.</dd> 
<dt><b><b>artifacts</b>: dict [optional]</b></dt> 
<dd>Artifacts which are expected to be present after executing the build (id / path pairs). Each key-value pair describes an identifier and a path relative to the kas build dir, whereby the path can contain wildcards like <b>*</b>. Unix-style globbing is applied to all paths. In case no artifact is found, the build is considered successful, if not stated otherwise by the used plugin and mode of operation. <p><b>Note:</b></p> </dd>
</dl> <p>There are no further semantics attached to the identifiers (yet). Both the author and the consumer of the artifacts node need to agree on the semantics.</p><p>Example:</p> 
<pre>artifacts:
  disk-image: path/to/image.*.img
  firmware: path/to/firmware.bin
  swu: path/to/update.swu
</pre>
<dl> 
<dt><b><b>signers</b>: dict [optional]</b></dt> 
<dd>Specification of the repository signature verification. <p>This dict contains the public keys or certificates that are used to verify the authenticity of the repositories. In case of GPG keys, these are made available to the build environment as well by pointing the <b>GNUPGHOME</b> environment variable to the local keystore. A single signer configuration must not be split across multiple config files.</p> </dd>
</dl> <dl> 
<dt><b><b>&lt;signer_id&gt;</b>: dict [optional]</b></dt> 
<dd>Pairs of name and location of a public key or certificate. The name is used to reference the entry in the repository configuration. For each signer, a unique identifier is required. The <b>&lt;signer_id&gt;</b> is used to reference the entry in the <b>allowed_signers</b> entries.</dd>
</dl> <dl> 
<dt><b><b>type</b>: enum [optional]</b></dt> 
<dd>Type of the cryptographic material. <p><b>Default: </b><b>gpg</b></p> <p><b>Supported values: </b><b>gpg</b>, <b>ssh</b></p>  </dd> 
<dt><b><b>repo</b>: string [optional]</b></dt> 
<dd>Repo &lt;repo-id&gt; which provides the public key or certificate file.</dd> 
<dt><b><b>path</b>: string [optional]</b></dt> 
<dd>Path to the public key or certificate file, relative to the repo. Must be used together with 'repo'.</dd> 
<dt><b><b>fingerprint</b>: string [optional]</b></dt> 
<dd>Fingerprint of the key or certificate (gpg: long-form, 40 hex digits, ssh: SHA256:...). If not provided, it is read from the file. <p><b>GPG key fingerprint</b>: The fingerprint can be obtained by running <b>gpg --list-keys --with-fingerprint --keyid-format=long &lt;KEYID&gt;</b>. The needed string is the 40-character fingerprint without spaces.</p> <p><b>SSH key fingerprint</b>: The fingerprint can be obtained by running <b>ssh-keygen -lf key.pub | awk '{print $2}'</b>.</p> </dd> 
<dt><b><b>gpg_keyserver</b>: string [optional]</b></dt> 
<dd>GnuPG keyserver to use for key retrieval (if no local path is provided). The 'fingerprint' must be provided. GPG only.</dd>
</dl>
<dl> 
<dt><b><b>_source_dir</b>: string [optional]</b></dt> 
<dd>Path to the top repo at time of invoking the plugin (auto-generated by the menu plugin). It must not be set manually and might only be defined in the top-level <b>.config.yaml</b> file.</dd> 
<dt><b><b>_source_dir_host</b>: string [optional]</b></dt> 
<dd>Source directory of the config file on the host (auto-generated by kas menu plugin, when using kas-container). It provides the absolute path to the top repo outside of the container (on the host). This value is only evaluated by the <b>kas-container</b> script. It must not be set manually and might only be defined in the top-level <b>.config.yaml</b> file.</dd> 
<dt><b><b>buildtools</b>: dict [optional]</b></dt> 
<dd>Provides variables to define which buildtools version should be fetched and where it is (or will be) installed. Both <b>version</b> and <b>sha256sum</b> should be set. The environment variable <b>KAS_BUILDTOOLS_DIR</b> can be used to set the directory where buildtools will be installed, otherwise the default path (i.e., <b>KAS_BUILD_DIR/buildtools</b>) will be used. If such directory already has buildtools installed, kas will check the <b>Distro Version</b> line in the version file, and if it doesn't match with <b>version</b>, the directory will be cleaned and kas will download buildtools according to <b>version</b>. After the download, kas will perform integrity validation by calculating the artifact's checksum and comparing it with <b>sha256sum</b>. As for the optional variables, they are meant to be used to support cases as: mirrors, changes in the installer's file name, and fetching unofficial (i.e., custom) buildtools. Finally, the environment-setup script will run before bitbake, so the whole buildtools environment will be available. <b>wget</b> is the host tool required for this feature. More information on how to install or generate buildtools can be found at: &lt;https://docs.yoctoproject.org/dev/ref-manual/system-requirements.html#downloading-a-pre-built-buildtools-tarball&gt;</dd>
</dl> <dl> 
<dt><b><b>version</b>: string</b></dt> 
<dd>Yocto Project version, as 5.0 (or even 5.0.8) for Scarthgap.</dd> 
<dt><b><b>sha256sum</b>: string</b></dt> 
<dd>The installer's checksum, to perform integrity validation of the fetched artifact.</dd> 
<dt><b><b>base_url</b>: string [optional]</b></dt> 
<dd>Base URL to fetch downloads from. <p><b>Default: </b><b>https://downloads.yoctoproject.org/releases/yocto</b></p>  </dd> 
<dt><b><b>filename</b>: string [optional]</b></dt> 
<dd>Alternative name for the buildtools archive (.sh) to be downloaded. It will be combined with to <b>base_url</b> to form the whole download URL, if set. If not set, kas will combine the platform architecture and <b>version</b> to form the standard script filename: <b>{arch}-buildtools-extended-nativesdk-standalone-{version}.sh</b></dd>
</dl>
<p>Example:</p> 
<pre>buildtools:
  version: &quot;5.2&quot;
  sha256sum: &quot;6f69fba75c8f3142bb49558afa3ed5dd0723a3beda169b057a5238013623462d&quot;
</pre>
<p>And for unofficial (custom) sources:</p> 
<pre>buildtools:
  version: &quot;1.0.0&quot;
  sha256sum: &quot;a6f87e5865b63f2bc28c1f605bcef3d6680d46fa8c8616a388d4e8aa0b5c100e&quot;
  base_url: &quot;https://downloads.mysources.com/yocto/buildtools/&quot;
  filename: &quot;x86_64-buildtools-beta-testing-1.0.0.sh&quot;
</pre>
<h3>Buildtools archive</h3>
<p>kas expects the buildtools installer to be a shell script (i.e., as a standard Yocto SDK). Once executed, the resulting directory should contain the elements below:</p> <ul> <li><b>sysroots</b>: the native and target sysroots, containing (among libraries and headers) the build system's requirements: Git, tar, Python and make.</li> <li><b>environment-setup-*</b>: the environment setup script, sourced by kas, to setup variables such as <b>PATH</b> in such a way that it points to the directories in <b>sysroots</b>.</li> <li><b>version-*</b>: the version file. Its second line contains a string as <b>Distro Version: X.Y.Z</b>, parsed to retrieve the version number.</li>
</ul><p>The archive can contain other files, such as <b>buildinfo</b>, but they are not relevant for kas.</p> <h3>Example project configurations</h3>
<p>The following snippets show minimal but working project configurations for both OpenEmbedded and ISAR based distributions.</p> <h3>OpenEmbedded</h3>
<p><b>Poky</b></p> 
<pre>header:
  version: 19
# Optionally provide keys to verify signed repositories
signers:
  YoctoBuildandRelease:
    fingerprint: 2AFB13F28FBBB0D1B9DAF63087EB3D32FB631AD9
    gpg_keyserver: keyserver.ubuntu.com
machine: qemux86-64
distro: poky
target: zlib-native
repos:
  poky:
    url: https://git.yoctoproject.org/poky.git
    # when specifying a tag, optionally provide a commit hash
    tag: yocto-5.1.1
    commit: 7e081bd98fdc5435e850d1df79a5e0f1e30293d0
    signed: true
    allowed_signers:
      - YoctoBuildandRelease
    layers:
      meta:
      meta-poky:
</pre>
<p><b>oe-core (nodistro)</b></p> 
<pre>header:
  version: 19
# Optionally provide keys to verify signed repositories
signers:
  YoctoBuildandRelease:
    fingerprint: 2AFB13F28FBBB0D1B9DAF63087EB3D32FB631AD9
    gpg_keyserver: keyserver.ubuntu.com
machine: qemux86-64
distro: nodistro
target: zlib-native
repos:
  bitbake:
    url: https://github.com/openembedded/bitbake.git
    tag: yocto-5.2.3
    commit: 710f98844ae30416bdf6a01b655df398b49574ec
    signed: true
    allowed_signers:
      - YoctoBuildandRelease
    # this repo does not provide any layers
    layers: {}
  core:
    url: https://github.com/openembedded/openembedded-core.git
    tag: yocto-5.2.3
    commit: 347cb0861dde58613541ce692778f907943a60ea
    signed: true
    allowed_signers:
      - YoctoBuildandRelease
    layers:
      meta:
</pre>
<h3>ISAR</h3> 
<pre>header:
  version: 23
build_system: isar-privileged
machine: qemuamd64
distro: debian-trixie
target: mc:qemuamd64-trixie:cowsay
repos:
  isar:
    url: https://github.com/ilbers/isar.git
    tag: v0.11
    commit: f8558fcf3ecf98e58853b82d89645bcedb24b853
    layers:
      meta:
      meta-isar:
</pre>
<h2>SEE ALSO</h2>
<p><b>kas-format-changelog(1)</b></p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>

---
title: "mkosi(1)"
name: "mkosi"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkosi/"
description: "mkosi – Build Bespoke OS Images"
---

<p>mkosi – Build Bespoke OS Images</p> <h2>SYNOPSIS</h2>
<p>mkosi [options...] init</p><p>mkosi [options...] summary</p><p>mkosi [options...] cat-config</p><p>mkosi [options...] build [-- command line...]</p><p>mkosi [options...] shell [-- command line...]</p><p>mkosi [options...] boot [-- nspawn settings...]</p><p>mkosi [options...] vm [-- vmm parameters...]</p><p>mkosi [options...] ssh [-- command line...]</p><p>mkosi [options...] journalctl [-- command line...]</p><p>mkosi [options...] coredumpctl [-- command line...]</p><p>mkosi [options...] sysupdate [-- sysupdate settings...]</p><p>mkosi [options...] box [-- command line...]</p><p>mkosi [options...] dependencies [-- options...]</p><p>mkosi [options...] clean</p><p>mkosi [options...] serve</p><p>mkosi [options...] burn &lt;device&gt;</p><p>mkosi [options...] bump</p><p>mkosi [options...] genkey</p><p>mkosi [options...] documentation [manual]</p><p>mkosi [options...] completion [shell]</p><p>mkosi [options...] latest-snapshot</p><p>mkosi [options...] help</p><h2>DESCRIPTION</h2>
<p><b>mkosi</b> is a tool for easily building customized OS images. It’s a fancy wrapper around <b>dnf</b>, <b>apt</b>, <b>pacman</b> and <b>zypper</b> that may generate disk images with a number of bells and whistles.</p> <h3>Command Line Verbs</h3>
<p>The following command line verbs are known:</p>
<dl> 
<dt><b>init</b></dt> 
<dd>Initialize <b>mkosi</b>. This is a one time operation that sets up various config files required for an optimal experience. Currently this only initialized a <b>tmpfiles.d</b> dropin for the mkosi package cache directory to make sure old, unused files are cleaned up automatically.</dd> 
<dt><b>summary</b></dt> 
<dd>Show a human-readable summary of all options used for building the images. This will parse the command line and configuration files, but only print what it is configured for and not actually build or run anything.</dd> 
<dt><b>cat-config</b></dt> 
<dd>Output the names and contents of all loaded configuration files. <b>mkosi</b> loads a bunch of files from different locations and this command makes it easier to figure out what is configured where.</dd> 
<dt><b>build</b></dt> 
<dd>Build the image-based on the settings passed on the command line and in the configuration files. This command is the default if no verb is specified. Arguments may be passed to the build scripts, if some are defined. To pass options to the build scripts, separate them from regular mkosi options with <b>--</b>.</dd> 
<dt><b>shell</b></dt> 
<dd>This builds the image if it is not built yet, and then invokes <b>systemd-nspawn</b> to run an interactive shell in the image. This doesn’t require booting the system, it’s like a better chroot. An optional command line may be specified after the <b>shell</b> verb, to be invoked in place of the shell in the container. To pass extra options to nspawn, separate them from regular options with <b>--</b>.</dd>
</dl>
<p>To use <b>directory</b> images with <b>shell</b>, the <b>ForeignUIDRange=</b> option has to be enabled when building the image.</p>
<dl> 
<dt><b>boot</b></dt> 
<dd>Similar to <b>shell</b>, but instead of spawning a shell, it boots systemd in the image using <b>systemd-nspawn</b>. Extra arguments may be specified after the <b>boot</b> verb, which are passed as the <i>kernel command line</i> to the init system in the image. To pass extra options to nspawn, separate them from regular options with <b>--</b>.</dd>
</dl>
<p>To use <b>directory</b> images with <b>boot</b>, the <b>ForeignUIDRange=</b> option has to be enabled when building the image. To use <b>disk</b> images with <b>boot</b>, systemd-nsresourced and systemd-mountfsd v260 or newer are required on the host.</p>
<dl> 
<dt><b>vm</b></dt> 
<dd>Similar to <b>boot</b>, but uses the configured virtual machine monitor (by default <b>qemu</b>) to boot up the image, i.e. instead of container virtualization, virtual machine virtualization is used. How extra command line arguments are interpreted depends on the configured virtual machine monitor. See <b>VirtualMachineMonitor=</b> for more information. To pass extra options to the configured virtual machine monitor, separate them from regular options with <b>--</b>.</dd>
</dl>
<p>To use <b>directory</b> images with <b>vm</b>, the <b>ForeignUIDRange=</b> option has to be enabled when building the image.</p>
<dl> 
<dt><b>ssh</b></dt> 
<dd>When the image is built with the <b>Ssh=always</b> option or if systemd’s <b>sshd-vsock</b> service is running in the VM (systemd v256+), this command connects to a booted virtual machine via SSH. Make sure to run <b>mkosi ssh</b> with the same config as <b>mkosi</b> <b>build</b> so that it has the necessary information available to connect to the running virtual machine via SSH. Specifically, the SSH private key from the <b>SshKey=</b> setting is used to connect to the virtual machine. Use <b>mkosi genkey</b> to automatically generate a key and certificate that will be picked up by <b>mkosi</b>. Any arguments passed after the <b>ssh</b> verb are passed as arguments to the <b>ssh</b> invocation. To pass extra options, separate them from regular options with <b>--</b>.To connect to a container, use <b>machinectl login</b> or <b>machinectl shell</b>.</dd>
</dl>
<p>The <b>Machine=</b> option can be used to give the machine a custom hostname when booting it which can later be used to <b>ssh</b> into the image (e.g. <b>mkosi --machine=mymachine vm</b> followed by <b>mkosi --machine=mymachine ssh</b>).</p>
<dl> 
<dt><b>journalctl</b></dt> 
<dd>Uses <b>journalctl</b> to inspect the journal inside the image. All arguments specified after the <b>journalctl</b> verb and separated by <b>--</b> from the regular options are appended to the <b>journalctl</b> invocation.</dd> 
<dt><b>coredumpctl</b></dt> 
<dd>Uses <b>coredumpctl</b> to look for coredumps inside the image. All arguments specified after the <b>coredumpctl</b> verb and separated by <b>--</b> from the regular options are appended to the <b>coredumpctl</b> invocation.</dd> 
<dt><b>sysupdate</b></dt> 
<dd>Invokes <b>systemd-sysupdate</b> with the <b>--transfer-source=</b> option set to the output directory and the <b>--definitions=</b> option set to the directory configured with <b>SysupdateDirectory=</b>. All arguments specified after the <b>sysupdate</b> verb and separated from the regular options with <b>--</b> are passed directly to <b>systemd-sysupdate</b>.</dd> 
<dt><b>box</b></dt> 
<dd>Run arbitrary commands inside of the same environment used to execute other verbs such as <b>boot</b>, <b>shell</b>, <b>vm</b> and more. This means <b>/usr</b> will be replaced by <b>/usr</b> from the tools tree if one is used while everything else will remain in place. If no command is provided, <b>$SHELL</b> will be executed or <b>bash</b> if <b>$SHELL</b> is not set. To pass extra options to the given command, separate them from regular options with <b>--</b>.</dd> 
<dt><b>clean</b></dt> 
<dd>Remove build artifacts generated on a previous build. If combined with <b>-f</b>, also removes incremental build cache images and the tools tree. If <b>-f</b> is specified twice, also removes any package cache.</dd> 
<dt><b>serve</b></dt> 
<dd>This builds the image if it is not built yet, and then serves the output directory (i.e. usually <b>mkosi.output/</b>, see below) via a small embedded HTTP server, listening on port 8081. Combine with <b>-f</b> in order to rebuild the image unconditionally before serving it. This command is useful for testing network-based acquisition of OS images, for example via <b>machinectl pull-raw ...</b> and <b>machinectl pull-tar ...</b>.</dd> 
<dt><b>burn &lt;device&gt;</b></dt> 
<dd>This builds the image if it is not built yet, and then writes it to the specified block device. The partition contents are written as-is, but the GPT partition table is corrected to match sector and disk size of the specified medium.</dd> 
<dt><b>bump</b></dt> 
<dd>Bumps the image version from <b>mkosi.version</b> and writes the resulting version string to <b>mkosi.version</b>. This is useful for implementing a simple versioning scheme: each time this verb is called the version is bumped in preparation for the subsequent build. Note that <b>--auto-bump</b>/<b>-B</b> may be used to automatically bump the version as part of a build. The new version is only written to <b>mkosi.version</b> if the build succeeds in that case.</dd>
</dl>
<p>If <b>mkosi.bump</b> exists, it is invoked to generate the new version to be used instead of using mkosi’s own logic.</p>
<dl> 
<dt><b>genkey</b></dt> 
<dd>Generate a pair of SecureBoot keys for usage with the <b>SecureBootKey=</b>/<b>--secure-boot-key=</b> and <b>SecureBootCertificate=</b>/<b>--secure-boot-certificate=</b> options.</dd> 
<dt><b>documentation</b></dt> 
<dd>Show <b>mkosi</b>’s documentation. If no argument is given, the <b>mkosi</b> man page is shown, but the arguments <b>mkosi</b>, <b>mkosi-initrd</b>, <b>initrd</b>, <b>mkosi-sandbox</b>, <b>sandbox</b>, <b>mkosi.news</b> and <b>news</b> are supported and respectively show the man pages for <b>mkosi</b>, <b>mkosi-initrd</b>, <b>mkosi-sandbox</b> and <b>mkosi</b>’s NEWS file.</dd>
</dl>
<p>By default this verb will try several ways to output the documentation, but a specific option can be chosen with the <b>--doc-format</b> option. Distro packagers are encouraged to add a file <b>mkosi.1</b> into the <b>mkosi/resources</b> directory of the Python package, if it is missing, as well as to install it in the appropriate search path for man pages. The man page can be generated from the markdown file <b>mkosi/resources/man/mkosi.1.md</b> e.g via <b>pandoc -t man -s</b> <b>-o mkosi.1 mkosi.1.md</b>.</p>
<dl> 
<dt><b>completion</b></dt> 
<dd>Generate shell completion for the shell given as argument and print it to stdout. The arguments <b>bash</b>, <b>fish</b>, and <b>zsh</b> are understood.</dd> 
<dt><b>dependencies</b></dt> 
<dd>Output the list of packages required by <b>mkosi</b> to build and boot images.</dd>
</dl>
<p>This list can be piped directly to a package manager to install the packages. For example, if the host system uses the <b>dnf</b> package manager, the packages could be installed as follows:</p><dl> 
 
<dd> <pre>mkosi dependencies <b>|</b> xargs -d '\n' dnf install
    </pre> By default, only the dependencies required to build images with mkosi are shown. Extra tools tree profiles can be enabled to also output the packages belonging to those profiles. For example, running <b>mkosi dependencies -- --profile</b> <b>runtime</b> will also output the packages in the runtime profile on top of the regular packages. See the documentation for <b>ToolsTreeProfiles=</b> for a list of available profiles.</dd>
</dl> <dl> 
<dt><b>latest-snapshot</b></dt> 
<dd>Output the latest available snapshot in the configured mirror.</dd>
</dl>
<p>This verb is useful to automatically bump snapshots every so often. Note that this verb only outputs the latest snapshot. It’s up to the caller to ensure that the snapshot is written to the intended configuration file.</p>
<dl> 
<dt><b>help</b></dt> 
<dd>This verb is equivalent to the <b>--help</b> switch documented below: it shows a brief usage explanation.</dd>
</dl> <h3>Command-Line-Only Options</h3>
<p>Those settings cannot be configured in the configuration files.</p>
<dl> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Replace the output file if it already exists, when building an image. By default when building an image and an output artifact already exists <b>mkosi</b> will refuse operation. Specify this option once to delete all build artifacts from a previous run before re-building the image. If incremental builds are enabled, specifying this option twice will ensure the intermediary cache files are removed, too, before the re-build is initiated. If a package cache is used (also see the <b>FILES</b> section below), specifying this option thrice will ensure the package cache is removed too, before the re-build is initiated. For the <b>clean</b> operation this option has a slightly different effect: by default the verb will only remove build artifacts from a previous run, when specified once the incremental cache files and the tools tree are deleted too, and when specified twice the package cache is also removed.</dd> 
<dt><b>--directory=</b>, <b>-C</b></dt> 
<dd>Takes a path to a directory. <b>mkosi</b> switches to this directory before doing anything. Note that the various configuration files are searched for in this directory, hence using this option is an effective way to build a project located in a specific directory. Defaults to the current working directory. If the empty string is specified, all configuration in the current working directory will be ignored.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable additional debugging output.</dd> 
<dt><b>--debug-shell</b></dt> 
<dd>When executing a command in the image fails, <b>mkosi</b> will start an interactive shell in the image allowing further debugging.</dd> 
<dt><b>--debug-workspace</b></dt> 
<dd>When specified, the workspace directory will not be deleted and its location will be logged when <b>mkosi</b> exits.</dd> 
<dt><b>--debug-sandbox</b></dt> 
<dd>Run <b>mkosi-sandbox</b> with <b>strace</b>.</dd> 
<dt><b>--debug-timing</b></dt> 
<dd>Log the duration of each build step.</dd> 
<dt><b>--version</b></dt> 
<dd>Show package version.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show brief usage information.</dd> 
<dt><b>--genkey-common-name=</b></dt> 
<dd>Common name to be used when generating keys via <b>mkosi</b>’s <b>genkey</b> command. Defaults to <b>mkosi of %u</b>, where <b>%u</b> expands to the username of the user invoking <b>mkosi</b>.</dd> 
<dt><b>--genkey-valid-days=</b></dt> 
<dd>Number of days that the keys should remain valid when generating keys via <b>mkosi</b>’s <b>genkey</b> command. Defaults to two years (730 days).</dd> 
<dt><b>--auto-bump=</b>, <b>-B</b></dt> 
<dd>If specified, the version is bumped and if the build succeeds, the version is written to <b>mkosi.version</b> in a fashion equivalent to the <b>bump</b> verb. This is useful for simple, linear version management: each build in a series will have a version number one higher then the previous one.</dd>
</dl>
<p>If <b>mkosi.bump</b> exists, it is invoked to generate the new version to be used instead of using mkosi’s own logic.</p>
<dl> 
<dt><b>--doc-format</b></dt> 
<dd>The format to show the documentation in. Supports the values <b>markdown</b>, <b>man</b>, <b>pandoc</b>, <b>system</b> and <b>auto</b>. In the case of <b>markdown</b> the documentation is shown in the original Markdown format. <b>man</b> shows the documentation in man page format, if it is available. <b>pandoc</b> will generate the man page format on the fly, if <b>pandoc</b> is available. <b>system</b> will show the system-wide man page for <b>mkosi</b>, which may or may not correspond to the version you are using, depending on how you installed <b>mkosi</b>. <b>auto</b>, which is the default, will try all methods in the order <b>man</b>, <b>pandoc</b>, <b>markdown</b>, <b>system</b>.</dd> 
<dt><b>--json</b></dt> 
<dd>Show the summary output as JSON-SEQ.</dd> 
<dt><b>--wipe-build-dir</b>, <b>-w</b></dt> 
<dd>Wipe the build directory if one is configured before building the image.</dd> 
<dt><b>--rerun-build-scripts</b>, <b>-R</b></dt> 
<dd>Rerun build scripts. Requires the <b>Incremental=</b> option to be enabled and the image to have been built once already. If <b>History=</b> is enabled, the history from the previous build will be reused and no new history will be written.</dd>
</dl> <h3>Supported output formats</h3>
<p>The following output formats are supported:</p>
<ul> <li>Raw <i>GPT</i> disk image, created using <b>systemd-repart</b> (<i>disk</i>)</li> <li>Plain directory, containing the OS tree (<i>directory</i>)</li> <li>Tar archive (<i>tar</i>)</li> <li>CPIO archive (<i>cpio</i>)</li> <li>Unified Kernel Image (<i>UKI</i>)</li> <li>... and much more. See <b>Format=</b> documentation below.</li>
</ul>
<p>The output format may also be set to <i>none</i> to have <b>mkosi</b> produce no image at all. This can be useful if you only want to use the image to produce another output in the build scripts (e.g. build an RPM).</p>
<p>When a <i>GPT</i> disk image is created, repart partition definition files may be placed in <b>mkosi.repart/</b> to configure the generated disk image.</p>
<p>It is highly recommended to run <b>mkosi</b> on a file system that supports reflinks such as XFS and btrfs and to keep all related directories on the same file system. This allows <b>mkosi</b> to create images very quickly by using reflinks to perform copying via copy-on-write operations.</p> <h3>Configuration Settings</h3>
<p>The following settings can be set through configuration files (the syntax with <b>SomeSetting=value</b>) and on the command line (the syntax with <b>--some-setting=value</b>). For some command line parameters, a single-letter shortcut is also allowed. In the configuration files, the setting must be in the appropriate section, so the settings are grouped by section below.</p>
<p>Configuration is parsed in the following order:</p>
<ul> <li>The command line arguments are parsed.</li> <li><b>mkosi.local.conf</b> and <b>mkosi.local/</b> are parsed if they exists (in that order). This file and directory should be in <b>.gitignore</b> (or equivalent) and are intended for local configuration.</li> <li>If an option has a corresponding default path, it is parsed if the corresponding default path exists.</li> <li><b>mkosi.conf</b> is parsed if it exists in the directory configured with <b>--directory=</b> or the current working directory if <b>--directory=</b> is not used. If the specified directory does not contain a <b>mkosi.conf</b> or <b>mkosi.tools.conf</b> and a <b>mkosi/mkosi.conf</b> or <b>mkosi/mkosi.tools.conf</b> exists, the configuration will be parsed from the <b>mkosi/</b> subdirectory of the specified directory instead.</li> <li><b>mkosi.conf.d/</b> is parsed in the same directory as <b>mkosi.conf</b> if it exists. Each directory and each file with the <b>.conf</b> extension in <b>mkosi.conf.d/</b> is parsed. Any directory in <b>mkosi.conf.d</b> is parsed as if it were a regular top level directory, except for <b>mkosi.images/</b>, <b>mkosi.tools.conf</b> and <b>mkosi.initrd.conf</b>, which are only picked up in the top level directory.</li> <li>If any profiles are configured, their configuration is parsed from the <b>mkosi.profiles/</b> directory.</li> <li>Subimages are parsed from the <b>mkosi.images/</b> directory if it exists.</li>
</ul>
<p>Note that settings configured via the command line always override settings configured via configuration files. If the same setting is configured more than once via configuration files, later assignments override earlier assignments except for settings that take a collection of values. Also, settings read from <b>mkosi.local.conf</b> or <b>mkosi.local/</b> will override settings from configuration files that are parsed later, but not settings specified on the CLI.</p>
<p>For settings that take a single value, the empty assignment (<b>SomeSetting=</b> or <b>--some-setting=</b>) can be used to override a previous setting and reset to the default.</p>
<p>Settings that take a collection of values are merged by appending the new values to the previously configured values. Assigning the empty string to such a setting removes all previously assigned values, and overrides any configured default values as well. The values specified on the CLI are appended after all the values from configuration files.</p>
<p>To conditionally include configuration files, the <b>[Match]</b> section can be used. A <b>[Match]</b> section consists of individual conditions. Conditions can use a pipe symbol (<b>|</b>) after the equals sign (<b>...=|...</b>), which causes the condition to become a triggering condition. The config file will be included if the logical AND of all non-triggering conditions and the logical OR of all triggering conditions is satisfied. To negate the result of a condition, prefix the argument with an exclamation mark. If an argument is prefixed with the pipe symbol and an exclamation mark, the pipe symbol must be passed first, and the exclamation second.</p>
<p>Note that <b>[Match]</b> conditions compare against the current values of specific settings, and do not take into account changes made to the setting in configuration files that have not been parsed yet (settings specified on the CLI are taken into account). Also note that matching against a setting and then changing its value afterwards in a different config file may lead to unexpected results.</p>
<p>The <b>[Match]</b> section of a <b>mkosi.conf</b> file in a directory applies to the entire directory. If the conditions are not satisfied, the entire directory is skipped. The <b>[Match]</b> sections of files in <b>mkosi.conf.d/</b> and <b>mkosi.local.conf</b> only apply to the file itself.</p>
<p>If there are multiple <b>[Match]</b> sections in the same configuration file, each of them has to be satisfied in order for the configuration file to be included. Specifically, triggering conditions only apply to the current <b>[Match]</b> section and are reset between multiple <b>[Match]</b> sections. As an example, the following will only match if the output format is one of <b>disk</b> or <b>directory</b> and the architecture is one of <b>x86-64</b> or <b>arm64</b>:</p>
<dl> 
 
<dd> <pre><b>[Match]</b>
Format=|disk
Format=|directory
<b>[Match]</b>
Architecture=|x86-64
Architecture=|arm64
    </pre> </dd>
</dl>
<p>The <b>[TriggerMatch]</b> section can be used to indicate triggering matches. These are identical to triggering conditions in systemd units except they apply to the entire match section instead of just a single condition. As an example, the following will match if the distribution is <b>debian</b> and the release is <b>bookworm</b> or if the distribution is <b>ubuntu</b> and the release is <b>noble</b>.</p>
<dl> 
 
<dd> <pre><b>[TriggerMatch]</b>
Distribution=debian
Release=bookworm
<b>[TriggerMatch]</b>
Distribution=ubuntu
Release=noble
    </pre> </dd>
</dl>
<p>The semantics of conditions in <b>[TriggerMatch]</b> sections is the same as in <b>[Match]</b>, i.e. all normal conditions are joined by a logical AND and all triggering conditions are joined by a logical OR. When mixing <b>[Match]</b> and <b>[TriggerMatch]</b> sections, a match is achieved when all <b>[Match]</b> sections match and at least one <b>[TriggerMatch]</b> section matches. The absence of match sections is valued as true. Logically this means:</p>
<dl> 
 
<dd> <pre>(⋀ᵢ Matchᵢ) ∧ (⋁ᵢ TriggerMatchᵢ)
    </pre> </dd>
</dl>
<p>There is also support for <b>[Assert]</b> and <b>[TriggerAssert]</b> sections which behave identically to match sections except parsing configuration will fail if the assert sections are not satisfied, i.e. all <b>[Assert]</b> sections in a file as well as at least one <b>[TriggertAssert]</b> section have to be satisfied or config parsing will fail.</p>
<p>Command line options that take no argument are shown without <b>=</b> in their long version. In the config files, they should be specified with a boolean argument: either <b>1</b>, <b>yes</b>, or <b>true</b> to enable, or <b>0</b>, <b>no</b>, <b>false</b> to disable.</p> <h3>[Distribution] Section</h3>
<dl> 
<dt><b>Distribution=</b>, <b>--distribution=</b>, <b>-d</b></dt> 
<dd>The distribution to install in the image. Takes one of the following arguments: <b>fedora</b>, <b>debian</b>, <b>kali</b>, <b>ubuntu</b>, <b>arch</b>, <b>opensuse</b>, <b>mageia</b>, <b>centos</b>, <b>rhel</b>, <b>rhel-ubi</b>, <b>openmandriva</b>, <b>rocky</b>, <b>alma</b>, <b>azure</b> or <b>custom</b>. If not specified, defaults to the distribution of the host or <b>custom</b> if the distribution of the host is not a supported distribution.</dd> 
<dt><b>Release=</b>, <b>--release=</b>, <b>-r</b></dt> 
<dd>The release of the distribution to install in the image. The precise syntax of the argument this takes depends on the distribution used, and is either a numeric string (in case of Fedora Linux, CentOS, ..., e.g. <b>29</b>), or a distribution version name (in case of Debian, Kali, Ubuntu, ..., e.g. <b>artful</b>). Defaults to a recent version of the chosen distribution, or the version of the distribution running on the host if it matches the configured distribution.</dd> 
<dt><b>Architecture=</b>, <b>--architecture=</b></dt> 
<dd>The architecture to build the image for. The architectures that are actually supported depends on the distribution used and whether a bootable image is requested or not. When building for a foreign architecture, you’ll also need to install and register a user mode emulator for that architecture.</dd>
</dl>
<p>One of the following architectures can be specified per image built: <b>alpha</b>, <b>arc</b>, <b>arm</b>, <b>arm64</b>, <b>ia64</b>, <b>loongarch64</b>, <b>mips64-le</b>, <b>mips-le</b>, <b>parisc</b>, <b>ppc</b>, <b>ppc64</b>, <b>ppc64-le</b>, <b>riscv32</b>, <b>riscv64</b>, <b>s390</b>, <b>s390x</b>, <b>tilegx</b>, <b>x86</b>, <b>x86-64</b>.</p>
<dl> 
<dt><b>Mirror=</b>, <b>--mirror=</b>, <b>-m</b></dt> 
<dd>The mirror to use for downloading the distribution packages. Expects a mirror URL as argument. If not provided, the default mirror for the distribution is used.</dd>
</dl>
<p>The default mirrors for each distribution are as follows (unless specified, the same mirror is used for all architectures):</p>
<table> <tr style="border-bottom-style: solid;"> <td></td> <td>x86-64</td> <td>aarch64</td> </tr> <tr> <td><b>debian</b></td> <td>http://deb.debian.org</td> <td></td> </tr> <tr> <td><b>arch</b></td> <td>https://fastly.mirror.pkgbuild.com</td> <td>http://mirror.archlinuxarm.org</td> </tr> <tr> <td><b>opensuse</b></td> <td>http://download.opensuse.org</td> <td></td> </tr> <tr> <td><b>kali</b></td> <td>http://http.kali.org/kali</td> <td></td> </tr> <tr> <td><b>ubuntu</b></td> <td>http://archive.ubuntu.com</td> <td>http://ports.ubuntu.com</td> </tr> <tr> <td><b>centos</b></td> <td>https://mirrors.centos.org</td> <td></td> </tr> <tr> <td><b>rocky</b></td> <td>https://mirrors.rockylinux.org</td> <td></td> </tr> <tr> <td><b>alma</b></td> <td>https://mirrors.almalinux.org</td> <td></td> </tr> <tr> <td><b>fedora</b></td> <td>https://mirrors.fedoraproject.org</td> <td></td> </tr> <tr> <td><b>rhel-ubi</b></td> <td>https://cdn-ubi.redhat.com</td> <td></td> </tr> <tr> <td><b>mageia</b></td> <td>https://www.mageia.org</td> <td></td> </tr> <tr> <td><b>openmandriva</b></td> <td>http://mirrors.openmandriva.org</td> <td></td> </tr> <tr> <td><b>azure</b></td> <td>https://packages.microsoft.com/</td> <td></td> </tr>
</table> <dl> 
<dt><b>Snapshot=</b></dt> 
<dd>Download packages from the given snapshot instead of downloading the latest distribution packages from the given mirror. Takes a snapshot ID (the format of the snapshot ID differs per distribution), use the <b>latest-snapshot</b> verb to figure out the latest available snapshot.</dd>
</dl>
<p>If this setting is configured and <b>Mirror=</b> is not explicitly configured, different default mirrors are used:</p>
<table> <tr style="border-bottom-style: solid;"> <td></td> <td>x86-64</td> <td>aarch64</td> </tr> <tr> <td><b>debian</b></td> <td>https://snapshot.debian.org</td> <td></td> </tr> <tr> <td><b>arch</b></td> <td>https://archive.archlinux.org</td> <td>http://mirror.archlinuxarm.org</td> </tr> <tr> <td><b>opensuse</b></td> <td>http://download.opensuse.org</td> <td></td> </tr> <tr> <td><b>ubuntu</b></td> <td>http://archive.ubuntu.com</td> <td>http://ports.ubuntu.com</td> </tr> <tr> <td><b>centos</b></td> <td>https://composes.stream.centos.org</td> <td></td> </tr> <tr> <td><b>fedora</b></td> <td>https://kojipkgs.fedoraproject.org</td> <td></td> </tr>
</table><p>For any distribution not listed above, snapshots are not supported. Note that this setting does not apply to the default tools tree; use <b>ToolsTreeSnapshot=</b> for that.</p>
<dl> 
<dt><b>LocalMirror=</b>, <b>--local-mirror=</b></dt> 
<dd>The mirror will be used as a local, plain and direct mirror instead of using it as a prefix for the full set of repositories normally supported by distributions. Useful for fully offline builds with a single repository. Supported on <b>deb</b>-, <b>rpm</b>-, and <b>pacman</b>-based distributions. Overrides <b>--mirror=</b> but only for the local <b>mkosi</b> build, it will not be configured inside the final image, <b>--mirror=</b> (or the default repository) will be configured inside the final image instead.</dd> 
<dt><b>RepositoryKeyCheck=</b>, <b>--repository-key-check=</b></dt> 
<dd>Controls signature/key checks when using repositories, enabled by default. Useful to disable checks when combined with <b>--local-mirror=</b> and using only a repository from a local filesystem.</dd> 
<dt><b>RepositoryKeyFetch=</b>, <b>--repository-key-fetch=</b></dt> 
<dd>Controls whether <b>mkosi</b> will fetch distribution GPG keys remotely. Enabled by default on Ubuntu when not using a tools tree or when using Ubuntu tools trees to build Arch Linux or RPM-based distributions. Disabled by default on all other distributions. When disabled, the distribution GPG keys for the target distribution have to be installed locally on the host system alongside the package manager for that distribution.</dd>
</dl>
<p>This setting is only implemented for distributions using <b>dnf</b>, <b>pacman</b> or <b>zypper</b> as their package manager. For other distributions the distribution GPG keys are always looked up locally regardless of the value of this setting. To make the distribution GPG keys for distributions available without enabling this setting, the corresponding package has to be installed on the host. This is usually one of <b>archlinux-keyring</b>, <b>debian-keyring</b>, <b>kali-archive-keyring</b>, <b>ubuntu-keyring</b> or <b>distribution-gpg-keys</b> (for RPM-based distributions).</p>
<dl> 
<dt><b>Repositories=</b>, <b>--repositories=</b></dt> 
<dd>Enable package repositories that are disabled by default. This can be used to enable the EPEL repos for CentOS or different components of the Debian/Kali/Ubuntu repositories.</dd>
</dl> <h3>[Output] Section</h3>
<dl> 
<dt><b>Format=</b>, <b>--format=</b>, <b>-t</b></dt> 
<dd>The image format type to generate. One of <b>directory</b> (for generating an OS image directly in a local directory), <b>tar</b> (similar, but a tarball of the OS image is generated), <b>cpio</b> (similar, but a cpio archive is generated), <b>disk</b> (a block device OS image with a GPT partition table), <b>uki</b> (a unified kernel image with the OS image in the <b>.initrd</b> PE section), <b>esp</b> (a disk image with only an ESP partition, bootloader and optionally a UKI), <b>oci</b> (a directory compatible with the OCI image specification), <b>sysext</b>, <b>confext</b>, <b>portable</b>, <b>addon</b> or <b>none</b> (the OS image is solely intended as a build image to produce another artifact).</dd>
</dl>
<p>If the <b>disk</b> output format is used, the disk image is generated using <b>systemd-repart</b>. The repart partition definition files to use can be configured using the <b>RepartDirectories=</b> setting or via <b>mkosi.repart/</b>. When verity partitions are configured using <b>systemd-repart</b>’s <b>Verity=</b> setting, <b>mkosi</b> will automatically parse the verity hash partition’s roothash from <b>systemd-repart</b>’s JSON output and include it in the kernel command line of every unified kernel image built by <b>mkosi</b>. If the <b>none</b> output format is used, the outputs from a previous build are not removed, but clean scripts (see <b>CleanScripts=</b>) are still executed. This allows rerunning a build script (see <b>BuildScripts=</b>) without removing the results of a previous build.</p>
<dl> 
<dt><b>ManifestFormat=</b>, <b>--manifest-format=</b></dt> 
<dd>The manifest format type or types to generate. A comma-delimited list consisting of <b>json</b> (the standard JSON output format that describes the packages installed), <b>changelog</b> (a human-readable text format designed for diffing). By default no manifest is generated.</dd> 
<dt><b>Output=</b>, <b>--output=</b>, <b>-o</b></dt> 
<dd>Name to use for the generated output image file or directory. Defaults to <b>image</b> or, if <b>ImageId=</b> is specified, it is used as the default output name, optionally suffixed with the version set with <b>ImageVersion=</b> or if a specific image is built from <b>mkosi.images</b>, the name of the image is preferred over <b>ImageId</b>. Note that this option does not allow configuring the output directory, use <b>OutputDirectory=</b> for that.</dd>
</dl>
<p>Note that this only specifies the output prefix, depending on the specific output format, compression and image version used, the full output name might be <b>image_7.8.raw.xz</b>.</p>
<dl> 
<dt><b>OutputExtension=</b>, <b>--output-extension=</b></dt> 
<dd>Use the specified extension for the output file. Defaults to the appropriate extension based on the output format. Only includes the file extension, not any compression extension which will be appended to this extension if compression is enabled.</dd> 
<dt><b>OutputSize=</b>, <b>--output-size=</b></dt> 
<dd>If set, the output disk image is resized to the given size. Takes a size in bytes. The suffixes <b>K</b>, <b>M</b> and <b>G</b> can be used to specify the size in kilobytes, megabytes and gigabytes. This setting only grows the disk and is limited to full disk images and no other output format.</dd> 
<dt><b>CompressOutput=</b>, <b>--compress-output=</b></dt> 
<dd>Configure compression for the resulting image or archive. The argument can be either a boolean or a compression algorithm (<b>xz</b>, <b>zstd</b>). <b>zstd</b> compression is used by default, except CentOS and derivatives up to version 8, which default to <b>xz</b>, and OCI images, which default to <b>gzip</b>. Note that when applied to block device image types, compression means the image cannot be started directly but needs to be decompressed first. This also means that the <b>shell</b>, <b>boot</b>, <b>vm</b> verbs are not available when this option is used. Implied for <b>tar</b>, <b>cpio</b>, <b>uki</b>, <b>esp</b>, <b>oci</b> and <b>addon</b>.</dd> 
<dt><b>CompressLevel=</b>, <b>--compress-level=</b></dt> 
<dd>Configure the compression level to use. Takes an integer. The possible values depend on the compression being used.</dd> 
<dt><b>OutputDirectory=</b>, <b>--output-directory=</b>, <b>-O</b></dt> 
<dd>Path to a directory where to place all generated artifacts. If this is not specified and the directory <b>mkosi.output/</b> exists in the local directory, it is automatically used for this purpose.</dd> 
<dt><b>OutputMode=</b>, <b>--output-mode=</b></dt> 
<dd>File system access mode used when creating the output image file. Takes an access mode in octal notation. If not set, uses the current system defaults.</dd> 
<dt><b>ImageVersion=</b>, <b>--image-version=</b></dt> 
<dd>Configure the image version. This accepts any string, but it is recommended to specify a series of dot separated components. The version may also be configured by reading a <b>mkosi.version</b> file (in which case it may be conveniently managed via the <b>bump</b> verb or the <b>--auto-bump</b> option) or by reading stdout if it is executable (see the <b>Scripts</b> section below). When specified the image version is included in the default output file name, i.e. instead of <b>image.raw</b> the default will be <b>image_0.1.raw</b> for version <b>0.1</b> of the image, and similar. The version is also passed via the <b>$IMAGE_VERSION</b> to any build scripts invoked (which may be useful to patch it into <b>/usr/lib/os-release</b> or similar, in particular the <b>IMAGE_VERSION=</b> field of it).</dd> 
<dt><b>ImageId=</b>, <b>--image-id=</b></dt> 
<dd>Configure the image identifier. This accepts a freeform string that shall be used to identify the image with. If set the default output file will be named after it (possibly suffixed with the version). The identifier is also passed via the <b>$IMAGE_ID</b> to any build scripts invoked. The image ID is automatically added to <b>/usr/lib/os-release</b>. When using <b>Format=oci</b>, the image ID is also set as the <b>org.opencontainers.image.ref.name</b> annotation on the OCI index descriptor.</dd> 
<dt><b>OciLabels=</b>, <b>--oci-labels=</b></dt> 
<dd>Set OCI config labels on images produced with <b>Format=oci</b>. Takes a space-separated list of <b>KEY=VALUE</b> assignments. These labels are stored in the OCI image config blob and are visible via <b>podman inspect</b> or <b>docker inspect</b> (equivalent to <b>LABEL</b> in a Containerfile). This option may be specified more than once, in which case all listed labels will be set. If the same label is set twice, the later setting overrides the earlier one.</dd> 
<dt><b>OciAnnotations=</b>, <b>--oci-annotations=</b></dt> 
<dd>Set OCI manifest annotations on images produced with <b>Format=oci</b>. Takes a space-separated list of <b>KEY=VALUE</b> assignments. These annotations are stored in the OCI image manifest. mkosi automatically sets <b>io.systemd.mkosi.version</b> and, if <b>ImageVersion=</b> is set, <b>org.opencontainers.image.version</b>. User-specified annotations override these defaults. This option may be specified more than once, in which case all listed annotations will be set.</dd> 
<dt><b>SplitArtifacts=</b>, <b>--split-artifacts=</b></dt> 
<dd>The artifact types to split out of the final image. A comma-delimited list consisting of <b>uki</b>, <b>kernel</b>, <b>initrd</b>, <b>os-release</b>, <b>pcrs</b>, <b>partitions</b>, <b>roothash</b>, <b>kernel-modules-initrd</b>, <b>repart-definitions</b> and <b>tar</b>. When building a bootable image <b>kernel</b> and <b>initrd</b> correspond to their artifact found in the image (or in the UKI), while <b>uki</b> copies out the entire UKI. If <b>pcrs</b> is specified, a JSON file containing the pre-calculated TPM2 digests is written out, according to the <a href="https://uapi-group.org/specifications/specs/unified_kernel_image/#json-format-for-pcrsig">UKI specification</a>, which is useful for offline signing.</dd>
</dl>
<p>When building a disk image and <b>partitions</b> is specified, pass <b>--split=yes</b> to <b>systemd-repart</b> to have it write out split partition files for each configured partition. Read the <a href="https://www.freedesktop.org/software/systemd/man/systemd-repart.html#--split=BOOL">man</a> page for more information. This is useful in A/B update scenarios where an existing disk image shall be augmented with a new version of a root or <b>/usr</b> partition along with its Verity partition and unified kernel. When <b>tar</b> is specified, the rootfs is additionally archived as a tar archive (compressed according to <b>CompressOutput=</b>). When <b>roothash</b> is specified and a dm-verity disk image is built, the dm-verity roothash is written out as a separate file, which is useful for offline signing. <b>kernel-modules-initrd</b> corresponds to the separate kernel modules initrd which mkosi appends to the main initrd. This is primarily intended for debugging as many initrd inspection tools don’t properly handle multiple initrds appended to each other. When <b>repart-definitions</b> is specified, a directory containing the used repart definition files is written to the output directory. If multiple directories are configured via <b>RepartDirectories=</b>, they are merged, with later directories taking priority over earlier ones when files with identical names exist. By default <b>uki</b>, <b>kernel</b> and <b>initrd</b> are split out.</p>
<dl> 
<dt><b>RepartDirectories=</b>, <b>--repart-directory=</b></dt> 
<dd>Paths to directories containing <b>systemd-repart</b> partition definition files that are used when <b>mkosi</b> invokes <b>systemd-repart</b> when building a disk image. If <b>mkosi.repart/</b> exists in the local directory, it will be used for this purpose as well. Note that <b>mkosi</b> invokes repart with <b>--root=</b> set to the root of the image root, so any <b>CopyFiles=</b> source paths in partition definition files will be relative to the image root directory.</dd> 
<dt><b>SectorSize=</b>, <b>--sector-size=</b></dt> 
<dd>Override the default sector size that <b>systemd-repart</b> uses when building a disk image.</dd> 
<dt><b>Overlay=</b>, <b>--overlay=</b></dt> 
<dd>When used together with <b>BaseTrees=</b>, the output will consist only out of changes to the specified base trees. Each base tree is attached as a lower layer in an overlayfs structure, and the output becomes the upper layer, initially empty. Thus files that are not modified compared to the base trees will not be present in the final output.</dd>
</dl>
<p>This option may be used to create <a href="https://uapi-group.org/specifications/specs/extension_image">systemd <i>system extensions</i></a>.</p>
<dl> 
<dt><b>Seed=</b>, <b>--seed=</b></dt> 
<dd>Takes a UUID as argument or the special value <b>random</b>. Overrides the seed that <b>systemd-repart</b> uses when building a disk image. This is useful to achieve reproducible builds, where deterministic UUIDs and other partition metadata should be derived on each build. If not specified explicitly and the file <b>mkosi.seed</b> exists in the local directory, the UUID to use is read from it. Otherwise, a random UUID is used.</dd> 
<dt><b>ElTorito=</b>, <b>--el-torito=</b></dt> 
<dd>Whether to add an El Torito boot catalog to boot the ESP when building a disk image. Takes a boolean value or <b>auto</b>. Defaults to <b>auto</b>. When set to <b>auto</b>, an El Torito boot catalog is added unless grub is installed as the BIOS bootloader (as that is incompatible). Requires systemd-repart ≥ v261.</dd> 
<dt><b>ElToritoSystem=</b>, <b>--el-torito-system=</b></dt> 
<dd>Set the system identifier in the ISO 9660 descriptor.</dd> 
<dt><b>ElToritoVolume=</b>, <b>--el-torito-volume=</b></dt> 
<dd>Set the volume identifier in the ISO 9660 descriptor.</dd> 
<dt><b>ElToritoPublisher=</b>, <b>--el-torito-publisher=</b></dt> 
<dd>Set the publisher identifier in the ISO 9660 descriptor.</dd> 
<dt><b>CleanScripts=</b>, <b>--clean-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the clean scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd>
</dl> <h3>[Content] Section</h3>
<dl> 
<dt><b>Packages=</b>, <b>--package=</b>, <b>-p</b></dt> 
<dd>Install the specified distribution packages (i.e. RPM, deb, ...) in the image. Takes a comma-separated list of package specifications. This option may be used multiple times in which case the specified package lists are combined. Use <b>BuildPackages=</b> to specify packages that shall only be installed in an overlay that is mounted when the prepare scripts are executed with the <b>build</b> argument and when the build scripts are executed.</dd>
</dl>
<p>The types and syntax of <i>package specifications</i> that are allowed depend on the package installer (e.g. <b>dnf</b> for RPM-based distros or <b>apt</b> for deb-based distros), but may include package names, package names with version and/or architecture, package name globs, package groups, and virtual provides, including file paths. See <b>PackageDirectories=</b> for information on how to make local packages available for installation with <b>Packages=</b>. <b>Example</b>: when using a distro that uses <b>dnf</b>, the following configuration would install the <b>meson</b> package (in the latest version), the 32-bit version of the <b>libfdisk-devel</b> package, all available packages that start with the <b>git-</b> prefix, a <b>systemd</b> RPM from the local file system, one of the packages that provides <b>/usr/bin/ld</b>, the packages in the <i>Development Tools</i> group, and the package that contains the <b>mypy</b> python module.</p><dl> 
 
<dd> <pre>Packages=meson
         libfdisk-devel.i686
         git-*
         /usr/bin/ld
         @development-tools
         python3dist(mypy)
    </pre> </dd>
</dl> <dl> 
<dt><b>BuildPackages=</b>, <b>--build-package=</b></dt> 
<dd>Similar to <b>Packages=</b>, but configures packages to install only in an overlay that is made available on top of the image to the prepare scripts when executed with the <b>build</b> argument and the build scripts. This option should be used to list packages containing header files, compilers, build systems, linkers and other build tools the <b>mkosi.build</b> scripts require to operate. Note that packages listed here will be absent in the final image.</dd> 
<dt><b>VolatilePackages=</b>, <b>--volatile-package=</b></dt> 
<dd>Similar to <b>Packages=</b>, but packages configured with this setting are not cached when <b>Incremental=</b> is enabled and are installed after executing any build scripts.</dd>
</dl>
<p>Specifically, this setting can be used to install packages that change often or which are built by a build script.</p>
<dl> 
<dt><b>PackageDirectories=</b>, <b>--package-directory=</b></dt> 
<dd>Specify directories containing extra packages to be made available during the build. <b>mkosi</b> will create a local repository containing all packages in these directories and make it available when installing packages or running scripts. If the <b>mkosi.packages/</b> directory is found in the local directory it is also used for this purpose.</dd> 
<dt><b>VolatilePackageDirectories=</b>, <b>--volatile-package-directory=</b></dt> 
<dd>Like <b>PackageDirectories=</b>, but any changes to the packages in these directories will not invalidate the cached images if <b>Incremental=</b> is enabled.</dd>
</dl>
<p>Additionally, build scripts can add more packages to the local repository by placing the built packages in <b>$PACKAGEDIR</b>. The packages placed in <b>$PACKAGEDIR</b> are shared between all image builds and thus available for installation in all images using <b>VolatilePackages=</b>.</p>
<dl> 
<dt><b>WithRecommends=</b>, <b>--with-recommends=</b></dt> 
<dd>Configures whether to install recommended or weak dependencies, depending on how they are named by the used package manager, or not. By default, recommended packages are not installed. This is only used for package managers that support the concept, which are currently <b>apt</b>, <b>dnf</b> and <b>zypper</b>.</dd> 
<dt><b>WithDocs=</b>, <b>--with-docs=</b></dt> 
<dd>Include documentation in the image. Enabled by default. When disabled, if the underlying distribution package manager supports it documentation is not included in the image. The <b>$WITH_DOCS</b> environment variable passed to the <b>mkosi.build</b> scripts is set to <b>0</b> or <b>1</b> depending on whether this option is enabled or disabled.</dd> 
<dt><b>BaseTrees=</b>, <b>--base-tree=</b></dt> 
<dd>Takes a comma-separated list of paths to use as base trees. When used, these base trees are each copied into the OS tree and form the base distribution instead of installing the distribution from scratch. Only extra packages are installed on top of the ones already installed in the base trees. Note that for this to work properly, the base image still needs to contain the package manager metadata by setting <b>CleanPackageMetadata=no</b> (see <b>CleanPackageMetadata=</b>).</dd>
</dl>
<p>Instead of a directory, a tar file or a disk image may be provided. In this case it is unpacked into the OS tree. This mode of operation allows setting permissions and file ownership explicitly, in particular for projects stored in a version control system such as <b>git</b> which retain full file ownership and access mode metadata for committed files.</p>
<dl> 
<dt><b>SkeletonTrees=</b>, <b>--skeleton-tree=</b></dt> 
<dd>Takes a comma-separated list of colon-separated path pairs. The first path of each pair refers to a directory to copy into the OS tree before invoking the package manager. The second path of each pair refers to the target directory inside the image. If the second path is not provided, the directory is copied on top of the root directory of the image. The second path is always interpreted as an absolute path. Use this to insert files and directories into the OS tree before the package manager installs any packages. If the <b>mkosi.skeleton/</b> directory is found in the local directory it is also used for this purpose with the root directory as target (also see the <b>FILES</b> section below).</dd>
</dl>
<p>Note that skeleton trees are cached and any changes to skeleton trees after a cached image has been built (when using <b>Incremental=</b>) are only applied when the cached image is rebuilt (by using <b>-ff</b> or running <b>mkosi -f clean</b>). As with the base tree logic above, instead of a directory, a tar file may be provided too. <b>mkosi.skeleton.tar</b> will be automatically used if found in the local directory. To add extra package manager configuration files such as extra repositories, use <b>SandboxTrees=</b> as <b>mkosi</b> invokes the package managers from outside the image and not inside so any package manager configuration files provided via <b>SkeletonTrees=</b> won’t take effect when <b>mkosi</b> invokes a package manager to install packages.</p>
<dl> 
<dt><b>ExtraTrees=</b>, <b>--extra-tree=</b></dt> 
<dd>Takes a comma-separated list of colon-separated path pairs. The first path of each pair refers to a directory to copy from the host into the image. The second path of each pair refers to the target directory inside the image. If the second path is not provided, the directory is copied on top of the root directory of the image. The second path is always interpreted as an absolute path. Use this to override any default configuration files shipped with the distribution. If the <b>mkosi.extra/</b> directory is found in the local directory it is also used for this purpose with the root directory as target (also see the <b>FILES</b> section below).</dd>
</dl>
<p>As with the base tree logic above, instead of a directory, a tar file may be provided too. <b>mkosi.extra.tar</b> will be automatically used if found in the local directory.</p>
<dl> 
<dt><b>RemovePackages=</b>, <b>--remove-package=</b></dt> 
<dd>Takes a comma-separated list of package specifications for removal, in the same format as <b>Packages=</b>. The removal will be performed as one of the last steps. This step is skipped if <b>CleanPackageMetadata=no</b> is used.</dd> 
<dt><b>RemoveFiles=</b>, <b>--remove-files=</b></dt> 
<dd>Takes a comma-separated list of globs. Files in the image matching the globs will be purged at the end.</dd> 
<dt><b>CleanPackageMetadata=</b>, <b>--clean-package-metadata=</b></dt> 
<dd>Enable/disable removal of package manager databases and repository metadata at the end of installation. Can be specified as <b>true</b>, <b>false</b>, or <b>auto</b> (the default). With <b>auto</b>, package manager databases and repository metadata will be removed if the respective package manager executable is <i>not</i> present at the end of the installation.</dd> 
<dt><b>SourceDateEpoch=</b>, <b>--source-date-epoch=</b></dt> 
<dd>Takes a timestamp in seconds since the UNIX epoch as argument. File modification times of all files will be clamped to this value. The variable is also propagated to <b>systemd-repart</b> and scripts executed by <b>mkosi</b>. If not set explicitly, <b>SOURCE_DATE_EPOCH</b> from <b>--environment=</b> and from the host environment are tried in that order. This is useful to make builds reproducible. See <a href="https://reproducible-builds.org/specs/source-date-epoch/">SOURCE_DATE_EPOCH</a> for more information.</dd> 
<dt><b>SyncScripts=</b>, <b>--sync-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the sync scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>PrepareScripts=</b>, <b>--prepare-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the prepare scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>BuildScripts=</b>, <b>--build-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the build scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>PostInstallationScripts=</b>, <b>--postinst-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the post-installation scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>FinalizeScripts=</b>, <b>--finalize-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the finalize scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>PostOutputScripts=</b>, <b>--postoutput-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the post output scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>Bootable=</b>, <b>--bootable=</b></dt> 
<dd>Takes a boolean or <b>auto</b>. Enables or disables generation of a bootable image. If enabled, <b>mkosi</b> will install an EFI bootloader, and add an ESP partition when the disk image output is used. If the selected EFI bootloader (see <b>Bootloader=</b>) is not installed or no kernel images can be found, the build will fail. <b>auto</b> behaves as if the option was enabled, but the build won’t fail if either no kernel images or the selected EFI bootloader can’t be found. If disabled, no bootloader will be installed even if found inside the image, no unified kernel images will be generated and no ESP partition will be added to the image if the disk output format is used.</dd>
</dl>
<p>If the <b>esp</b> output format is used, an ESP partition and bootloader are always added, and the <b>Bootable=</b> option only controls whether a UKI is added to the ESP partition or not.</p>
<dl> 
<dt><b>Bootloader=</b>, <b>--bootloader=</b></dt> 
<dd>Takes one of <b>none</b>, <b>systemd-boot</b>, <b>uki</b>, <b>grub</b>, <b>systemd-boot-signed</b>, <b>uki-signed</b> or <b>grub-signed</b>. Defaults to <b>systemd-boot</b>. If set to <b>none</b>, no EFI bootloader will be installed into the image. If set to <b>systemd-boot</b>, <b>systemd-boot</b> will be installed and for each installed kernel, a UKI will be generated and stored in <b>EFI/Linux</b> in the ESP. If set to <b>uki</b>, a single UKI will be generated for the latest installed kernel (the one with the highest version) which is installed to <b>EFI/BOOT/BOOTX64.EFI</b> in the ESP. If set to <b>grub</b>, for each installed kernel, a UKI will be generated and stored in <b>EFI/Linux</b> in the ESP. For each generated UKI, a menu entry is appended to the grub configuration in <b>grub/grub.cfg</b> in the ESP which chainloads into the UKI. A shim grub.cfg is also written to <b>EFI/&lt;distribution&gt;/grub.cfg</b> in the ESP which loads <b>grub/grub.cfg</b> in the ESP for compatibility with signed versions of grub which load the grub configuration from this location.</dd>
</dl>
<p>The <b>signed</b> variants will only install pre-signed EFI binaries shipped by the distribution. Kernels need to be placed into the root filesystem (for example using <b>ExtraTrees=</b>) under <b>/usr/lib/modules/$version</b>, named <b>vmlinux</b> or <b>vmlinuz</b>. The <b>$version</b> is as produced by Kbuild’s <b>kernelversion</b> make target. Note: When using <b>systemd-boot</b> or <b>systemd-boot-signed</b>, <b>mkosi</b> expects the <b>systemd-boot</b> EFI binaries to be present in the image. Depending on your distribution, these may be packaged separately. For example, Debian- based images will need <b>systemd-boot-efi</b>.</p>
<dl> 
<dt><b>BiosBootloader=</b>, <b>--bios-bootloader=</b></dt> 
<dd>Takes one of <b>none</b> or <b>grub</b>. Defaults to <b>none</b>. If set to <b>none</b>, no BIOS bootloader will be installed. If set to <b>grub</b>, grub is installed as the BIOS boot loader if a bootable image is requested with the <b>Bootable=</b> option. If no repart partition definition files are configured, <b>mkosi</b> will add a grub BIOS boot partition and an EFI system partition to the default partition definition files.</dd>
</dl>
<p>Note that this option is not mutually exclusive with <b>Bootloader=</b>. It is possible to have an image that is both bootable on UEFI and BIOS by configuring both <b>Bootloader=</b> and <b>BiosBootloader=</b>. The grub BIOS boot partition should have UUID <b>21686148-6449-6e6f-744e-656564454649</b> and should be at least 1MB. Even if no EFI bootloader is installed, we still need an ESP for BIOS boot as that’s where we store the kernel, initrd and grub modules.</p>
<dl> 
<dt><b>ShimBootloader=</b>, <b>--shim-bootloader=</b></dt> 
<dd>Takes one of <b>none</b>, <b>unsigned</b>, or <b>signed</b>. Defaults to <b>none</b>. If set to <b>none</b>, shim and MokManager will not be installed to the ESP. If set to <b>unsigned</b>, <b>mkosi</b> will search for unsigned shim and MokManager EFI binaries and install them. If <b>SecureBoot=</b> is enabled, <b>mkosi</b> will sign the unsigned EFI binaries before installing them. If set to <b>signed</b>, <b>mkosi</b> will search for signed EFI binaries and install those. Even if <b>SecureBoot=</b> is enabled, <b>mkosi</b> won’t sign these binaries again.</dd>
</dl>
<p>Note that this option only takes effect when an image that is bootable on UEFI firmware is requested using other options (<b>Bootable=</b>, <b>Bootloader=</b>). Note that when this option is enabled, <b>mkosi</b> will only install already signed bootloader binaries, kernel image files and unified kernel images as self-signed binaries would not be accepted by the signed version of shim.</p>
<dl> 
<dt><b>UnifiedKernelImages=</b>, <b>--unified-kernel-images=</b></dt> 
<dd>Specifies whether to use unified kernel images or not when <b>Bootloader=</b> is set to <b>systemd-boot</b> or <b>grub</b>. Takes one of <b>none</b>, <b>unsigned</b>, <b>signed</b> or <b>auto</b>. Defaults to <b>auto</b>. If <b>unsigned</b> or <b>signed</b>, unified kernel images are always used and the build will fail if any components required to build unified kernel images are missing. If set to <b>auto</b>, unified kernel images will be used if all necessary components are available. Otherwise Type 1 entries as defined by the Boot Loader Specification will be used instead. If disabled, Type 1 entries will always be used. If <b>Bootloader=</b> is set to one of the signed variant, a pre-built UKI will be searched and the build will fail if it cannot be found, unless <b>UnifiedKernelImages=</b> is set to <b>unsigned</b>, in which case the UKI will be built locally. This is useful when combined with the runtime <b>Firmware=</b> option set to <b>custom</b> so that the local signing key is enrolled in UEFI db.</dd> 
<dt><b>UnifiedKernelImageFormat=</b>, <b>--unified-kernel-image-format=</b></dt> 
<dd>Takes a filename without any path components to specify the format that unified kernel images should be installed as. This may include both the regular specifiers (see <b>Specifiers</b>) and special delayed specifiers, that are expanded during the installation of the files, which are described below. The default format for this parameter is <b>&amp;e-&amp;k</b> with <b>-&amp;h</b> being appended if <b>roothash=</b> or <b>usrhash=</b> is found on the kernel command line and <b>+&amp;c</b> if <b>/etc/kernel/tries</b> is found in the image.</dd>
</dl>
<p>The following specifiers may be used:</p>
<table> <tr style="border-bottom-style: solid;"> <td>Specifier</td> <td>Value</td> </tr> <tr> <td><b>&amp;&amp;</b></td> <td><b>&amp;</b> character</td> </tr> <tr> <td><b>&amp;e</b></td> <td>Entry Token</td> </tr> <tr> <td><b>&amp;k</b></td> <td>Kernel version</td> </tr> <tr> <td><b>&amp;h</b></td> <td><b>roothash=</b> or <b>usrhash=</b> value of kernel argument</td> </tr>
</table> <dl> 
<dt><b>UnifiedKernelImageProfiles=</b>, <b>--uki-profile=</b></dt> 
<dd>Build additional UKI profiles. Takes a comma-separated list of paths to UKI profile config files. This option may be used multiple times in which case each config gets built into a corresponding UKI profile. Config files in the <b>mkosi.uki-profiles/</b> directory are automatically picked up. All configured UKI profiles are added as additional UKI profiles to each UKI built by <b>mkosi</b>.</dd>
</dl>
<p>See the documentation for the <b>UKIProfile</b> section for information on which settings can be configured in UKI profile config files.</p>
<dl> 
<dt><b>Initrds=</b>, <b>--initrd=</b></dt> 
<dd>Use user-provided initrd(s). Takes a comma-separated list of paths to initrd files. This option may be used multiple times in which case the initrd lists are combined. If this setting is not specified and a bootable image is requested, <b>mkosi</b> will automatically build a default initrd if the image looks like it might be a bootable image based on a few factors (output format, is a kernel package installed, ...). To disable building the default initrd, assign the empty string to this setting. To build the default initrd even when specifying this setting, the special value <b>default</b> can be assigned alongside the other values.</dd>
</dl>
<p>When the default initrd is used, it can be further configured using the settings below and with <b>mkosi.initrd.conf</b> which can either be a file or directory containing extra configuration for the default initrd. <b>mkosi</b> will also look for initrds in a subdirectory <b>io.mkosi.initrd</b> of the artifact directory (see <b>$ARTIFACTDIR</b> in the section <b>ENVIRONMENT VARIABLES</b>). Any initrds found there are appended to the user-provided initrd(s) and any default initrd built by mkosi.</p>
<dl> 
<dt><b>InitrdProfiles=</b>, <b>--initrd-profile=</b></dt> 
<dd>Set the profiles to enable for the default initrd. Takes a comma-delimited list of profiles. By default, all profiles are disabled.</dd>
</dl>
<p>The <b>lvm</b> profile enables support for LVM. The <b>network</b> profile enables support for network via <b>systemd-networkd</b>. The <b>nfs</b> profile enables support for NFS. It requires networking in the initrd, using the <b>network</b> profile, or some other custom method. The <b>pkcs11</b> profile enables support for PKCS#11. The <b>plymouth</b> profile provides a graphical interface at boot (animation and password prompt). The <b>raid</b> profile enables support for RAID arrays.</p>
<dl> 
<dt><b>InitrdPackages=</b>, <b>--initrd-package=</b></dt> 
<dd>Extra packages to install into the default initrd. Takes a comma separated list of package specifications. This option may be used multiple times in which case the specified package lists are combined.</dd> 
<dt><b>InitrdVolatilePackages=</b>, <b>--initrd-volatile-package=</b></dt> 
<dd>Similar to <b>VolatilePackages=</b>, except it applies to the default initrd.</dd> 
<dt><b>Devicetrees=</b>, <b>--devicetrees=</b></dt> 
<dd>Comma-separated list of devicetree patterns for automatic hardware-based selection. Patterns are glob expressions. <b>mkosi</b> searches for devicetree files in standard locations relative to <b>/usr/lib/modules/&lt;kver&gt;/dtb/</b>, <b>/usr/lib/firmware/&lt;kver&gt;/device-tree/</b>, and <b>/usr/lib/linux-image-&lt;kver&gt;/</b>.</dd>
</dl>
<p>For UKI builds, multiple matches enable automatic hardware-based selection using the <b>.dtbauto</b> sections. Type 1 boot entries require exactly one match. Example: <b>Devicetrees=rockchip/*,imx.*</b> would include all Rockchip devicetrees and any IMX devicetrees.</p>
<dl> 
<dt><b>Splash=</b>, <b>--splash=</b></dt> 
<dd>When set, the boot splash for any unified kernel image built by <b>mkosi</b> will be picked up from the given path inside the image.</dd> 
<dt><b>MicrocodeHost=</b>, <b>--microcode-host=</b></dt> 
<dd>When set to true only include microcode for the host’s CPU in the image.</dd> 
<dt><b>KernelCommandLine=</b>, <b>--kernel-command-line=</b></dt> 
<dd>Use the specified kernel command line when building images.</dd>
</dl>
<p>If the root or usr partition are created with verity enabled, <b>roothash=</b> or <b>usrhash=</b> respectively are automatically added to the kernel command line and <b>root=</b> or <b>mount.usr=</b> should not be added. Otherwise, if the value of this setting contains the literals <b>root=PARTUUID</b> or <b>mount.usr=PARTUUID</b>, these are replaced with the partition UUID of the root or usr partition respectively. For example, <b>root=PARTUUID</b> would be replaced with <b>root=PARTUUID=58c7d0b2-d224-4834-a16f-e036322e88f7</b> where <b>58c7d0b2-d224-4834-a16f-e036322e88f7</b> is the partition UUID of the root partition.</p>
<dl> 
<dt><b>KernelModules=</b>, <b>--kernel-modules=</b></dt> 
<dd>Takes a list of glob patterns that specify which kernel modules to include in the image. Each argument may be prefixed with a dash (<b>-</b>), to <i>exclude</i> matching modules. The arguments are evaluated in order, the last positive or negative matching pattern determines the result. The modules that were last matched by a positive pattern are included in the image, as well as their module and firmware dependencies.</dd>
</dl>
<p>The <b>.ko</b> suffix and compression suffix are ignored during matching. Globs are matched against module paths relative to <b>/usr/lib/module/&lt;kver&gt;</b>, e.g. the module at <b>/usr/lib/module/&lt;kver&gt;/kernel/foo/bar.ko.xz</b> becomes <b>kernel/foo/bar</b> for matching purposes. Globs beginning with “/” are treated specially. The glob is <i>first</i> matched against a path relative to <b>/usr/lib/module/&lt;kver&gt;/kernel</b>, and only then against <b>/usr/lib/module/&lt;kver&gt;/</b>. This is a convenience, since usually only the in-tree modules under <b>kernel/</b> are of interest. For example, the module at<b>/usr/lib/module/&lt;kver&gt;/kernel/foo/bar.ko.xz</b> can be matched by either <b>/foo/bar</b> or <b>/kernel/foo/bar</b>. The glob patterns may include just the basename (e.g. <b>loop</b>), which must match the basename of the module, the relative path (e.g. <b>block/loop</b>), which must match the final components of the module path up to the basename, or an absolute path (e.g. <b>/drivers/block/loop</b>), which must match the full path to the module. When suffixed with <b>/</b>, the pattern will match all modules underneath that directory. The patterns may include shell-style globs (<b>*</b>, <b>?</b>, <b>[...-...]</b>). If the special value <b>default</b> is used, the default kernel modules defined in the <b>mkosi-initrd</b> configuration are included as well. If the special value <b>host</b> is used, the currently loaded modules on the host system are included as well.</p>
<dl> 
<dt><b>KernelModulesInitrd=</b>, <b>--kernel-modules-initrd=</b></dt> 
<dd>Boolean value, enabled (true) by default. If enabled, when building a bootable image, <b>mkosi</b> will generate an extra initrd for each unified kernel image it assembles. This initrd contains only modules and possibly firmware, and is then appended to the base initrd to form the final initrd file. This keeps the base initrd kernel independent, and only augments it with the necessary kernel-version specific modules when the UKI is assembled.</dd>
</dl>
<p>If disabled, no extra initrd is generated. Note that the kernel modules will still <b>not</b> be included in the base initrd, which remains kernel independent. Instead, it is assumed the user provides the necessary modules, if any, via an additional custom initrd.</p>
<dl> 
<dt><b>KernelInitrdModules=</b>, <b>--kernel-modules-initrd-include=</b></dt> 
<dd>Like <b>KernelModules=</b>, but specifies the kernel modules to include in the initrd.</dd> 
<dt><b>FirmwareFiles=</b>, <b>--firmware-files=</b></dt> 
<dd>Takes a list of glob patterns that specify which firmware files to include in the image. The patterns are interpreted in the same way as in the <b>KernelModules=</b> settings, except that the paths are relative to <b>/usr/lib/firmware/&lt;subdir&gt;</b>. The compression suffix is ignored and must not be included in the pattern.</dd>
</dl>
<p>Firmware dependencies of kernel modules installed in the image are automatically included. Example: <b>FirmwareFiles=cxgb4/bcm8483.bin</b> or <b>FirmwareFiles=bcm8483.*</b> would both cause <b>/usr/lib/firmware/cxgb4/bcm8483.bin.xz</b> to be included, even if not listed by a module.</p>
<dl> 
<dt><b>Locale=</b>, <b>--locale=</b>, <b>LocaleMessages=</b>, <b>--locale-messages=</b>, <b>Keymap=</b>, <b>--keymap=</b>, <b>Timezone=</b>, <b>--timezone=</b>, <b>Hostname=</b>, <b>--hostname=</b>, <b>RootShell=</b>, <b>--root-shell=</b></dt> 
<dd>The settings <b>Locale=</b>, <b>--locale=</b>, <b>LocaleMessages=</b>, <b>--locale-messages=</b>, <b>Keymap=</b>, <b>--keymap=</b>, <b>Timezone=</b>, <b>--timezone=</b>, <b>Hostname=</b>, <b>--hostname=</b>, <b>RootShell=</b>, <b>--root-shell=</b> correspond to the identically named systemd-firstboot options. See <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) for more information. Additionally, where applicable, the corresponding systemd credentials for these settings are written to <b>/usr/lib/credstore</b>, so that they apply even if only <b>/usr</b> is shipped in the image.</dd> 
<dt><b>RootPassword=</b>, <b>--root-password=</b>,</dt> 
<dd>Set the system root password. If this option is not used, but a <b>mkosi.rootpw</b> file is found in the local directory, the password is automatically read from it or if the file is executable it is run as a script and stdout is read instead (see the <b>SCRIPTS</b> section below). If the password starts with <b>hashed:</b>, it is treated as an already hashed root password. The root password is also stored in <b>/usr/lib/credstore</b> under the appropriate systemd credential so that it applies even if only <b>/usr</b> is shipped in the image. To create an unlocked account without any password use <b>hashed:</b> without a hash.</dd> 
<dt><b>Autologin=</b>, <b>--autologin=</b>, <b>-a</b></dt> 
<dd>Enable autologin for the <b>root</b> user on <b>/dev/pts/0</b> (nspawn), <b>/dev/tty1</b> and <b>/dev/hvc0</b>.</dd> 
<dt><b>MakeInitrd=</b>, <b>--make-initrd=</b></dt> 
<dd>Add <b>/etc/initrd-release</b> and <b>/init</b> to the image so that it can be used as an initramfs.</dd> 
<dt><b>Ssh=</b>, <b>--ssh=</b></dt> 
<dd>Specifies whether to install an <b>sshd</b> socket unit and matching service in the final image. Takes one of <b>always</b>, <b>never</b>, <b>auto</b> or <b>runtime</b>. Defaults to <b>auto</b>.</dd>
</dl>
<p>If set to <b>auto</b> and <b>sshd</b> is present in the image and the generator binary <b>systemd-ssh-generator</b> is not present, or if set to <b>always</b>, mkosi will install <b>sshd</b> units in the final image that expose SSH over VSock. If set to <b>never</b>, mkosi will not install these units. If the <b>runtime</b> value is used, mkosi will also not install any units but abort starting <b>mkosi vm</b> if no SSH credentials are configured. When building with this option and running the image using <b>mkosi</b> <b>vm</b>, the <b>mkosi ssh</b> command can be used to connect to the container/VM via SSH. Note that you still have to make sure openssh is installed in the image to make <b>mkosi ssh</b> behave correctly. Run <b>mkosi genkey</b> to automatically generate an X.509 certificate and private key to be used by <b>mkosi</b> to enable SSH access to any virtual machines via <b>mkosi ssh</b>. To access images booted using <b>mkosi boot</b>, use <b>machinectl</b>. Starting with systemd v256, <a href="/docs/linux/man/8-systemd-ssh-generator/">systemd-ssh-generator</a>(8) will automatically provide <b>sshd</b> over VSock when running inside a VM. So if you’re using a recent version of systemd inside a VM, this option is generally not used. You still need openssh installed in the image, and the default setting of <b>--vsock=auto</b> is enough to ensure a VSock is available inside the VM. Note: if the image distro uses SELinux, mkosi’s sshd service will be denied access to the VSock, resulting in failure to connect to it from the host. You will need to either disable SELinux enforcement, or create a custom policy module (e.g. with <b>audit2allow</b>).</p>
<dl> 
<dt><b>SELinuxRelabel=</b>, <b>--selinux-relabel=</b></dt> 
<dd>Specifies whether to relabel files to match the image’s SELinux policy. Takes a boolean value or <b>auto</b>. Defaults to <b>auto</b>. If disabled, files will not relabeled. If enabled, an SELinux policy has to be installed in the image and <b>setfiles</b> has to be available to relabel files. If any errors occur during <b>setfiles</b>, the build will fail. If set to <b>auto</b>, files will be relabeled if mkosi is not building a directory image, an SELinux policy is installed in the image and if <b>setfiles</b> is available. Any errors occurred during <b>setfiles</b> will be ignored.</dd>
</dl>
<p>Note that when running unprivileged, <b>setfiles</b> will fail to set any labels that are not in the host’s SELinux policy. To ensure <b>setfiles</b> succeeds without errors, make sure to run <b>mkosi</b> as root or build from a host system with the same SELinux policy as the image you’re building.</p>
<dl> 
<dt><b>MachineId=</b>, <b>--machine-id=</b></dt> 
<dd>Takes a UUID or the special value <b>random</b>. Sets the machine ID of the image to the specified UUID. If set to <b>random</b>, a random UUID will be written to <b>/etc/machine-id</b>. If not specified explicitly and the file <b>mkosi.machine-id</b> exists in the local directory, the UUID to use is read from it. Otherwise, <b>uninitialized</b> will be written to <b>/etc/machine-id</b>.</dd>
</dl> <h3>[Validation] Section</h3>
<dl> 
<dt><b>SecureBoot=</b>, <b>--secure-boot=</b></dt> 
<dd>Sign <b>systemd-boot</b> (if it is not signed yet) and any generated unified kernel images for UEFI SecureBoot.</dd> 
<dt><b>SecureBootAutoEnroll=</b>, <b>--secure-boot-auto-enroll=</b></dt> 
<dd>Set up automatic enrollment of the secure boot keys in virtual machines as documented in <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) if <b>SecureBoot=</b> is used. Note that <b>systemd-boot</b> will only do automatic secure boot key enrollment in virtual machines starting from systemd v253. To do auto enrollment on systemd v252 or on bare metal machines, write a <b>systemd-boot</b> configuration file to <b>/efi/loader/loader.conf</b> using an extra tree with <b>secure-boot-enroll force</b> or <b>secure-boot-enroll</b> <b>manual</b> in it. Auto enrollment is not supported on systemd versions older than v252. Defaults to <b>yes</b>.</dd> 
<dt><b>SecureBootKey=</b>, <b>--secure-boot-key=</b></dt> 
<dd>Path to the PEM file containing the secret key for signing the UEFI kernel image if <b>SecureBoot=</b> is used and PCR signatures when <b>SignExpectedPcr=</b> is also used. When <b>SecureBootKeySource=</b> is specified, the input type depends on the source.</dd> 
<dt><b>SecureBootCertificate=</b>, <b>--secure-boot-certificate=</b></dt> 
<dd>Path to the X.509 file containing the certificate for the signed UEFI kernel image, if <b>SecureBoot=</b> is used.</dd> 
<dt><b>SecureBootSignTool=</b>, <b>--secure-boot-sign-tool=</b></dt> 
<dd>Tool to use to sign secure boot PE binaries. Takes one of <b>systemd-sbsign</b>, <b>sbsign</b> or <b>auto</b>. Defaults to <b>auto</b>. If set to <b>auto</b>, either <b>systemd-sbsign</b> or <b>sbsign</b> are used if available, with <b>systemd-sbsign</b> being preferred.</dd> 
<dt><b>Verity=</b>, <b>--verity=</b></dt> 
<dd>Whether to enforce or disable verity for extension images. Takes one of <b>signed</b>, <b>hash</b>, <b>defer</b>, <b>auto</b> or a boolean value. If set to <b>signed</b>, a verity key and certificate must be present and the build will fail if we don’t detect any verity partitions in the disk image produced by <b>systemd-repart</b>. If disabled, verity partitions will be excluded from the extension images produced by <b>systemd-repart</b>. If set to <b>hash</b>, <b>mkosi</b> configures <b>systemd-repart</b> to create a verity hash partition, but no signature partition. If set to <b>defer</b>, space for the verity sig partition will be allocated but it will not be populated yet. If set to <b>auto</b> and a verity key and certificate are present, <b>mkosi</b> will pass them to <b>systemd-repart</b> and expects the generated disk image to contain verity partitions, but the build won’t fail if no verity partitions are found in the disk image produced by <b>systemd-repart</b>.</dd>
</dl>
<p>Note that explicitly disabling verity signature and/or hash is not yet implemented for the <b>disk</b> output and only works for extension images at the moment.</p>
<dl> 
<dt><b>VerityKey=</b>, <b>--verity-key=</b></dt> 
<dd>Path to the PEM file containing the secret key for signing the verity signature, if a verity signature partition is added with <b>systemd-repart</b>. When <b>VerityKeySource=</b> is specified, the input type depends on the source.</dd> 
<dt><b>VerityCertificate=</b>, <b>--verity-certificate=</b></dt> 
<dd>Path to the X.509 file containing the certificate for signing the verity signature, if a verity signature partition is added with <b>systemd-repart</b>.</dd> 
<dt><b>SignExpectedPcr=</b>, <b>--sign-expected-pcr=</b></dt> 
<dd>Measure the components of the unified kernel image (UKI) using <b>systemd-measure</b> and embed the PCR signature into the unified kernel image. This option takes a boolean value or the special value <b>auto</b>, which is the default, which is equal to a true value if the <b>systemd-measure</b> binary is in <b>PATH</b>. Depends on <b>SecureBoot=</b> being enabled and key from <b>SecureBootKey=</b>.</dd> 
<dt><b>SignExpectedPcrKey=</b>, <b>--sign-expected-pcr-key=</b></dt> 
<dd>Path to the PEM file containing the secret key for signing the expected PCR signatures. When <b>SignExpectedPcrKeySource=</b> is specified, the input type depends on the source.</dd> 
<dt><b>SignExpectedPcrCertificate=</b>, <b>--sign-expected-pcr-certificate=</b></dt> 
<dd>Path to the X.509 file containing the certificate for signing the expected PCR signatures.</dd> 
<dt><b>SignInitrdPCRs=</b>, <b>--sign-initrd-pcrs=</b></dt> 
<dd>Whether to generate signed PCR policies that can only be satisfied from the initrd. This is required for initialization of NvPCRs. This takes a boolean value or the special value <b>auto</b>, which is the default and is equivalent to a true value if PCR signing is enabled (see <b>SignExpectedPcr=</b>) and the version of <b>ukify</b> is at least v262. Signing is performed with the key that is supplied to <b>SignExpectedPcrKey=</b>.</dd> 
<dt><b>SecureBootKeySource=</b>, <b>--secure-boot-key-source=</b>, <b>VerityKeySource=</b>, <b>--verity-key-source=</b>, <b>SignExpectedPcrKeySource=</b>, <b>--sign-expected-key-source=</b></dt> 
<dd>The source of the corresponding private key, to support OpenSSL engines and providers, e.g. <b>--secure-boot-key-source=engine:pkcs11</b> or <b>--secure-boot-key-source=provider:pkcs11</b>.</dd> 
<dt><b>SecureBootCertificateSource=</b>, <b>--secure-boot-certificate-source=</b>, <b>VerityCertificateSource=</b>, <b>--verity-certificate-source=</b>, <b>SignExpectedPcrCertificateSource=</b>, <b>--sign-expected-certificate-source=</b></dt> 
<dd>The source of the corresponding certificate, to support OpenSSL providers, e.g. <b>--secure-boot-certificate-source=provider:pkcs11</b>. Note that engines are not supported.</dd> 
<dt><b>Passphrase=</b>, <b>--passphrase=</b></dt> 
<dd>Specify the path to a file containing the passphrase to use for LUKS encryption. It should contain the passphrase literally, and not end in a newline character (i.e. in the same format as <b>cryptsetup</b> and <b>/etc/crypttab</b> expect the passphrase files). The file must have an access mode of 0600 or less.</dd>
</dl>
<p>Note that this setting on its own does not enable any encryption. You also have to add one or more partition definition files to <b>mkosi.repart/</b> with <b>Encrypt=key-file</b> to add encrypted partitions to the image.</p>
<dl> 
<dt><b>Checksum=</b>, <b>--checksum=</b></dt> 
<dd>Generate a <b>&lt;output&gt;.SHA256SUMS</b> file of all generated artifacts after the build is complete.</dd> 
<dt><b>Sign=</b>, <b>--sign=</b></dt> 
<dd>Sign the generated <b>SHA256SUMS</b> using <b>gpg</b> after completion.</dd> 
<dt><b>OpenPGPTool=</b>, <b>--openpgp-tool=</b></dt> 
<dd>OpenPGP implementation to use for signing. <b>gpg</b> is the default. Selecting a value different than the default will use the given Stateless OpenPGP (SOP) tool for signing the <b>SHA256SUMS</b> file.</dd>
</dl>
<p>Exemplary choices are <b>sqop</b> and <b>rsop</b>, but any implementation from https://www.openpgp.org/about/sop/ that can be installed locally will work.</p>
<dl> 
<dt><b>Key=</b>, <b>--key=</b></dt> 
<dd>Select the <b>gpg</b> key to use for signing <b>SHA256SUMS</b>. This key must be already present in the <b>gpg</b> keyring.</dd>
</dl> <h3>[Build] Section</h3>
<dl> 
<dt><b>ToolsTree=</b>, <b>--tools-tree=</b></dt> 
<dd>If specified, programs executed by <b>mkosi</b> to build and boot an image are looked up inside the given tree instead of in the host system. Use this option to make image builds more reproducible by always using the same versions of programs to build the final image instead of whatever version is installed on the host system. If this option is not used, but the <b>mkosi.tools/</b> directory is found in the local directory it is automatically used for this purpose with the root directory as target.</dd>
</dl>
<p>The tools tree directory is kept between repeated image builds unless cleaned by calling <b>mkosi clean -f</b>. Note that binaries found in any of the paths configured with <b>ExtraSearchPaths=</b> will be executed with <b>/usr/</b> from the tools tree instead of from the host. If the host distribution or release does not match the tools tree distribution or release respectively, this might result in failures when trying to execute binaries from any of the extra search paths. If set to <b>yes</b>, <b>mkosi</b> will automatically add an extra tools tree image and use it as the tools tree. This image can be further configured using the settings below and with <b>mkosi.tools.conf</b> which can either be a file or directory containing extra configuration for the default tools tree. See the <b>TOOLS TREE</b> section for further details.</p>
<dl> 
<dt><b>ToolsTreeDistribution=</b>, <b>--tools-tree-distribution=</b></dt> 
<dd>Set the distribution to use for the default tools tree. Defaults to the host distribution except if the host (not target) distribution is Ubuntu, which defaults to Debian, and RHEL, CentOS, Alma and Rocky, which default to Fedora, or <b>custom</b> if the distribution of the host is not a supported distribution.</dd> 
<dt><b>ToolsTreeRelease=</b>, <b>--tools-tree-release=</b></dt> 
<dd>Set the distribution release to use for the default tools tree. By default, the hardcoded default release in <b>mkosi</b> for the distribution is used.</dd> 
<dt><b>ToolsTreeProfiles=</b>, <b>--tools-tree-profile=</b></dt> 
<dd>Set the profiles to enable for the default tools tree. Takes a comma-delimited list consisting of <b>devel</b>, <b>misc</b>, <b>package-manager</b> and <b>runtime</b>. By default, all profiles except <b>devel</b> and <b>gui</b> are enabled.</dd>
</dl>
<p>The <b>devel</b> profile contains tools required to build (C/C++) projects. The <b>misc</b> profile contains various useful tools that are handy to have available in scripts. The package manager profile contains package managers and related tools other than those native to the tools tree distribution. The <b>runtime</b> profile contains the tools required to boot images in a systemd-nspawn container or in a virtual machine. The <b>gui</b> profile contains tools required to boot images in a virtual machine with audio and graphics support.</p>
<dl> 
<dt><b>ToolsTreeMirror=</b>, <b>--tools-tree-mirror=</b></dt> 
<dd>Set the mirror to use for the default tools tree. By default, the default mirror for the tools tree distribution is used.</dd> 
<dt><b>ToolsTreeSnapshot=</b>, <b>--tools-tree-snapshot=</b></dt> 
<dd>Same as <b>Snapshot=</b> but for the default tools tree. By default, if the tools tree distribution matches the image’s distribution, the image’s snapshot is used.</dd> 
<dt><b>ToolsTreeRepositories=</b>, <b>--tools-tree-repository=</b></dt> 
<dd>Same as <b>Repositories=</b> but for the default tools tree.</dd> 
<dt><b>ToolsTreeSandboxTrees=</b>, <b>--tools-tree-sandbox-tree=</b></dt> 
<dd>Same as <b>SandboxTrees=</b> but for the default tools tree.</dd> 
<dt><b>ToolsTreePackages=</b>, <b>--tools-tree-package=</b></dt> 
<dd>Extra packages to install into the default tools tree. Takes a comma separated list of package specifications. This option may be used multiple times in which case the specified package lists are combined.</dd> 
<dt><b>ToolsTreePackageDirectories=</b>, <b>--tools-tree-package-directory=</b></dt> 
<dd>Same as <b>PackageDirectories=</b>, but for the default tools tree.</dd> 
<dt><b>ToolsTreeCertificates=</b>, <b>--tools-tree-certificates=</b></dt> 
<dd>Specify whether to use certificates and keys from the tools tree. Enabled by default. If enabled, <b>/etc/pki/ca-trust</b>, <b>/etc/pki/tls</b>, <b>/etc/ssl</b>, <b>/etc/ca-certificates</b>, and <b>/var/lib/ca-certificates</b> from the tools tree are used. Otherwise, these directories are picked up from the host.</dd> 
<dt><b>ExtraSearchPaths=</b>, <b>--extra-search-path=</b></dt> 
<dd>List of colon-separated paths to look for tools in, before using the regular <b>$PATH</b> search path.</dd> 
<dt><b>Incremental=</b>, <b>--incremental=</b>, <b>-i</b></dt> 
<dd>Takes either <b>strict</b> or a boolean value as its argument. Enables incremental build mode. In this mode, a copy of the OS image is created immediately after all OS packages are installed and the prepare scripts have executed but before the <b>mkosi.build</b> scripts are invoked (or anything that happens after it). On subsequent invocations of <b>mkosi</b> with the <b>-i</b> switch this cached image may be used to skip the OS package installation, thus drastically speeding up repetitive build times. Note that while there is some rudimentary cache invalidation, it is definitely not perfect. In order to force a rebuild of the cached image, combine <b>-i</b> with <b>-ff</b> to ensure the cached image is first removed and then re-created.</dd>
</dl>
<p>If set to <b>strict</b>, the build fails if previously built cached image does not exist.</p>
<dl> 
<dt><b>CacheOnly=</b>, <b>--cache-only=</b></dt> 
<dd>Takes one of <b>auto</b>, <b>metadata</b>, <b>always</b> or <b>never</b>. Defaults to <b>auto</b>. If <b>always</b>, the package manager is instructed not to contact the network. This provides a minimal level of reproducibility, as long as the package cache is already fully populated. If set to <b>metadata</b>, the package manager can still download packages, but we won’t sync the repository metadata. If set to <b>auto</b>, the repository metadata is synced when no image has ever been built before, or (and all cached images are invalidated in this case) when every image was previously cached (see <b>Incremental=</b>) and at least one of those caches is now out of date. Packages can be downloaded during the build. If set to <b>never</b>, repository metadata is always synced and packages can be downloaded during the build.</dd> 
<dt><b>SandboxTrees=</b>, <b>--sandbox-tree=</b></dt> 
<dd>Takes a comma-separated list of colon-separated path pairs. The first path of each pair refers to a directory to copy into the mkosi sandbox before executing a tool. The second path of each pair refers to the target directory inside the sandbox. If the second path is not provided, the directory is copied on top of the root directory of the sandbox. The second path is always interpreted as an absolute path. If the <b>mkosi.sandbox/</b> directory is found in the local directory it is used for this purpose with the root directory as target (also see the <b>FILES</b> section below).</dd>
</dl>
<p><b>mkosi</b> will look for the package manager configuration and related files in the configured sandbox trees. Unless specified otherwise, it will use the configuration files from their canonical locations in <b>/usr</b> or <b>/etc</b> in the sandbox trees. For example, it will look for <b>/etc/dnf/dnf.conf</b> in the sandbox trees if <b>dnf</b> is used to install packages.</p>
<dl> 
<dt><b>WorkspaceDirectory=</b>, <b>--workspace-directory=</b></dt> 
<dd>Path to a directory where to store data required temporarily while building the image. This directory should have enough space to store the full OS image, though in most modes the actually used disk space is smaller. If not specified, a subdirectory of <b>$XDG_CACHE_HOME</b> (if set), <b>$CACHE_DIRECTORY</b> (if set), <b>$HOME/.cache</b> (if set) or <b>/var/tmp</b> is used.</dd>
</dl>
<p>The data in this directory is removed automatically after each build. It’s safe to manually remove the contents of this directory should an <b>mkosi</b> invocation be aborted abnormally (for example, due to reboot/power failure).</p>
<dl> 
<dt><b>CacheDirectory=</b>, <b>--cache-directory=</b></dt> 
<dd>Takes a path to a directory to use as the incremental cache directory for the incremental images produced when the <b>Incremental=</b> option is enabled. If this option is not used, but a <b>mkosi.cache/</b> directory is found in the local directory it is automatically used for this purpose.</dd> 
<dt><b>CacheKey=</b>, <b>--cache-key=</b></dt> 
<dd>Specifies the subdirectory within the cache directory where to store the cached image. This may include both the regular specifiers (see <b>Specifiers</b>) and special delayed specifiers, that are expanded after config parsing has finished, instead of during config parsing, which are described below. The default format for this parameter is <b>&amp;d~&amp;r~&amp;a~&amp;I</b>.</dd>
</dl>
<p>The following specifiers may be used:</p>
<table> <tr style="border-bottom-style: solid;"> <td>Specifier</td> <td>Value</td> </tr> <tr> <td><b>&amp;&amp;</b></td> <td><b>&amp;</b> character</td> </tr> <tr> <td><b>&amp;d</b></td> <td><b>Distribution=</b></td> </tr> <tr> <td><b>&amp;r</b></td> <td><b>Release=</b></td> </tr> <tr> <td><b>&amp;a</b></td> <td><b>Architecture=</b></td> </tr> <tr> <td><b>&amp;i</b></td> <td><b>ImageId=</b></td> </tr> <tr> <td><b>&amp;v</b></td> <td><b>ImageVersion=</b></td> </tr> <tr> <td><b>&amp;I</b></td> <td>Subimage name within mkosi.images/ or <b>main</b></td> </tr>
</table><p>Note that all images within a build must have a unique cache key.</p>
<dl> 
<dt><b>PackageCacheDirectory=</b>, <b>--package-cache-dir=</b></dt> 
<dd>Takes a path to a directory to use as the package cache directory for the distribution package manager used. If unset, but a <b>mkosi.pkgcache/</b> directory is found in the local directory it is automatically used for this purpose, otherwise a suitable directory in the user’s home directory or system is used.</dd> 
<dt><b>BuildDirectory=</b>, <b>--build-directory=</b></dt> 
<dd>Takes a path to a directory to use as the build directory for build systems that support out-of-tree builds (such as Meson). The directory used this way is shared between repeated builds, and allows the build system to reuse artifacts (such as object files, executable, ...) generated on previous invocations. The build scripts can find the path to this directory in the <b>$BUILDDIR</b> environment variable. This directory is mounted into the image’s root directory when <b>mkosi-chroot</b> is invoked during execution of the build scripts. If this option is not specified, but a directory <b>mkosi.builddir/</b> exists in the local directory it is automatically used for this purpose (also see the <b>FILES</b> section below).</dd> 
<dt><b>BuildKey=</b>, <b>--build-key=</b></dt> 
<dd>Specifies the subdirectory within the build directory where to store incremental build artifacts. This may include both the regular specifiers (see <b>Specifiers</b>) and special delayed specifiers, that are expanded after config parsing has finished, instead of during config parsing, which are the same delayed specifiers that are supported by <b>CacheKey=</b>. The default format for this parameter is <b>&amp;d~&amp;r~&amp;a</b>.</dd>
</dl>
<p>To disable usage of a build subdirectory completely, assign a literal <b>-</b> to this setting.</p>
<dl> 
<dt><b>UseSubvolumes=</b>, <b>--use-subvolumes=</b></dt> 
<dd>Takes a boolean or <b>auto</b>. Enables or disables use of btrfs subvolumes for directory tree outputs. If enabled, <b>mkosi</b> will create the root directory as a btrfs subvolume and use btrfs subvolume snapshots where possible to copy base or cached trees which is much faster than doing a recursive copy. If explicitly enabled and <b>btrfs</b> is not installed or subvolumes cannot be created, an error is raised. If <b>auto</b>, missing <b>btrfs</b> or failures to create subvolumes are ignored.</dd> 
<dt><b>RepartOffline=</b>, <b>--repart-offline=</b></dt> 
<dd>Specifies whether to build disk images using loopback devices. Enabled by default. When enabled, <b>systemd-repart</b> will not use loopback devices to build disk images. When disabled, <b>systemd-repart</b> will always use loopback devices to build disk images.</dd>
</dl>
<p>Note that when using <b>RepartOffline=no</b>, <b>mkosi</b> cannot run unprivileged and the image build has to be done as the root user outside of any containers and with loopback devices available on the host system. There are currently two known scenarios where <b>RepartOffline=no</b> has to be used. The first is when using <b>Subvolumes=</b> in a repart partition definition file, as subvolumes cannot be created without using loopback devices. The second is when creating a system with SELinux and an XFS root partition. Because <b>mkfs.xfs</b> does not support populating an XFS filesystem with extended attributes, loopback devices have to be used to ensure the SELinux extended attributes end up in the generated XFS filesystem.</p>
<dl> 
<dt><b>History=</b>, <b>--history=</b></dt> 
<dd>Takes a boolean. If enabled, <b>mkosi</b> will write the configuration provided via the CLI for the latest build to the <b>.mkosi-private</b> subdirectory in the directory from which it was invoked. These arguments are then reused as long as the image is not rebuilt to avoid having to specify them over and over again.</dd>
</dl>
<p>To give an example of why this is useful, if you run <b>mkosi -O</b> <b>my-custom-output-dir -f</b> followed by <b>mkosi vm</b>, <b>mkosi</b> will fail saying the image hasn’t been built yet. If you run <b>mkosi -O my-custom-output-dir --history=yes</b> <b>-f</b> followed by <b>mkosi vm</b>, it will boot the image built in the previous step as expected.</p>
<dl> 
<dt><b>BuildSources=</b>, <b>--build-sources=</b></dt> 
<dd>Takes a comma-separated list of colon-separated path pairs. The first path of each pair refers to a directory to mount from the host. The second path of each pair refers to the directory where the source directory should be mounted when running scripts. Every target path is prefixed with <b>/work/src</b> and all build sources are sorted lexicographically by their target before mounting, so that top level paths are mounted first. If not configured explicitly, the current working directory is mounted to <b>/work/src</b>.</dd> 
<dt><b>BuildSourcesEphemeral=</b>, <b>--build-sources-ephemeral=</b></dt> 
<dd>Takes a boolean or the special value <b>buildcache</b>. Disabled by default. Configures whether changes to source directories, the working directory and configured using <b>BuildSources=</b>, are persisted. If enabled, all source directories will be reset to their original state every time after running all scripts of a specific type (except sync scripts).</dd>
</dl>
<p>💥💣💥 If set to <b>buildcache</b> the overlay is not discarded when running build scripts, but saved to the build directory, configured via <b>BuildDirectory=</b>, and will be reused on subsequent runs. The overlay is still discarded for all other scripts. This option can be used to implement more advanced caching of builds, but can lead to unexpected states of the source directory. When using this option, a build directory must be configured. 💥💣💥</p>
<dl> 
<dt><b>Environment=</b>, <b>--environment=</b></dt> 
<dd>Adds variables to the environment that package managers and the prepare/build/postinstall/finalize scripts are executed with. Takes a space-separated list of variable assignments or just variable names. In the latter case, the values of those variables will be passed through from the environment in which <b>mkosi</b> was invoked. This option may be specified more than once, in which case all listed variables will be set. If the same variable is set twice, the later setting overrides the earlier one.</dd> 
<dt><b>EnvironmentFiles=</b>, <b>--env-file=</b></dt> 
<dd>Takes a comma-separated list of paths to files that contain environment variable definitions to be added to the scripting environment. Uses <b>mkosi.env</b> if it is found in the local directory. The variables are first read from <b>mkosi.env</b> if it exists, then from the given list of files and then from the <b>Environment=</b> settings.</dd> 
<dt><b>WithTests=</b>, <b>--with-tests=</b>, <b>-T</b></dt> 
<dd>If set to false (or when the command-line option is used), the <b>$WITH_TESTS</b> environment variable is set to <b>0</b> when the <b>mkosi.build</b> scripts are invoked. This is supposed to be used by the build scripts to bypass any unit or integration tests that are normally run during the source build process. Note that this option has no effect unless the <b>mkosi.build</b> build scripts honor it.</dd> 
<dt><b>WithNetwork=</b>, <b>--with-network=</b></dt> 
<dd>When true, enables network connectivity while the build scripts <b>mkosi.build</b> are invoked. By default, the build scripts run with networking turned off. The <b>$WITH_NETWORK</b> environment variable is passed to the <b>mkosi.build</b> build scripts indicating whether the build is done with or without network.</dd> 
<dt><b>ProxyUrl=</b>, <b>--proxy-url=</b></dt> 
<dd>Configure a proxy to be used for all outgoing network connections. Various tools that <b>mkosi</b> invokes and for which the proxy can be configured are configured to use this proxy. <b>mkosi</b> also sets various well-known environment variables to specify the proxy to use for any programs it invokes that may need internet access.</dd> 
<dt><b>ProxyExclude=</b>, <b>--proxy-exclude=</b></dt> 
<dd>Configure hostnames for which requests should not go through the proxy. Takes a comma-separated list of hostnames.</dd> 
<dt><b>ProxyPeerCertificate=</b>, <b>--proxy-peer-certificate=</b></dt> 
<dd>Configure a file containing certificates used to verify the proxy. Defaults to the system-wide certificate store.</dd>
</dl>
<p>Currently, setting a proxy peer certificate is only supported when <b>dnf</b> or <b>dnf5</b> is used to build the image.</p>
<dl> 
<dt><b>ProxyClientCertificate=</b>, <b>--proxy-client-certificate=</b></dt> 
<dd>Configure a file containing the certificate used to authenticate the client with the proxy.</dd>
</dl>
<p>Currently, setting a proxy client certificate is only supported when <b>dnf</b> or <b>dnf5</b> is used to build the image.</p>
<dl> 
<dt><b>ProxyClientKey=</b>, <b>--proxy-client-key=</b></dt> 
<dd>Configure a file containing the private key used to authenticate the client with the proxy. Defaults to the proxy client certificate if one is provided.</dd>
</dl>
<p>Currently, setting a proxy client key is only supported when <b>dnf</b> or <b>dnf5</b> is used to build the image.</p>
<dl> 
<dt><b>MakeScriptsExecutable=</b>, <b>--make-scripts-executable=</b></dt> 
<dd>If one of the hook scripts (see <b>SCRIPTS</b> section) is not marked as executable, attempt to chmod it instead of failing outright. Defaults to <b>no</b>.</dd> 
<dt><b>ForeignUIDRange=</b>, <b>--foreign-uid-range=</b></dt> 
<dd>If enabled, directory images will be owned by the foreign UID range on disk instead of the user’s UID.</dd>
</dl>
<p>Enabling this option is required to use directory images with <b>mkosi</b> <b>shell</b>, <b>mkosi boot</b> and <b>mkosi vm</b>. systemd-nsresourced and systemd-mountfsd v260 or newer are required on the host to make use of this option.</p> <h3>[Runtime] Section (previously known as the [Host] section)</h3>
<dl> 
<dt><b>NSpawnSettings=</b>, <b>--settings=</b></dt> 
<dd>Specifies a <b>.nspawn</b> settings file for <b>systemd-nspawn</b> to use in the <b>boot</b> and <b>shell</b> verbs, and to place next to the generated image file. This is useful to configure the <b>systemd-nspawn</b> environment when the image is run. If this setting is not used but an <b>mkosi.nspawn</b> file found in the local directory it is automatically used for this purpose.</dd> 
<dt><b>VirtualMachineMonitor=</b>, <b>--vmm=</b></dt> 
<dd>Configures the virtual machine monitor to use. Takes one of <b>qemu</b> or <b>vmspawn</b>. Defaults to <b>qemu</b>.</dd>
</dl>
<p>When set to <b>qemu</b>, the image is booted with <b>qemu</b>. Most output formats can be booted in <b>qemu</b>. Any arguments specified after the verb are appended to the <b>qemu</b> invocation and are interpreted as extra <b>qemu</b> command line arguments. When set to <b>vmspawn</b>, <b>systemd-vmspawn</b> is used to boot up the image, <b>vmspawn</b> only supports disk and directory type images. Any arguments specified after the verb are appended to the <b>systemd-vmspawn</b> invocation and are interpreted as extra vmspawn options and extra kernel command line arguments.</p>
<dl> 
<dt><b>Console=</b>, <b>--console=</b></dt> 
<dd>Configures how to set up the console of the VM. Takes one of <b>interactive</b>, <b>read-only</b>, <b>native</b>, <b>gui</b>, or <b>headless</b>. Defaults to <b>interactive</b>. <b>interactive</b> provides an interactive terminal interface to the VM. <b>read-only</b> is similar, but is strictly read-only, i.e. does not accept any input from the user. <b>native</b> also provides a TTY-based interface, but uses <b>qemu</b>’s native implementation (which means the <b>qemu</b> monitor is available). <b>gui</b> shows the <b>qemu</b> graphical UI. <b>headless</b> runs the VM without any console attached, useful for fully automated or scripted VM usage. <b>headless</b> is only supported by the <b>qemu</b> verb.</dd> 
<dt><b>CPUs=</b>, <b>--cpus=</b></dt> 
<dd>Configures the number of CPU cores to assign to the guest when booting a virtual machine. Defaults to <b>2</b>.</dd>
</dl>
<p>When set to <b>0</b>, the number of CPUs available to the <b>mkosi</b> process will be used.</p>
<dl> 
<dt><b>RAM=</b>, <b>--ram=</b></dt> 
<dd>Configures the amount of RAM assigned to the guest when booting a virtual machine. Defaults to <b>2G</b>.</dd> 
<dt><b>MaxMem=</b>, <b>--maxmem=</b></dt> 
<dd>Configures the maximum amount of memory the guest may deploy in total (RAM + hotplug memory devices). Defaults to the amount of RAM configured.</dd> 
<dt><b>KVM=</b>, <b>--kvm=</b></dt> 
<dd>Configures whether KVM acceleration should be used when booting a virtual machine. Takes a boolean value or <b>auto</b>. Defaults to <b>auto</b>.</dd> 
<dt><b>CXL=</b>, <b>--cxl=</b></dt> 
<dd>Configures whether CXL devices are enabled for a given machine. Only valid if the architecture supports cxl. Takes a boolean value. Defaults to <b>false</b>.</dd> 
<dt><b>VSock=</b>, <b>--vsock=</b></dt> 
<dd>Configures whether to provision a vsock when booting a virtual machine. Takes a boolean value or <b>auto</b>. Defaults to <b>auto</b>.</dd> 
<dt><b>VSockCID=</b>, <b>--vsock-cid=</b></dt> 
<dd>Configures the vsock connection ID to use when booting a virtual machine. Takes a number in the interval <b>[3, 0xFFFFFFFF)</b> or <b>hash</b> or <b>auto</b>. Defaults to <b>auto</b>. When set to <b>hash</b>, the connection ID will be derived from the full path to the image. When set to <b>auto</b>, <b>mkosi</b> will try to find a free connection ID automatically. Otherwise, the provided number will be used as is.</dd> 
<dt><b>TPM=</b>, <b>--tpm=</b></dt> 
<dd>Configure whether to use a virtual TPM when booting a virtual machine. Takes a boolean value or <b>auto</b>. Defaults to <b>auto</b>.</dd> 
<dt><b>Removable=</b>, <b>--removable=</b></dt> 
<dd>Configures whether to attach the image as a removable device when booting a virtual machine. Takes a boolean value. Defaults to <b>no</b>. When enabled, the root disk is always attached as a SCSI device regardless of the <b>DiskType=</b> setting.</dd> 
<dt><b>DiskType=</b>, <b>--disk-type=</b></dt> 
<dd>Configures the disk type to use for the root disk when booting a virtual machine. Takes one of <b>virtio-blk</b>, <b>virtio-scsi</b>, <b>nvme</b>, or <b>scsi-cd</b>. Defaults to <b>virtio-blk</b>. Use <b>scsi-cd</b> to attach the image as a CD-ROM drive, which is useful for booting El Torito ISO images.</dd> 
<dt><b>Firmware=</b>, <b>--firmware=</b></dt> 
<dd>Configures the virtual machine firmware to use. Takes one of <b>uefi</b>, <b>uefi-secure-boot</b>, <b>linux</b>, <b>linux-noinitrd</b> or <b>auto</b>. Defaults to <b>auto</b>. When set to <b>uefi</b>, the OVMF firmware without secure boot support is used. When set to <b>uefi-secure-boot</b>, the OVMF firmware with secure boot support is used. When set to <b>linux</b>, direct kernel boot is used. See the <b>Linux=</b> option for more details on which kernel image is used with direct kernel boot. <b>linux-noinitrd</b> is identical to <b>linux</b> except that no initrd is used. When set to <b>auto</b>, <b>uefi-secure-boot</b> is used if possible and <b>linux</b> otherwise.</dd> 
<dt><b>FirmwareVariables=</b>, <b>--firmware-variables=</b></dt> 
<dd>Configures the path to the virtual machine firmware variables file to use. Currently, this option is only taken into account when the <b>uefi</b> or <b>uefi-secure-boot</b> firmware is used. If not specified, <b>mkosi</b> will search for the default variables file and use that instead.</dd>
</dl>
<p>When set to <b>microsoft</b>, a firmware variables file with the Microsoft secure boot certificates already enrolled will be used. When set to <b>microsoft-mok</b>, a firmware variables file with the Microsoft secure boot certificates already enrolled will be extended with a <b>MokList</b> variable containing the secure boot certificate from <b>SecureBootCertificate=</b>. This is intended to be used together with shim binaries signed by the distribution and locally signed EFI binaries. When set to <b>custom</b>, the secure boot certificate from <b>SecureBootCertificate=</b> will be enrolled into the default firmware variables file. <b>virt-fw-vars</b> from the <a href="https://gitlab.com/kraxel/virt-firmware">virt-firmware</a> project can be used to customize OVMF variable files.</p>
<dl> 
<dt><b>Linux=</b>, <b>--linux=</b></dt> 
<dd>Set the kernel image to use for <b>qemu</b> direct kernel boot. If not specified, <b>mkosi</b> will use the kernel provided via the command line (<b>-kernel</b> option) or the latest kernel that was installed into the image (or fail if no kernel was installed into the image).</dd>
</dl>
<p>Note that when the <b>cpio</b> output format is used, direct kernel boot is used regardless of the configured firmware. Depending on the configured firmware, <b>qemu</b> might boot the kernel itself or using the configured firmware. This setting may include both the regular specifiers (see <b>Specifiers</b>) and special delayed specifiers, that are expanded after config parsing has finished, instead of during config parsing, which are described below. The following specifiers may be used:</p>
<table> <tr style="border-bottom-style: solid;"> <td>Specifier</td> <td>Value</td> </tr> <tr> <td><b>&amp;&amp;</b></td> <td><b>&amp;</b> character</td> </tr> <tr> <td><b>&amp;b</b></td> <td>The final build directory (including subdirectory)</td> </tr>
</table> <dl> 
<dt><b>Drives=</b>, <b>--drive=</b></dt> 
<dd>Add a drive. Takes a colon-delimited string of format <b>&lt;id&gt;:&lt;size&gt;[:&lt;directory&gt;[:&lt;options&gt;[:&lt;file-id&gt;[:&lt;flags&gt;]]]]</b>. <b>id</b> specifies the ID assigned to the drive. This can be used as the <b>drive=</b> property in various <b>qemu</b> devices. <b>size</b> specifies the size of the drive. This takes a size in bytes. Additionally, the suffixes <b>K</b>, <b>M</b> and <b>G</b> can be used to specify a size in kilobytes, megabytes and gigabytes respectively. <b>directory</b> optionally specifies the directory in which to create the file backing the drive. If unset, the file will be created under <b>/var/tmp</b>. <b>options</b> optionally specifies extra comma-delimited properties which are passed verbatim to <b>qemu</b>’s <b>-blockdev</b> option. <b>file-id</b> specifies the ID of the file backing the drive. If unset, this defaults to the drive ID. Drives with the same file ID will share the backing file. The directory and size of the file will be determined from the first drive with a given file ID. <b>flags</b> takes a comma-separated list of drive flags which currently only supports <b>persist</b>. <b>persist</b> determines whether the drive will be persisted across <b>qemu</b> invocations. The files backing the drives will be created with the schema <b>/&lt;directory&gt;/mkosi-drive-&lt;machine-or-image-name&gt;-&lt;file-id&gt;</b>. You can skip values by setting them to the empty string, specifying e.g. <b>myfs:1G::::persist</b> will create a persistent drive under <b>/var/tmp/mkosi-drive-main-myfs</b>.</dd>
</dl>
<p><b>Example usage:</b></p><dl> 
 
<dd> <pre><b>[Runtime]</b>
Drives=btrfs:10G
       ext4:20G
QemuArgs=-device nvme,serial=btrfs,drive=btrfs
         -device nvme,serial=ext4,drive=ext4
    </pre> </dd>
</dl> <dl> 
<dt><b>QemuArgs=</b></dt> 
<dd>Space-delimited list of additional arguments to pass when invoking <b>qemu</b>.</dd> 
<dt><b>Ephemeral=</b>, <b>--ephemeral=</b></dt> 
<dd>When used with the <b>shell</b>, <b>boot</b>, or <b>vm</b> verbs, this option runs the specified verb on a temporary snapshot of the output image that is removed immediately when the container terminates. Taking the temporary snapshot is more efficient on file systems that support reflinks natively (<b>btrfs</b> or <b>xfs</b>) than on more traditional file systems that do not (ext4).</dd> 
<dt><b>Credentials=</b>, <b>--credential=</b></dt> 
<dd>Set credentials to be passed to <b>systemd-nspawn</b> or the virtual machine respectively when <b>mkosi shell/boot</b> or <b>mkosi</b> <b>vm</b> are used. This option takes a space separated list of values which can be either key=value pairs or paths. If a path is provided, if it is a file, the credential name will be the name of the file. If the file is executable, the credential value will be the output of executing the file. Otherwise, the credential value will be the contents of the file. If the path is a directory, the same logic applies to each file in the directory.</dd>
</dl>
<p>Note that values will only be treated as paths if they do not contain the delimiter (<b>=</b>).</p>
<dl> 
<dt><b>KernelCommandLineExtra=</b>, <b>--kernel-command-line-extra=</b></dt> 
<dd>Set extra kernel command line entries that are appended to the kernel command line at runtime when booting the image. When booting in a container, these are passed as extra arguments to systemd. When booting in a VM, these are appended to the kernel command line via the SMBIOS io.systemd.stub.kernel-cmdline-extra OEM string. This will only be picked up by <b>systemd-boot</b> and <b>systemd-stub</b> versions newer than or equal to v254.</dd> 
<dt><b>RuntimeTrees=</b>, <b>--runtime-tree=</b></dt> 
<dd>Takes a colon-separated pair of paths. The first path refers to a directory to mount into any machine (container or VM) started by mkosi. The second path refers to the target directory inside the machine. If the second path is not provided, the directory is mounted at <b>/root/src</b> in the machine. If the second path is relative, it is interpreted relative to <b>/root/src</b> in the machine.</dd>
</dl>
<p>For each mounted directory, the uid and gid of the user running mkosi are mapped to the root user in the machine. This means that all the files and directories will appear as if they’re owned by root in the machine, and all new files and directories created by root in the machine in these directories will be owned by the user running mkosi on the host. Note that when using <b>mkosi vm</b> with this feature systemd v254 or newer has to be installed in the image.</p>
<dl> 
<dt><b>RuntimeSize=</b>, <b>--runtime-size=</b></dt> 
<dd>If specified, disk images are grown to the specified size when they’re booted with <b>mkosi boot</b> or <b>mkosi vm</b>. Takes a size in bytes. Additionally, the suffixes <b>K</b>, <b>M</b> and <b>G</b> can be used to specify a size in kilobytes, megabytes and gigabytes respectively.</dd> 
<dt><b>RuntimeNetwork=</b>, <b>--runtime-network=</b></dt> 
<dd>Takes one of <b>user</b>, <b>interface</b> or <b>none</b>. Defaults to <b>user</b>. Specifies the networking to set up when booting the image. <b>user</b> sets up usermode networking. <b>interface</b> sets up a virtual network connection between the host and the image. This translates to a veth interface for <b>mkosi shell</b> and <b>mkosi boot</b> and a tap interface for <b>mkosi vm</b> and <b>mkosi vmspawn</b>.</dd>
</dl>
<p>Note that when using <b>interface</b>, <b>mkosi</b> does not automatically configure the host interface. It is expected that a recent version of <b>systemd-networkd</b> is running on the host which will automatically configure the host interface of the link.</p>
<dl> 
<dt><b>RuntimeBuildSources=</b>, <b>--runtime-build-sources=</b></dt> 
<dd>Mount the build sources configured with <b>BuildSources=</b> and the build directory (if one is configured) to the same locations in <b>/work</b> that they were mounted to when running the build script when using <b>mkosi boot</b> or <b>mkosi vm</b>.</dd> 
<dt><b>BindUser=</b>, <b>--bind-user=</b></dt> 
<dd>Bind the home directory of the current user into the container/vm. Takes a boolean. Disabled by default.</dd> 
<dt><b>SshKey=</b>, <b>--ssh-key=</b></dt> 
<dd>Path to the X.509 private key in PEM format to use to connect to a virtual machine started with <b>mkosi vm</b> and built with the <b>Ssh=</b> option enabled (or with <b>systemd-ssh-generator</b> installed) via the <b>mkosi ssh</b> command. If not configured and <b>mkosi.key</b> exists in the working directory, it will automatically be used for this purpose. Run <b>mkosi genkey</b> to automatically generate a key in <b>mkosi.key</b>.</dd> 
<dt><b>SshCertificate=</b>, <b>--ssh-certificate=</b></dt> 
<dd>Path to the X.509 certificate in PEM format to provision as the SSH public key in virtual machines started with <b>mkosi vm</b>. If not configured and <b>mkosi.crt</b> exists in the working directory, it will automatically be used for this purpose. Run <b>mkosi genkey</b> to automatically generate a certificate in <b>mkosi.crt</b>.</dd> 
<dt><b>Machine=</b>, <b>--machine=</b></dt> 
<dd>Specify the machine name to use when booting the image. Can also be used to refer to a specific image when SSH-ing into an image (e.g. <b>mkosi --image=myimage ssh</b>).</dd>
</dl>
<p>Note that <b>Ephemeral=</b> has to be enabled to start multiple instances of the same image. Defaults to the current working directory name.</p>
<dl> 
<dt><b>Register=</b>, <b>--register=</b></dt> 
<dd>Takes a boolean value or <b>auto</b>. Specifies whether to register the vm/container with systemd-machined. If enabled, mkosi will fail if it can’t register the vm/container with systemd-machined. If disabled, mkosi will not register the vm/container with systemd-machined. If <b>auto</b>, mkosi will register the vm/container with systemd-machined if it is available. Defaults to <b>auto</b>.</dd>
</dl>
<p>Note that mkosi will try to register the machine with systemd-machined in the user session. systemd v259 or newer is required to have systemd-machined be available in user sessions.</p>
<dl> 
<dt><b>ForwardJournal=</b>, <b>--forward-journal=</b></dt> 
<dd>Specify the path to which journal logs from containers and virtual machines should be forwarded. If the path has the <b>.journal</b> extension, it is interpreted as a file to which the journal should be written. Otherwise, the path is interpreted as a directory to which the journal should be written.</dd>
</dl>
<p>Note that systemd v256 or newer is required in the virtual machine for log forwarding to work. Note that if a path with the <b>.journal</b> extension is given, the journal size is limited to <b>4G</b>. Configure an output directory instead of file if your workload produces more than <b>4G</b> worth of journal data.</p>
<dl> 
<dt><b>StorageTargetMode=</b>, <b>--storage-target-mode=</b></dt> 
<dd>Specifies whether the <b>serve</b> verb should start <b>systemd-storagetm</b> to serve disk images over NVME-TCP. Takes a boolean value or <b>auto</b>. If enabled, systemd-storagetm is always started and mkosi will fail if it cannot start systemd-storagetm. If disabled, systemd-storagetm is never started. If <b>auto</b>, systemd-storagetm will be started if a disk image is being built, the systemd-storagetm binary is found and <b>mkosi</b> <b>serve</b> is being invoked as the root user.</dd> 
<dt><b>SysupdateDirectory=</b>, <b>--sysupdate-directory=</b></dt> 
<dd>Path to a directory containing systemd-sysupdate transfer definition files that are used by <b>mkosi sysupdate</b>. If <b>mkosi.sysupdate/</b> exists in the local directory, it will be used for this purpose as well.</dd>
</dl>
<p>Note that <b>mkosi sysupdate</b> invokes <b>systemd-sysupdate</b> with <b>--transfer-source=</b> set to the <b>mkosi</b> output directory. To make use of this in a transfer definition file, set <b>PathRelativeTo=explicit</b> to have the <b>Path=</b> setting for the transfer source be interpreted relative to the <b>mkosi</b> output directory. Generally, configuring <b>PathRelativeTo=explicit</b> and <b>Path=/</b> for the transfer source is sufficient for the match pattern to be interpreted relative to the <b>mkosi</b> output directory.</p> <h3>[Match] Section</h3>
<dl> 
<dt><b>Profiles=</b></dt> 
<dd>Matches against the configured profiles.</dd> 
<dt><b>Distribution=</b></dt> 
<dd>Matches against the configured distribution.</dd> 
<dt><b>Release=</b></dt> 
<dd>Matches against the configured distribution release. If this condition is used and no distribution has been explicitly configured yet, the host distribution and release are used.</dd> 
<dt><b>Architecture=</b></dt> 
<dd>Matches against the configured architecture. If this condition is used and no architecture has been explicitly configured yet, the host architecture is used.</dd>
</dl>
<p><b>Architecture=uefi</b> can be used to match against any architecture that supports UEFI.</p>
<dl> 
<dt><b>Repositories=</b></dt> 
<dd>Matches against repositories enabled with the <b>Repositories=</b> setting. Takes a single repository name.</dd> 
<dt><b>OutputFormat=</b></dt> 
<dd>Matches against the configured value for <b>OutputFormat=</b>.</dd> 
<dt><b>PathExists=</b></dt> 
<dd>This condition is satisfied if the given path exists. Relative paths are interpreted relative to the parent directory of the config file that the condition is read from.</dd> 
<dt><b>ImageId=</b></dt> 
<dd>Matches against the configured image ID, supporting globs. If this condition is used and no image ID has been explicitly configured yet, this condition fails.</dd> 
<dt><b>ImageVersion=</b></dt> 
<dd>Matches against the configured image version. Image versions can be prepended by the operators <b>==</b>, <b>!=</b>, <b>&gt;=</b>, <b>&lt;=</b>, <b>&lt;</b>, <b>&gt;</b> for rich version comparisons according to the UAPI group version format specification. If no operator is prepended, the equality operator is assumed by default. If this condition is used and no image version has been explicitly configured yet, this condition fails.</dd> 
<dt><b>Bootable=</b></dt> 
<dd>Matches against the configured value for the <b>Bootable=</b> feature. Takes a boolean value or <b>auto</b>.</dd> 
<dt><b>Bootloader=</b></dt> 
<dd>Matches against the configured value for <b>Bootloader=</b>.</dd> 
<dt><b>Format=</b></dt> 
<dd>Matches against the configured value for the <b>Format=</b> option. Takes an output format (see the <b>Format=</b> option).</dd> 
<dt><b>SystemdVersion=</b></dt> 
<dd>Matches against the systemd version on the host (as reported by <b>systemctl --version</b>). Values can be prepended by the operators <b>==</b>, <b>!=</b>, <b>&gt;=</b>, <b>&lt;=</b>, <b>&lt;</b>, <b>&gt;</b> for rich version comparisons according to the UAPI group version format specification. If no operator is prepended, the equality operator is assumed by default.</dd> 
<dt><b>BuildSources=</b></dt> 
<dd>Takes a build source target path (see <b>BuildSources=</b>). This match is satisfied if any of the configured build sources uses this target path. For example, if we have a <b>mkosi.conf</b> file containing:</dd>
<dd> <pre><b>[Build]</b>
BuildSources=../abc/qed:kernel
    </pre> and a drop-in containing:</dd> 
 
<dd> <pre><b>[Match]</b>
BuildSources=kernel
    </pre> The drop-in will be included. Any absolute paths passed to this setting are interpreted relative to the current working directory.</dd></dl> <dl> 
<dt><b>HostArchitecture=</b></dt> 
<dd>Matches against the host’s native architecture. See the <b>Architecture=</b> setting for a list of possible values.</dd> 
<dt><b>ToolsTreeDistribution=</b></dt> 
<dd>Matches against the configured tools tree distribution.</dd> 
<dt><b>ToolsTreeRelease=</b></dt> 
<dd>Matches against the configured tools tree release.</dd> 
<dt><b>Environment=</b></dt> 
<dd>Matches against a specific key/value pair configured with <b>Environment=</b>. If no value is provided, check if the given key is in the environment regardless of which value it has.</dd> 
<dt><b>Image=</b></dt> 
<dd>Match against the current (sub)image name. The name of a subimage is its name in <b>mkosi.images/</b> (without any <b>.conf</b> suffix). The name of the top level image is <b>main</b>. The main use case is to allow having a shared config that can be included by both the top level image and subimages by gating the universal settings behind a <b>Image=main</b> match.</dd>
</dl>
<p>This table shows which matchers support globs, rich comparisons and the default value that is matched against if no value has been configured at the time the config file is read:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Matcher</td> <td>Globs</td> <td>Rich Comparisons</td> <td>Default</td> </tr> <tr> <td><b>Profiles=</b></td> <td>no</td> <td>no</td> <td>match fails</td> </tr> <tr> <td><b>Distribution=</b></td> <td>no</td> <td>no</td> <td>match host distribution</td> </tr> <tr> <td><b>Release=</b></td> <td>no</td> <td>no</td> <td>match host release</td> </tr> <tr> <td><b>Architecture=</b></td> <td>no</td> <td>no</td> <td>match host architecture</td> </tr> <tr> <td><b>PathExists=</b></td> <td>no</td> <td>no</td> <td>n/a</td> </tr> <tr> <td><b>ImageId=</b></td> <td>yes</td> <td>no</td> <td>match fails</td> </tr> <tr> <td><b>ImageVersion=</b></td> <td>no</td> <td>yes</td> <td>match fails</td> </tr> <tr> <td><b>Bootable=</b></td> <td>no</td> <td>no</td> <td>match auto feature</td> </tr> <tr> <td><b>Format=</b></td> <td>no</td> <td>no</td> <td>match default format</td> </tr> <tr> <td><b>SystemdVersion=</b></td> <td>no</td> <td>yes</td> <td>n/a</td> </tr> <tr> <td><b>BuildSources=</b></td> <td>no</td> <td>no</td> <td>match fails</td> </tr> <tr> <td><b>HostArchitecture=</b></td> <td>no</td> <td>no</td> <td>n/a</td> </tr> <tr> <td><b>ToolsTreeDistribution=</b></td> <td>no</td> <td>no</td> <td>match the fallback tools tree distribution (see <b>ToolsTreeDistribution=</b> in <b>[Build]</b>)</td> </tr> <tr> <td><b>ToolsTreeRelease=</b></td> <td>no</td> <td>no</td> <td>match default tools tree release</td> </tr> <tr> <td><b>Environment=</b></td> <td>no</td> <td>no</td> <td>n/a</td> </tr> <tr> <td><b>Image=</b></td> <td>no</td> <td>no</td> <td>n/a</td> </tr>
</table> <h3>[Include]</h3>
<dl> 
<dt><b>Include=</b>, <b>--include=</b>, <b>-I</b></dt> 
<dd>Include extra configuration from the given file or directory. The extra configuration is included immediately after parsing the setting, except when used on the command line, in which case the extra configuration is included after parsing all command line arguments.</dd>
</dl>
<p>Note that each path containing extra configuration is only parsed once, even if included more than once with <b>Include=</b>. The builtin configs for the <b>mkosi</b> default initrd, default tools tree, default virtual machine image and default UKI addon can be included by including the literal value <b>mkosi-initrd</b>, <b>mkosi-tools</b>, <b>mkosi-vm</b> or <b>mkosi-addon</b> respectively. Note: Include names starting with either of the literals <b>mkosi-</b> or <b>contrib-</b> are reserved for use by <b>mkosi</b> itself.</p> <h3>[Config] Section</h3>
<dl> 
<dt><b>Profiles=</b>, <b>--profile=</b></dt> 
<dd>Select the given profiles. A profile is a configuration file or directory in the <b>mkosi.profiles/</b> directory. The configuration files and directories of each profile are included after parsing the <b>mkosi.conf.d/*.conf</b> drop in configuration.</dd> 
<dt><b>Dependencies=</b>, <b>--dependency=</b></dt> 
<dd>The images that this image depends on specified as a comma-separated list. All images configured in this option will be built before this image.</dd>
</dl>
<p>When this setting is specified for the “main” image, it specifies which subimages should be built. See the <b>BUILDING MULTIPLE IMAGES</b> section for more information.</p>
<dl> 
<dt><b>MinimumVersion=</b>, <b>--minimum-version=</b></dt> 
<dd>The minimum <b>mkosi</b> version required to build this configuration. If specified multiple times, the highest specified version is used.</dd>
</dl>
<p>The minimum version can also be specified as a git commit hash when prefixed with <b>commit:</b>, in which case mkosi must be executed from a git checkout and the specified git commit hash must be an ancestor of the currently checked out git commit in the repository that mkosi is being executed from.</p>
<dl> 
<dt><b>ConfigureScripts=</b>, <b>--configure-script=</b></dt> 
<dd>Takes a comma-separated list of paths to executables that are used as the configure scripts for this image. Glob patterns are supported and matching paths are sorted alphabetically. See the <b>SCRIPTS</b> section for more information.</dd> 
<dt><b>PassEnvironment=</b>, <b>--pass-environment=</b></dt> 
<dd>Takes a list of environment variable names separated by spaces. When building multiple images, pass the listed environment variables to each individual subimage as if they were “universal” settings. See the <b>BUILDING MULTIPLE IMAGES</b> section for more information.</dd>
</dl> <h3>[UKIProfile] Section</h3>
<p>The <b>UKIProfile</b> section can be used in UKI profile config files which are passed to the <b>UnifiedKernelImageProfiles=</b> setting. The following settings can be specified in the <b>UKIProfile</b> section:</p>
<dl> 
<dt><b>Profile=</b></dt> 
<dd>The contents of the <b>.profile</b> section of the UKI profile. Takes a list of key/value pairs separated by <b>=</b>. The <b>ID=</b> key must be specified. See the UKI <a href="https://uapi-group.org/specifications/specs/unified_kernel_image/#multi-profile-ukis">specification</a> for a full list of possible keys.</dd> 
<dt><b>Cmdline=</b></dt> 
<dd>Extra kernel command line options for the UKI profile. Takes a space delimited list of extra kernel command line arguments. Note that the final <b>.cmdline</b> section will the combination of the base <b>.cmdline</b> section and the extra kernel command line arguments specified with this setting.</dd> 
<dt><b>SignExpectedPcr=</b></dt> 
<dd>Sign expected PCR measurements for this UKI profile. Takes a boolean. Enabled by default.</dd>
</dl> <h3>Specifiers</h3>
<p>The current value of various settings can be accessed when parsing configuration files by using specifiers. To write a literal <b>%</b> character in a configuration file without treating it as a specifier, use <b>%%</b>. The following specifiers are understood:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Setting</td> <td>Specifier</td> </tr> <tr> <td><b>Distribution=</b></td> <td><b>%d</b></td> </tr> <tr> <td><b>Release=</b></td> <td><b>%r</b></td> </tr> <tr> <td><b>Architecture=</b></td> <td><b>%a</b></td> </tr> <tr> <td><b>Format=</b></td> <td><b>%t</b></td> </tr> <tr> <td><b>Output=</b></td> <td><b>%o</b></td> </tr> <tr> <td><b>OutputDirectory=</b></td> <td><b>%O</b></td> </tr> <tr> <td><b>ImageId=</b></td> <td><b>%i</b></td> </tr> <tr> <td><b>ImageVersion=</b></td> <td><b>%v</b></td> </tr>
</table>
<p>There are also specifiers that are independent of settings:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Specifier</td> <td>Value</td> </tr> <tr> <td><b>%C</b></td> <td>Parent directory of current config file</td> </tr> <tr> <td><b>%P</b></td> <td>Current working directory</td> </tr> <tr> <td><b>%D</b></td> <td>Directory that <b>mkosi</b> was invoked in</td> </tr> <tr> <td><b>%I</b></td> <td>Name of the current subimage in <b>mkosi.images</b></td> </tr>
</table>
<p>Finally, there are specifiers that are derived from a setting:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Specifier</td> <td>Value</td> </tr> <tr> <td><b>%F</b></td> <td>The default filesystem of the configured distribution</td> </tr>
</table>
<p>Note that the current working directory changes as <b>mkosi</b> parses its configuration. Specifically, each time <b>mkosi</b> parses a directory containing a <b>mkosi.conf</b> file, <b>mkosi</b> changes its working directory to that directory.</p>
<p>Note that the directory that <b>mkosi</b> was invoked in is influenced by the <b>--directory=</b> command line argument.</p>
<p>The following table shows example values for the directory specifiers listed above:</p>

<table> <tr style="border-bottom-style: solid;"> <td></td> <td><b>$D/mkosi.conf</b></td> <td><b>$D/mkosi.conf.d/abc/abc.conf</b></td> <td><b>$D/mkosi.conf.d/abc/mkosi.conf</b></td> </tr> <tr> <td><b>%C</b></td> <td><b>$D</b></td> <td><b>$D/mkosi.conf.d</b></td> <td><b>$D/mkosi.conf.d/abc</b></td> </tr> <tr> <td><b>%P</b></td> <td><b>$D</b></td> <td><b>$D</b></td> <td><b>$D/mkosi.conf.d/abc</b></td> </tr> <tr> <td><b>%D</b></td> <td><b>$D</b></td> <td><b>$D</b></td> <td><b>$D</b></td> </tr>
</table> <h3>Supported distributions</h3>
<p>Images may be created containing installations of the following distributions:</p>
<ul> <li><i>Fedora Linux</i></li> <li><i>Debian</i></li> <li><i>Kali Linux</i></li> <li><i>Ubuntu</i></li> <li><i>Arch Linux</i></li> <li><i>openSUSE</i></li> <li><i>Mageia</i></li> <li><i>CentOS</i></li> <li><i>RHEL</i></li> <li><i>RHEL UBI</i></li> <li><i>OpenMandriva</i></li> <li><i>Rocky Linux</i></li> <li><i>Alma Linux</i></li> <li><i>Azure Linux</i></li> <li><i>postmarketOS</i></li> <li><i>None</i> (<b>Requires the user to provide a pre-built</b> <b>rootfs</b>)</li>
</ul>
<p>In theory, any distribution may be used on the host for building images containing any other distribution, as long as the necessary tools are available. Specifically, any distribution that packages <b>apt</b> may be used to build <i>Debian</i>, <i>Kali</i> or <i>Ubuntu</i> images. Any distribution that packages <b>dnf</b> may be used to build images for any of the RPM-based distributions. Any distro that packages <b>pacman</b> may be used to build <i>Arch</i> <i>Linux</i> images. Any distribution that packages <b>zypper</b> may be used to build <i>openSUSE</i> images. Other distributions and build automation tools for embedded Linux systems such as Buildroot, OpenEmbedded and Yocto Project may be used by selecting the <b>custom</b> distribution, and populating the rootfs via a combination of base trees, skeleton trees, and prepare scripts.</p>
<p>Currently, <i>Fedora Linux</i> packages all relevant tools as of Fedora 28.</p>
<p>Note that when not using a custom mirror, <b>RHEL</b> images can only be built from a host system with a <b>RHEL</b> subscription (established using e.g. <b>subscription-manager</b>).</p> <h2>EXECUTION FLOW</h2>
<p>Execution flow for <b>mkosi build</b>. Default values/calls are shown in parentheses. When building with <b>--incremental=yes</b> <b>mkosi</b> creates a cache of the distribution installation if not already existing and replaces the distribution installation in consecutive runs with data from the cached one.</p>
<dl> 
<dt>1.</dt> 
<dd>Parse CLI options</dd> 
<dt>2.</dt> 
<dd>Parse configuration files</dd> 
<dt>3.</dt> 
<dd>Run configure scripts (<b>mkosi.configure</b>)</dd> 
<dt>4.</dt> 
<dd>If we’re not running as root, unshare the user namespace and map the subuid range configured in <b>/etc/subuid</b> and <b>/etc/subgid</b> into it.</dd> 
<dt>5.</dt> 
<dd>Unshare the mount namespace</dd> 
<dt>6.</dt> 
<dd>Remount the following directories read-only if they exist:</dd>
</dl> <ul> <li><b>/usr</b></li> <li><b>/etc</b></li> <li><b>/opt</b></li> <li><b>/srv</b></li> <li><b>/boot</b></li> <li><b>/efi</b></li> <li><b>/media</b></li> <li><b>/mnt</b></li>
</ul> <p>Then, for each image, we execute the following steps:</p>
<dl> 
<dt> 1.</dt> 
<dd>Copy sandbox trees into the workspace</dd> 
<dt> 2.</dt> 
<dd>Sync the package manager repository metadata</dd> 
<dt> 3.</dt> 
<dd>Run sync scripts (<b>mkosi.sync</b>)</dd> 
<dt> 4.</dt> 
<dd>Copy base trees (<b>--base-tree=</b>) into the image</dd> 
<dt> 5.</dt> 
<dd>Reuse a cached image if one is available</dd> 
<dt> 6.</dt> 
<dd>Copy a snapshot of the package manager repository metadata into the image</dd> 
<dt> 7.</dt> 
<dd>Copy skeleton trees (<b>mkosi.skeleton</b>) into image</dd> 
<dt> 8.</dt> 
<dd>Install distribution and packages into image</dd> 
<dt> 9.</dt> 
<dd>Run prepare scripts on image with the <b>final</b> argument (<b>mkosi.prepare</b>)</dd> 
<dt>10.</dt> 
<dd>Install build packages in overlay if any build scripts are configured</dd> 
<dt>11.</dt> 
<dd>Run prepare scripts on overlay with the <b>build</b> argument if any build scripts are configured (<b>mkosi.prepare</b>)</dd> 
<dt>12.</dt> 
<dd>Cache the image if configured (<b>--incremental=yes</b>)</dd> 
<dt>13.</dt> 
<dd>Run build scripts on image + overlay if any build scripts are configured (<b>mkosi.build</b>)</dd> 
<dt>14.</dt> 
<dd>Finalize the build if the output format <b>none</b> is configured</dd> 
<dt>15.</dt> 
<dd>Copy the build scripts outputs into the image</dd> 
<dt>16.</dt> 
<dd>Copy the extra trees into the image (<b>mkosi.extra</b>)</dd> 
<dt>17.</dt> 
<dd>Run post-install scripts (<b>mkosi.postinst</b>)</dd> 
<dt>18.</dt> 
<dd>Write config files required for <b>Ssh=</b>, <b>Autologin=</b> and <b>MakeInitrd=</b></dd> 
<dt>19.</dt> 
<dd>Install systemd-boot and configure secure boot if configured (<b>--secure-boot=yes</b>)</dd> 
<dt>20.</dt> 
<dd>Run <b>systemd-sysusers</b></dd> 
<dt>21.</dt> 
<dd>Run <b>systemd-tmpfiles</b></dd> 
<dt>22.</dt> 
<dd>Run <b>systemctl preset-all</b></dd> 
<dt>23.</dt> 
<dd>Run <b>depmod</b></dd> 
<dt>24.</dt> 
<dd>Run <b>systemd-firstboot</b></dd> 
<dt>25.</dt> 
<dd>Run <b>systemd-hwdb</b></dd> 
<dt>26.</dt> 
<dd>Remove packages and files (<b>RemovePackages=</b>, <b>RemoveFiles=</b>)</dd> 
<dt>27.</dt> 
<dd>Run SELinux relabel if a SELinux policy is installed</dd> 
<dt>28.</dt> 
<dd>Run finalize scripts (<b>mkosi.finalize</b>)</dd> 
<dt>29.</dt> 
<dd>Generate unified kernel image if configured to do so</dd> 
<dt>30.</dt> 
<dd>Generate final output format</dd> 
<dt>31.</dt> 
<dd>Run post-output scripts (<b>mkosi.postoutput</b>)</dd>
</dl> <h2>SCRIPTS</h2>
<p>To allow for image customization that cannot be implemented using <b>mkosi</b>’s builtin features, <b>mkosi</b> supports running scripts at various points during the image build process that can customize the image as needed. Scripts are executed on the host system as root (either real root or root within the user namespace that <b>mkosi</b> created when running unprivileged) with a customized environment to simplify modifying the image. For each script, the configured build sources (<b>BuildSources=</b>) are mounted into the current working directory before running the script in the current working directory. <b>$SRCDIR</b> is set to point to the current working directory. The following scripts are supported:</p>
<ul> <li>If <b></b>mkosi.configure<b></b> (<b>ConfigureScripts=</b>) exists, it is executed before building the image. This script may be used to dynamically modify the configuration. It receives the configuration serialized as JSON on stdin and should output the modified configuration serialized as JSON on stdout. Note that this script only runs when building or booting the image (<b>build</b>, <b>vm</b>, <b>boot</b> and <b>shell</b> verbs). If a default tools tree is configured, it will be built before running the configure scripts and the configure scripts will run with the tools tree available. This also means that the modifications made by configure scripts will not be visible in the <b>summary</b> output.</li> <li>If <b></b>mkosi.sync<b></b> (<b>SyncScripts=</b>) exists, it is executed before the image is built. This script may be used to update various sources that are used to build the image. One use case is to run <b>git pull</b> on various source repositories before building the image. Specifically, the <b>BuildSourcesEphemeral=</b> setting does not apply to sync scripts, which means sync scripts can be used to update build sources even if <b>BuildSourcesEphemeral=</b> is enabled.</li> <li>If <b></b>mkosi.prepare<b></b> (<b>PrepareScripts=</b>) exists, it is first called with the <b>final</b> argument, right after the software packages are installed. It is called a second time with the <b>build</b> command line parameter, right after the build packages are installed and the build overlay mounted on top of the image’s root directory . This script has network access and may be used to install packages from other sources than the distro’s package manager (e.g. <b>pip</b>, <b>npm</b>, ...), after all software packages are installed but before the image is cached (if incremental mode is enabled). In contrast to a general purpose installation, it is safe to install packages to the system (<b>pip install</b>, <b>npm install</b> <b>-g</b>) instead of in <b>$SRCDIR</b> itself because the build image is only used for a single project and can easily be thrown away and rebuilt so there’s no risk of conflicting dependencies and no risk of polluting the host system.</li> <li>If <b></b>mkosi.build<b></b> (<b>BuildScripts=</b>) exists, it is executed with the build overlay mounted on top of the image’s root directory. When running the build script, <b>$DESTDIR</b> points to a directory where the script should place any files generated it would like to end up in the image. Note that <b>make</b>-, <b>automake</b>-, and <b>meson</b>-based build systems generally honor <b>$DESTDIR</b>, thus making it very natural to build <i>source</i> trees from the build script. After running the build script, the contents of <b>$DESTDIR</b> are copied into the image.</li> <li>If <b></b>mkosi.postinst<b></b> (<b>PostInstallationScripts=</b>) exists, it is executed after the (optional) build tree and extra trees have been installed. This script may be used to alter the images without any restrictions, after all software packages and built sources have been installed.</li> <li>If <b></b>mkosi.finalize<b></b> (<b>FinalizeScripts=</b>) exists, it is executed as the last step of preparing an image.</li> <li>If <b></b>mkosi.postoutput<b></b> (<b>PostOutputScripts=</b>) exists, it is executed right after all the output files have been generated, before they are finally moved into the output directory. This can be used to generate additional or alternative outputs, e.g. <b>SHA256FILES</b> or SBOM manifests.</li> <li>If <b></b>mkosi.clean<b></b> (<b>CleanScripts=</b>) exists, it is executed right after the outputs of a previous build have been cleaned up. A clean script can clean up any outputs that <b>mkosi</b> does not know about (e.g. artifacts from <b>SplitArtifacts=partitions</b> or RPMs built in a build script). Note that this script does not use the tools tree even if one is configured.</li> <li>If <b></b>mkosi.version<b></b> exists and is executable, it is run during configuration parsing and populates <b>ImageVersion=</b> with the output on stdout. This can be used for external version tracking, e.g. with <b>git</b> <b>describe</b> or <b>date '+%Y-%m-%d'</b>. Note that this script is executed on the host system without any sandboxing.</li> <li>If <b></b>mkosi.rootpw<b></b> exists and is executable, it is run during configuration parsing and populates <b>RootPassword=</b> with the output on stdout. This can be used to randomly generate a password and can be remembered by outputting it to stderr or by reading <b>$MKOSI_CONFIG</b> in another script (e.g. <b>mkosi.postoutput</b>). Note that this script is executed on the host system without any sandboxing.</li>
</ul>
<p>If a script uses the <b>.chroot</b> extension, <b>mkosi</b> will chroot into the image using <b>mkosi-chroot</b> (see below) before executing the script. For example, if <b>mkosi.postinst.chroot</b> exists, <b>mkosi</b> will chroot into the image and execute it as the post-installation script.</p>
<p>Instead of a single file script, <b>mkosi</b> will also read all files in lexicographical order from appropriately named <b>.d</b> directories, e.g. all files in a <b>mkosi.build.d</b> would be used as build scripts. This is supported by</p>
<ul> <li><b>mkosi.sync.d</b>,</li> <li><b>mkosi.prepare.d</b>,</li> <li><b>mkosi.build.d</b>,</li> <li><b>mkosi.postinst.d</b>,</li> <li><b>mkosi.finalize.d</b>,</li> <li><b>mkosi.postoutput.d</b>, and</li> <li><b>mkosi.clean.d</b>.</li>
</ul>
<p>This can be combined with the <b>.chroot</b> extension, e.g. <b>mkosi.build.d/01-foo.sh</b> would be run without chrooting into the image and <b>mkosi.build.d/02-bar.sh.chroot</b> would be run after chrooting into the image first.</p>
<p>Scripts executed by <b>mkosi</b> receive the following environment variables:</p>
<ul> <li><b>$ARCHITECTURE</b> contains the architecture from the <b>Architecture=</b> setting. If <b>Architecture=</b> is not set, it will contain the native architecture of the host machine. See the documentation of <b>Architecture=</b> for possible values for this variable.</li> <li><b>$QEMU_ARCHITECTURE</b> contains the architecture from <b>$ARCHITECTURE</b> in the format used by <b>qemu</b>. Useful for finding the qemu binary ( <b>qemu-system-$QEMU_ARCHITECTURE</b>).</li> <li><b>$EFI_ARCHITECTURE</b> contains the architecture from <b>$ARCHITECTURE</b> in the format used by <b>UEFI</b>. It is unset on architectures that do not support <b>UEFI</b>.</li> <li><b>$DISTRIBUTION</b> contains the distribution from the <b>Distribution=</b> setting.</li> <li><b>$RELEASE</b> contains the release from the <b>Release=</b> setting.</li> <li><b>$DISTRIBUTION_ARCHITECTURE</b> contains the architecture from <b>$ARCHITECTURE</b> in the format used by the configured distribution.</li> <li><b>$PROFILES</b> contains the profiles from the <b>Profiles=</b> setting as a comma-delimited string.</li> <li><b>$CACHED</b> is set to <b>1</b> if a cached image is available, <b>0</b> otherwise.</li> <li><b>$CHROOT_SCRIPT</b> contains the path to the running script relative to the image root directory. The primary usecase for this variable is in combination with the <b>mkosi-chroot</b> script. See the description of <b>mkosi-chroot</b> below for more information.</li> <li><b>$SRCDIR</b> contains the path to the directory <b>mkosi</b> was invoked from, with any configured build sources mounted on top. <b>$CHROOT_SRCDIR</b> contains the value that <b>$SRCDIR</b> will have after invoking <b>mkosi-chroot</b>.</li> <li><b>$BUILDDIR</b> is only defined if <b>mkosi.builddir</b> exists and points to the build directory to use. This is useful for all build systems that support out-of-tree builds to reuse already built artifacts from previous runs. <b>$CHROOT_BUILDDIR</b> contains the value that <b>$BUILDDIR</b> will have after invoking <b>mkosi-chroot</b>.</li> <li><b>$DESTDIR</b> is a directory into which any installed software generated by a build script may be placed. This variable is only set when executing a build script. <b>$CHROOT_DESTDIR</b> contains the value that <b>$DESTDIR</b> will have after invoking <b>mkosi-chroot</b>.</li> <li><b>$OUTPUTDIR</b> points to the staging directory used to store build artifacts generated during the build. <b>$CHROOT_OUTPUTDIR</b> contains the value that <b>$OUTPUTDIR</b> will have after invoking <b>mkosi-chroot</b>.</li> <li><b>$PACKAGEDIR</b> points to the directory containing the local package repository. Build scripts can add more packages to the local repository by writing the packages to <b>$PACKAGEDIR</b>.</li> <li><b>$ARTIFACTDIR</b> points to the directory that is used to pass around build artifacts generated during the build and make them available for use by mkosi. This is similar to <b>PACKAGEDIR</b>, but is meant for artifacts that may not be packages understood by the package manager, e.g. initrds created by other initrd generators than mkosi. Build scripts can add more artifacts to the directory by placing them in <b>$ARTIFACTDIR</b>. Files in this directory are only available for the current build and are not copied out like the contents of <b>$OUTPUTDIR</b>.</li>
</ul> <p><b>mkosi</b> will also use certain subdirectories of an artifacts directory to automatically use their contents at certain steps. Currently the following two subdirectories in the artifact directory are used by mkosi:</p>
<ul> <li><b>io.mkosi.microcode</b>: All files in this directory are used as microcode files, i.e. they are prepended to the initrds in lexicographical order.</li> <li><b>io.mkosi.initrd</b>: All files in this directory are used as initrds and joined in lexicographical order.</li>
</ul>
<p>It is recommended, that users of <b>$ARTIFACTDIR</b> put things for their own use in a similar namespaced directory, e.g. <b>local.my.namespace</b>.</p> <ul> <li><b>$BUILDROOT</b> is the root directory of the image being built, optionally with the build overlay mounted on top depending on the script that’s being executed.</li> <li><b>$WITH_DOCS</b> is either <b>0</b> or <b>1</b> depending on whether a build without or with installed documentation was requested (<b>WithDocs=yes</b>). A build script should suppress installation of any package documentation to <b>$DESTDIR</b> in case <b>$WITH_DOCS</b> is set to <b>0</b>.</li> <li><b>$WITH_TESTS</b> is either <b>0</b> or <b>1</b> depending on whether a build without or with running the test suite was requested (<b>WithTests=no</b>). A build script should avoid running any unit or integration tests in case <b>$WITH_TESTS</b> is <b>0</b>.</li> <li><b>$WITH_NETWORK</b> is either <b>0</b> or <b>1</b> depending on whether a build without or with networking is being executed (<b>WithNetwork=no</b>). A build script should avoid any network communication in case <b>$WITH_NETWORK</b> is <b>0</b>.</li> <li><b>$SOURCE_DATE_EPOCH</b> is defined if requested (<b>SourceDateEpoch=TIMESTAMP</b>, <b>Environment=SOURCE_DATE_EPOCH=TIMESTAMP</b> or the host environment variable <b>$SOURCE_DATE_EPOCH</b>). This is useful to make builds reproducible. See <a href="https://reproducible-builds.org/specs/source-date-epoch/">SOURCE_DATE_EPOCH</a> for more information.</li> <li><b>$MKOSI_UID</b> and <b>$MKOSI_GID</b> respectively are the uid, gid of the user that invoked mkosi.</li> <li><b>$MKOSI_CONFIG</b> is a file containing a json summary of the settings of the current image. This file can be parsed inside scripts to gain access to all settings for the current image.</li> <li><b>$IMAGE_ID</b> contains the identifier from the <b>ImageId=</b> or <b>--image-id=</b> setting.</li> <li><b>$IMAGE_VERSION</b> contains the version from the <b>ImageVersion=</b> or <b>--image-version=</b> setting.</li> <li><b>$MKOSI_DEBUG</b> is either <b>0</b> or <b>1</b> depending on whether debugging output is enabled.</li>
</ul>
<p>Consult this table for which script receives which environment variables:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Variable</td> <td style="text-align: center;"><b>configure</b></td> <td style="text-align: center;"><b>sync</b></td> <td style="text-align: center;"><b>prepare</b></td> <td style="text-align: center;"><b>build</b></td> <td style="text-align: center;"><b>postinst</b></td> <td style="text-align: center;"><b>finalize</b></td> <td style="text-align: center;"><b>postoutput</b></td> <td style="text-align: center;"><b>clean</b></td> </tr> <tr> <td><b>ARCHITECTURE</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>ARTIFACTDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>BUILDDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>BUILDROOT</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CACHED</b></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CHROOT_BUILDDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CHROOT_DESTDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CHROOT_OUTPUTDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CHROOT_SCRIPT</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>CHROOT_SRCDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>MKOSI_DEBUG</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>DESTDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>DISTRIBUTION</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>DISTRIBUTION_ARCHITECTURE</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>EFI_ARCHITECTURE</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>IMAGE_ID</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>IMAGE_VERSION</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>MKOSI_CONFIG</b></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>MKOSI_GID</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>MKOSI_UID</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>OUTPUTDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>PACKAGEDIR</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>PROFILES</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>QEMU_ARCHITECTURE</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>RELEASE</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>SOURCE_DATE_EPOCH</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>SRCDIR</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>WITH_DOCS</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>WITH_NETWORK</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>WITH_TESTS</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr>
</table>
<p>Additionally, when a script is executed, a few scripts are made available via <b>$PATH</b> to simplify common usecases.</p>
<dl> 
<dt>•</dt> 
<dd><b>mkosi-chroot</b>: This script will chroot into the image and execute the given command. On top of chrooting into the image, it will also mount various files and directories (<b>$SRCDIR</b>, <b>$DESTDIR</b>, <b>$BUILDDIR</b>, <b>$OUTPUTDIR</b>, <b>$CHROOT_SCRIPT</b>) into the image and modify the corresponding environment variables to point to the locations inside the image. It will also mount APIVFS filesystems (<b>/proc</b>, <b>/dev</b>, ...) to make sure scripts and tools executed inside the chroot work properly. It also propagates <b>/etc/resolv.conf</b> from the host into the chroot if requested so that DNS resolution works inside the chroot. After the mkosi-chroot command exits, various mount points are cleaned up.</dd>
</dl> <p>For example, to invoke <b>ls</b> inside of the image, use the following:</p>
<dl> 
 
<dd> <pre>mkosi-chroot ls ...
    </pre> </dd>
</dl>
<p>To execute the entire script inside the image, add a <b>.chroot</b> suffix to the name (<b>mkosi.build.chroot</b> instead of <b>mkosi.build</b>, etc.).</p> <dl> 
<dt>•</dt> 
<dd>For all of the supported package managers (<b>dnf</b>, <b>rpm</b>, <b>apt</b>, <b>dpkg</b>, <b>pacman</b>, <b>zypper</b>), scripts of the same name are put into <b>$PATH</b> that make sure these commands operate on the image’s root directory with the configuration supplied by the user instead of on the host system. This means that from a script, you can do e.g. <b>dnf install vim</b> to install vim into the image.</dd>
</dl> <p>Additionally, <b>mkosi-install</b>, <b>mkosi-reinstall</b>, <b>mkosi-upgrade</b> and <b>mkosi-remove</b> will invoke the corresponding operation of the package manager being used to built the image.</p> <ul> <li><b>git</b> is automatically invoked with <b>safe.directory=*</b> to avoid permissions errors when running as the root user in a user namespace.</li> <li><b>useradd</b> and <b>groupadd</b> are automatically invoked with <b>--root=$BUILDROOT</b> when executed outside of the image.</li>
</ul>
<p>When scripts are executed, any directories that are still writable are also made read-only (<b>/home</b>, <b>/var</b>, <b>/root</b>, ...) and only the minimal set of directories that need to be writable remain writable. This is to ensure that scripts can’t mess with the host system when <b>mkosi</b> is running as root.</p>
<p>Note that when executing scripts, all source directories are made ephemeral which means all changes made to source directories while running scripts are thrown away after the scripts finish executing. Use the output, build or cache directories if you need to persist data between builds.</p> <h2>FILES</h2>
<p>To make it easy to build images for development versions of your projects, <b>mkosi</b> can read configuration data from the local directory, under the assumption that it is invoked from a <i>source</i> tree. Specifically, the following files are used if they exist in the local directory:</p>
<dl> 
<dt>•</dt> 
<dd>The <b></b>mkosi.skeleton/<b></b> directory or <b></b>mkosi.skeleton.tar<b></b> archive may be used to insert files into the image. The files are copied <i>before</i> the distribution packages are installed into the image. This allows creation of files that need to be provided early, for example to configure the package manager or set systemd presets.</dd>
</dl> <p>When using the directory, file ownership is not preserved: all files copied will be owned by root. To preserve ownership, use a tar archive.</p> <dl> 
<dt>•</dt> 
<dd>The <b></b>mkosi.extra/<b></b> directory or <b></b>mkosi.extra.tar<b></b> archive may be used to insert additional files into the image, on top of what the distribution includes in its packages. They are similar to <b>mkosi.skeleton/</b> and <b>mkosi.skeleton.tar</b>, but the files are copied into the directory tree of the image <i>after</i> the OS was installed.</dd>
</dl> <p>When using the directory, file ownership is not preserved: all files copied will be owned by root. To preserve ownership, use a tar archive.</p> <dl> 
<dt>•</dt> 
<dd>The <b></b>mkosi.sandbox/<b></b> directory or <b></b>mkosi.sandbox.tar<b></b> archive may be used to configure the package manager without the files being inserted into the image. If the files should be included in the image <b>mkosi.skeleton/</b> and <b>mkosi.skeleton.tar</b> should be used instead.</dd>
</dl> <p>When using the directory, file ownership is not preserved: all files copied will be owned by root. To preserve ownership, use a tar archive.</p> <ul> <li>The <b></b>mkosi.nspawn<b></b> nspawn settings file will be copied into the same place as the output image file, if it exists. This is useful since nspawn looks for settings files next to image files it boots, for additional container runtime settings.</li> <li>The <b></b>mkosi.cache/<b></b> directory, if it exists, is automatically used as package download cache, in order to speed repeated runs of the tool.</li> <li>The <b></b>mkosi.builddir/<b></b> directory, if it exists, is automatically used as out-of-tree build directory, if the build commands in the <b>mkosi.build</b> scripts support it. Specifically, this directory will be mounted into the build container, and the <b>$BUILDDIR</b> environment variable will be set to it when the build scripts are invoked. A build script may then use this directory as build directory, for <b>automake</b>-style or <b>ninja</b>-style out-of-tree builds. This speeds up builds considerably, in particular when <b>mkosi</b> is used in incremental mode (<b>-i</b>): not only the image and build overlay, but also the build tree is reused between subsequent invocations. Note that if this directory does not exist the <b>$BUILDDIR</b> environment variable is not set, and it is up to the build scripts to decide whether to do an in-tree or an out-of-tree build, and which build directory to use.</li> <li>The <b></b>mkosi.rootpw<b></b> file can be used to provide the password for the root user of the image. If the password is prefixed with <b>hashed:</b> it is treated as an already hashed root password. The password may optionally be followed by a newline character which is implicitly removed. The file must have an access mode of 0600 or less. If this file does not exist, the distribution’s default root password is set (which usually means access to the root user is blocked).</li> <li>The <b></b>mkosi.passphrase<b></b> file provides the passphrase to use when LUKS encryption is selected. It should contain the passphrase literally, and not end in a newline character (i.e. in the same format as <b>cryptsetup</b> and <b>/etc/crypttab</b> expect the passphrase files). The file must have an access mode of 0600 or less.</li> <li>The <b></b>mkosi.crt<b></b> and <b></b>mkosi.key<b></b> files contain an X.509 certificate and PEM private key to use when signing is required (UEFI SecureBoot, verity, ...).</li> <li>The <b></b>mkosi.output/<b></b> directory is used to store all build artifacts.</li> <li>The <b></b>mkosi.credentials/<b></b> directory is used as a source of extra credentials similar to the <b>Credentials=</b> option. For each file in the directory, the filename will be used as the credential name and the file contents become the credential value, or, if the file is executable, <b>mkosi</b> will execute the file and the command’s output to stdout will be used as the credential value. Output to stderr will be ignored. Credentials configured with <b>Credentials=</b> take precedence over files in <b>mkosi.credentials</b>.</li> <li>The <b></b>mkosi.repart/<b></b> directory is used as the source for <b>systemd-repart</b> partition definition files which are passed to <b>systemd-repart</b> when building a disk image. If it does not exist and the <b>RepartDirectories=</b> setting is not configured, <b>mkosi</b> will default to the following partition definition files:</li>
</ul> <p><b>00-esp.conf</b> (if we’re building a bootable image):</p>
<dl> 
 
<dd> <pre><b>[Partition]</b>
Type=esp
Format=vfat
CopyFiles=/boot:/
CopyFiles=/efi:/
SizeMinBytes=512M
SizeMaxBytes=512M
    </pre> </dd>
</dl>
<p><b>05-bios.conf</b> (if we’re building a BIOS bootable image):</p>
<dl> 
 
<dd> <pre><b>[Partition]</b>
<i># UUID of the grub BIOS boot partition which grubs needs on GPT to</i>
<i># embed itself into.</i>
Type=21686148-6449-6e6f-744e-656564454649
SizeMinBytes=1M
SizeMaxBytes=1M
    </pre> </dd>
</dl>
<p><b>10-root.conf</b></p>
<dl> 
 
<dd> <pre><b>[Partition]</b>
Type=root
Format=&lt;distribution-default-filesystem&gt;
CopyFiles=/
Minimize=guess
    </pre> </dd>
</dl>
<p>Note that if either <b>mkosi.repart/</b> is found or <b>RepartDirectories=</b> is used, we will not use any of the default partition definitions.</p> <p>All these files are optional.</p>
<p>Note that the location of all these files may also be configured during invocation via command line switches, and as settings in <b>mkosi.conf</b>, in case the default settings are not acceptable for a project.</p> <h2>CACHING</h2>
<p><b>mkosi</b> supports three different caches for speeding up repetitive re-building of images. Specifically:</p>
<dl> 
<dt>1.</dt> 
<dd>The package cache of the distribution package manager is cached between builds. The location can beconfigured with the <b>PackageCacheDirectory=</b> option or the <b>mkosi.pkgcache/</b> directory. This form of caching relies on the distribution’s package manager, and caches distribution packages (RPM, deb, ...) after they are downloaded, but before they are unpacked.</dd> 
<dt>2.</dt> 
<dd>The repository metadata of the distribution is cached if a cache directory is configured with <b>CacheDirectory=</b> or the <b>mkosi.cache/</b> directory. When the repository metadata is resynced is controlled with the <b>CacheOnly=</b> option, which by default will always resync the repository metadata unless every image is cached (see the <b>Incremental=</b> option). Whenever the repository metadata is resynced, all cached images are invalidated.</dd> 
<dt>3.</dt> 
<dd>If the incremental build mode is enabled with <b>Incremental=yes</b>, cached copies of the final image and build overlay are made immediately before the build sources are copied in (for the build overlay) or the artifacts generated by <b>mkosi.build</b> are copied in (in case of the final image). This form of caching allows bypassing the time-consuming package unpacking step of the distribution package managers, but is only effective if the list of packages to use remains stable, but the build sources and its scripts change regularly.</dd> 
<dt>4.</dt> 
<dd>Finally, between multiple builds the build artifact directory may be shared, using the <b>BuildDirectory=</b> option or the <b>mkosi.builddir/</b> directory. This directory allows build systems such as Meson to reuse already compiled sources from a previous build, thus speeding up the build process of a <b>mkosi.build</b> build script.</dd>
</dl> <h2>TOOLS TREES</h2>
<p>Tools trees are a secondary image that mkosi can use to build the actual images. This is useful to make image builds more reproducible, but also allows to use newer tooling, that is not yet available in the host distribution running mkosi.</p>
<p>Tools trees can be provided via the <b>ToolsTree=</b> option, the <b>mkosi.tools</b> directory or built automatically by mkosi if set to <b>ToolsTree=yes</b>. For most use cases setting it is sufficient to use the default tools trees and the use of a tools tree is recommended.</p>
<p>Fully custom tools trees can be built like any other mkosi image, but mkosi provides a builtin include providing the default tools tree packages:</p>
<dl> 
 
<dd> <pre>mkosi --include=mkosi-tools --format=directory
    </pre> </dd>
</dl>
<p>Tools trees, including default tools trees, can be further customized via the different <b>ToolsTree*=</b> variables as well as the <b>mkosi.tools.conf</b> configuration file or directory. The output format for tools trees cannot currently be changed via configuration files.</p>
<p>The following table shows for which distributions default tools tree packages are defined and which packages are included in those default tools trees:</p>

<table> <tr style="border-bottom-style: solid;"> <td></td> <td style="text-align: center;">Fedora</td> <td style="text-align: center;">CentOS</td> <td style="text-align: center;">Debian</td> <td style="text-align: center;">Kali</td> <td style="text-align: center;">Ubuntu</td> <td style="text-align: center;">Arch</td> <td style="text-align: center;">openSUSE</td> <td style="text-align: center;">postmarketOS</td> </tr> <tr> <td><b>acl</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>apt</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>archlinux-keyring</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>attr</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>bash</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>btrfs-progs</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>ca-certificates</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>coreutils</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>cpio</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>createrepo_c</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>curl</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>debian-keyring</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>diffutils</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>distribution-gpg-keys</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>dnf</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>dosfstools</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>e2fsprogs</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>edk2-ovmf</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>erofs-utils</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>findutils</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>git</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>grep</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>grub-tools</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>jq</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>kali-archive-keyring</b></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>kmod</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>less</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>mtools</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>nano</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>opensc</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>openssh</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>openssl</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>pkcs11-provider</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>perf</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>sed</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>pacman</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>p11-kit</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>policycoreutils</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>qemu</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>sbsigntools</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>socat</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>squashfs-tools</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>strace</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>swtpm</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>systemd</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>ukify</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>tar</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>ubuntu-keyring</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;"></td> </tr> <tr> <td><b>util-linux</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>virtiofsd</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>virt-firmware</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>xfsprogs</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>xz</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>zstd</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> </tr> <tr> <td><b>zypper</b></td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;">✓</td> <td style="text-align: center;"></td> </tr>
</table> <h2>BUILDING MULTIPLE IMAGES</h2>
<p>If the <b>mkosi.images/</b> directory exists, <b>mkosi</b> will load individual subimage configurations from it and build each of them. Image configurations can be either directories containing <b>mkosi</b> configuration files or regular files with the <b>.conf</b> extension.</p>
<p>When image configurations are found in <b>mkosi.images/</b>, <b>mkosi</b> will build the images specified in the <b>Dependencies=</b> setting of the main image and all of their dependencies (or all of them if no images were explicitly configured using <b>Dependencies=</b> in the main image configuration). To add dependencies between subimages, the <b>Dependencies=</b> setting can be used as well. Subimages are always built before the main image.</p>
<p>When images are defined, <b>mkosi</b> will first read the main image configuration (configuration outside of the <b>mkosi.images/</b> directory), followed by the image specific configuration.</p>
<p>Several “multiversal” settings apply to the default tools tree and to the main image and cannot be configured separately outside of the main image:</p>
<ul> <li><b>RepositoryKeyCheck=</b></li> <li><b>RepositoryKeyFetch=</b></li> <li><b>SourceDateEpoch=</b></li> <li><b>WorkspaceDirectory=</b></li> <li><b>PackageCacheDirectory=</b></li> <li><b>BuildSources=</b></li> <li><b>BuildSourcesEphemeral=</b></li> <li><b>ProxyClientCertificate=</b></li> <li><b>ProxyClientKey=</b></li> <li><b>ProxyExclude=</b></li> <li><b>ProxyPeerCertificate=</b></li> <li><b>ProxyUrl=</b></li> <li><b>MakeScriptsExecutable=</b></li>
</ul>
<p>Several “universal” settings apply to the main image and all its subimages and cannot be configured separately in subimages. The following settings are universal and cannot be configured in subimages:</p>
<ul> <li><b>Architecture=</b></li> <li><b>BuildDirectory=</b></li> <li><b>CacheDirectory=</b></li> <li><b>Distribution=</b></li> <li><b>ExtraSearchPaths=</b></li> <li><b>LocalMirror=</b></li> <li><b>Mirror=</b></li> <li><b>OutputDirectory=</b></li> <li><b>OutputMode=</b></li> <li><b>PackageDirectories=</b></li> <li><b>Release=</b></li> <li><b>RepartOffline=</b></li> <li><b>Repositories=</b></li> <li><b>SandboxTrees=</b></li> <li><b>ToolsTree=</b></li> <li><b>ToolsTreeCertificates=</b></li> <li><b>UseSubvolumes=</b></li> <li><b>SecureBootCertificate=</b></li> <li><b>SecureBootCertificateSource=</b></li> <li><b>SecureBootKey=</b></li> <li><b>SecureBootKeySource=</b></li> <li><b>VerityCertificate=</b></li> <li><b>VerityCertificateSource=</b></li> <li><b>VerityKey=</b></li> <li><b>VerityKeySource=</b></li> <li><b>VolatilePackageDirectories=</b></li> <li><b>WithNetwork=</b></li> <li><b>WithTests</b></li>
</ul>
<p>There are also settings which are passed down to subimages but can be overridden. For these settings, values configured explicitly in the subimage will take priority over values configured on the CLI or in the main image config. Currently the following settings are passed down to subimages but can be overridden:</p>
<ul> <li><b>Incremental=</b></li> <li><b>CacheOnly=</b></li> <li><b>Profiles=</b></li> <li><b>ImageId=</b></li> <li><b>ImageVersion=</b></li> <li><b>SectorSize=</b></li> <li><b>CacheKey=</b></li> <li><b>BuildKey=</b></li> <li><b>CompressLevel=</b></li> <li><b>SignExpectedPcrKey=</b></li> <li><b>SignExpectedPcrKeySource=</b></li> <li><b>SignExpectedPcrCertificate=</b></li> <li><b>SignExpectedPcrCertificateSource=</b></li>
</ul>
<p>Additionally, there are various settings that can only be configured in the main image but which are not passed down to subimages:</p>
<ul> <li><b>MinimumVersion=</b></li> <li><b>PassEnvironment=</b></li> <li><b>ToolsTreeDistribution=</b></li> <li><b>ToolsTreeRelease=</b></li> <li><b>ToolsTreeProfiles=</b></li> <li><b>ToolsTreeMirror=</b></li> <li><b>ToolsTreeSnapshot=</b></li> <li><b>ToolsTreeRepositories=</b></li> <li><b>ToolsTreeSandboxTrees=</b></li> <li><b>ToolsTreePackages=</b></li> <li><b>ToolsTreePackageDirectories=</b></li> <li><b>History=</b></li> <li>Every setting in the <b>[Runtime]</b> section</li>
</ul>
<p>Images can refer to outputs of images they depend on. Specifically, for the following options, <b>mkosi</b> will only check whether the inputs exist just before building the image:</p>
<ul> <li><b>BaseTrees=</b></li> <li><b>ExtraTrees=</b></li> <li><b>Initrds=</b></li>
</ul>
<p>To refer to outputs of a image’s dependencies, simply configure any of these options with a relative path to the output to use in the output directory of the dependency. Or use the <b>%O</b> specifier to refer to the output directory.</p>
<p>A good example on how to build multiple images can be found in the <a href="https://github.com/systemd/systemd/tree/main/mkosi/mkosi.images">systemd</a> repository.</p> <h2>ENVIRONMENT VARIABLES</h2>
<ul> <li><b>$MKOSI_LESS</b> overrides options for <b>less</b> when it is invoked by <b>mkosi</b> to page output.</li> <li><b>$MKOSI_DNF</b> can be used to override the executable used as <b>dnf</b>. This is particularly useful to select between <b>dnf</b> and <b>dnf5</b>. Note that this variable is only honoured when no tools tree is in use; when a tools tree is active, the dnf executable is autodetected from within the tools tree.</li> <li><b>$MKOSI_DNF_DISABLE_PLUGINS</b> can be used to disable dnf plugins. The value is forwarded to dnf’s <b>--disableplugin=</b> option.</li> <li><b>$MKOSI_DNF_ENABLE_PLUGINS</b> can be used to enable dnf plugins. The value is forwarded to dnf’s <b>--enableplugin=</b> option.</li> <li><b>$EPEL_MIRROR</b> can be used to override the default mirror location used for the epel repositories when <b>Mirror=</b> is used. By default <b>mkosi</b> looks for the epel repositories in the <b>fedora</b> subdirectory of the parent directory of the mirror specified in <b>Mirror=</b>. For example if the mirror is set to <b>https://mirror.net/centos-stream</b> <b>mkosi</b> will look for the epel repositories in <b>https://mirror.net/fedora/epel</b>.</li> <li><b>SYSEXT_SCOPE</b> and <b>CONFEXT_SCOPE</b> can be used to override the default value of the respective <b>extension-release</b> file when building a sysext or confext. By default the value is set to <b>initrd system portable</b>.</li>
</ul> <h2>EXAMPLES</h2>
<p>Create and run a raw <i>GPT</i> image with <i>ext4</i>, as <b>image.raw</b>:</p>
<dl> 
 
<dd> <pre># mkosi -p systemd -i boot
    </pre> </dd>
</dl>
<p>Create and run a bootable <i>GPT</i> image, as <b>foobar.raw</b>:</p>
<dl> 
 
<dd> <pre>$ mkosi -d fedora -p kernel-core -p systemd -p systemd-boot -p udev -o foobar.raw
# mkosi --output foobar.raw boot
$ mkosi --output foobar.raw vm
    </pre> </dd>
</dl>
<p>Create and run a <i>Fedora Linux</i> image in a plain directory:</p>
<dl> 
 
<dd> <pre># mkosi --distribution fedora --format directory boot
    </pre> </dd>
</dl>
<p>Create a compressed image <b>image.raw.xz</b> with SSH installed and add a checksum file:</p>
<dl> 
 
<dd> <pre>$ mkosi --distribution fedora --format disk --checksum=yes --compress-output=yes --package=openssh-clients
    </pre> </dd>
</dl>
<p>Inside the source directory of an <b>automake</b>-based project, configure <b>mkosi</b> so that simply invoking <b>mkosi</b> without any parameters builds an OS image containing a built version of the project in its current state:</p>
<dl> 
 
<dd> <pre>$ cat &gt;mkosi.conf &lt;&lt;EOF
[Distribution]
Distribution=fedora
[Output]
Format=disk
[Content]
Packages=kernel,systemd,systemd-udev,openssh-clients,httpd
BuildPackages=make,gcc,libcurl-devel
EOF
$ cat &gt;mkosi.build &lt;&lt;EOF
#!/bin/sh
if [ &quot;$container&quot; != &quot;mkosi&quot; ]; then
    exec mkosi-chroot &quot;$CHROOT_SCRIPT&quot; &quot;$@&quot;
fi
cd $SRCDIR
./autogen.sh
./configure --prefix=/usr
make -j `nproc`
make install
EOF
$ chmod +x mkosi.build
# mkosi -i boot
# systemd-nspawn -bi image.raw
    </pre> </dd>
</dl> <h3>Different ways to boot with <b>vm</b></h3>
<p>The easiest way to boot a virtual machine is to build an image with the required components and let <b>mkosi</b> call <b>qemu</b> with all the right options:</p>
<dl> 
 
<dd> <pre>$ mkosi -d fedora -p systemd-udev,systemd-boot,kernel-core build
$ mkosi -d fedora vm
...
fedora login: root (automatic login)
[root@fedora ~]#
    </pre> </dd>
</dl>
<p>The default is to boot with a text console only. In this mode, messages from the boot loader, the kernel, and systemd, and later the <b>getty</b> login prompt and shell all use the same terminal. It is possible to switch between the <b>qemu</b> console and monitor by pressing <b>Ctrl-a c</b>. The <b>qemu</b> monitor may for example be used to inject special keys or shut down the machine quickly. Alternatively the machine can be shut down using <b>Ctrl-a x</b>.</p>
<p>To boot with a graphical window, add <b>--console=gui</b>:</p>
<dl> 
 
<dd> <pre>$ mkosi -d fedora --console=gui qemu
    </pre> </dd>
</dl>
<p>A kernel may be booted directly with <b>mkosi vm -kernel ...</b> <b>-initrd ...</b> <b>-append '...'</b>. This is a bit faster because no boot loader is used, and it is also easier to experiment with different kernels and kernel command lines. Note that despite the name, <b>qemu</b>’s <b>-append</b> option replaces the default kernel command line embedded in the kernel and any previous <b>-append</b> specifications.</p>
<p>The UKI is also copied into the output directory and may be booted directly:</p>
<dl> 
 
<dd> <pre>$ mkosi vm -- -kernel mkosi.output/fedora~38/image.efi
    </pre> </dd>
</dl>
<p>When booting using an external kernel, we don’t need the kernel <i>in</i> the image, but we would still want the kernel modules to be installed.</p>
<p>It is also possible to do a <i>direct kernel boot</i> into a boot loader, taking advantage of the fact that <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) is a valid UEFI binary:</p>
<dl> 
 
<dd> <pre>$ mkosi vm -- -kernel /usr/lib/systemd/boot/efi/systemd-bootx64.efi
    </pre> </dd>
</dl>
<p>In this scenario, the kernel is loaded from the ESP in the image by <b>systemd-boot</b>.</p> <h2>REQUIREMENTS</h2>
<ul> <li>mkosi requires a Linux kernel that provides <b>mount_setattr()</b> which was introduces in 5.12.</li> <li>mkosi currently requires systemd 254 or newer to build bootable disk images.</li> <li>mkosi requires various dependencies to be installed. If a tools tree is used, (see the <b>ToolsTree=</b> documentation for more information), then mkosi will download all of its dependencies (except python and a package manager) itself. Otherwise, you’ll need to install the required dependencies on your system. You can run <b>mkosi dependencies</b> to get a list of the basic required dependencies. For regular mkosi use, we strongly recommend using a tools tree.</li> <li>On Debian/Kali/Ubuntu it might be necessary to install the <b>ubuntu-keyring</b>, <b>ubuntu-archive-keyring</b>, <b>kali-archive-keyring</b> and/or <b>debian-archive-keyring</b> packages explicitly, in addition to <b>apt</b>, depending on what kind of distribution images you want to build.</li> <li>The minimum required Python version is 3.9.</li>
</ul> <h3>Unprivileged User Namespaces</h3>
<p>mkosi needs unrestricted abilities to create and act within Linux namespaces. Some distributions restrict the creation of, or capabilities within, user namespaces, which breaks mkosi.</p>
<p>For information about Ubuntu, which implements such restrictions using AppArmor, see https://ubuntu.com/blog/ubuntu-23-10-restricted-unprivileged-user-namespaces. To enable unprivileged user namespaces on Ubuntu, run the following commands:</p>
<dl> 
 
<dd> <pre>sudo sysctl -w kernel.apparmor_restrict_unprivileged_unconfined=0
sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0
    </pre> </dd>
</dl>
<p>To persist these sysctl settings across reboots, create <b>/etc/sysctl.d/unprivileged-userns.conf</b> with the following contents:</p>
<dl> 
 
<dd> <pre>kernel.apparmor_restrict_unprivileged_unconfined=0
kernel.apparmor_restrict_unprivileged_userns=0
    </pre> </dd>
</dl>
<p>For other systems, try researching the <b>kernel.unprivileged_userns_clone</b> or <b>user.max.user_namespace</b> sysctls.</p> <h2>FREQUENTLY ASKED QUESTIONS (FAQ)</h2>
<dl> 
<dt>•</dt> 
<dd>Why does <b>mkosi vm</b> with KVM not work on Debian/Kali/Ubuntu?</dd>
</dl> <p>While other distributions are OK with allowing access to <b>/dev/kvm</b>, on Debian/Kali/Ubuntu this is only allowed for users in the <b>kvm</b> group. Because <b>mkosi</b> unshares a user namespace when running unprivileged, even if the calling user was in the kvm group, when <b>mkosi</b> unshares the user namespace to run unprivileged, it loses access to the <b>kvm</b> group and by the time we start <b>qemu</b> we don’t have access to <b>/dev/kvm</b> anymore. As a workaround, you can change the permissions of the device nodes to <b>0666</b> which is sufficient to make KVM work unprivileged. To persist these settings across reboots, copy <b>/usr/lib/tmpfiles.d/static-nodes-permissions.conf</b> to <b>/etc/tmpfiles.d/static-nodes-permissions.conf</b> and change the mode of <b>/dev/kvm</b> from <b>0660</b> to <b>0666</b>.</p> <dl> 
<dt>•</dt> 
<dd>How do I add a regular user to an image?</dd>
</dl> <p>You can use the following snippet in a post-installation script:</p>
<dl> 
 
<dd> <pre>useradd --create-home --user-group $USER --password &quot;$(openssl passwd -stdin -6 &lt;$USER_PASSWORD_FILE)&quot;
    </pre> </dd>
</dl>
<p>Note that from systemd v256 onwards, if enabled, <b>systemd-homed-firstboot.service</b> will prompt to create a regular user on first boot if there are no regular users.</p> <dl> 
<dt>•</dt> 
<dd>Why do I see failures to chown files when building images?</dd>
</dl> <p>When not running as root, your user is not able to change ownership of files to arbitrary owners. Various distributions still ship files in their packages that are not owned by the root user. When not running as root, mkosi maps the current user to root when invoking package managers, which means that changing ownership to root will work but changing ownership to any other user or group will fail.</p>
<p>Note that chown calls are only suppressed when running package managers, but not when running scripts. If this is required, e.g. for a build script, you can set the <b>MKOSI_CHROOT_SUPPRESS_CHOWN</b> variable to a true value (<b>1</b>, <b>yes</b>, <b>true</b>) to suppress chown calls in <b>mkosi-chroot</b> and <b>.chroot</b> scripts.</p>
<p>If this behavior causes applications running in your image to misbehave, you can consider running <b>mkosi</b> as root which avoids this problem. Alternatively, if running <b>mkosi</b> as root is not desired, you can use <b>unshare --map-auto --map-current-user --setuid 0</b> <b>--setgid 0</b> to become root in a user namespace with more than one user assuming the UID/GID mappings in <b>/etc/subuid</b> and <b>/etc/subgid</b> are configured correctly. Note that running mkosi as root or with <b>unshare</b> means that all output files produced by <b>mkosi</b> will not be owned by your current user anymore.</p>
<p>Note that for systemd services that need directories in <b>/var</b> owned by the service user and group, an alternative to shipping these directories in packages or creating them via systemd-tmpfiles is to use <b>StateDirectory=</b>, <b>CacheDirectory=</b> or <b>LogsDirectory=</b> in the service file which instructs systemd to create the directory when it first starts the service.</p>
<p>Alternatively, the <b>z</b> or <b>Z</b> directives for <b>systemd-tmpfiles</b> can be used to chown various directories and files to their owning user when the system first boots up.</p> <dl> 
<dt>•</dt> 
<dd>Why does <b>portablectl inspect &lt;image&gt;</b>/<b>systemd-dissect</b> <b>&lt;image&gt;</b> say my portable service isn’t one?</dd>
</dl> <p><b>systemd-dissect</b> and<b>portablectl inspect</b> check for <b>PORTABLE_PREFIXES=</b> in <b>os-release</b> and if the key is missing, will fail to recognise a portable service as one, showing ✗ under <i>Use as</i> for in the case of <b>systemd-dissect</b> or <b>n/a</b> under <i>Portable Service</i> for <b>portablectl</b>.</p>
<p>Since there is no good default to set for this key and the generated portable service images will still attach properly, even when the key is not set, <b>mkosi</b> doesn’t set one.</p>
<p>You can set <b>PORTABLE_PREFIXES=</b> by setting <b>Environment=PORTABLE_PREFIXES=XXX</b> in your mkosi config.</p> <h2>REFERENCES</h2>
<ul> <li><a href="https://github.com/systemd/mkosi/">Primary mkosi git repository on GitHub</a></li> <li><a href="https://0pointer.net/blog/mkosi-a-tool-for-generating-os-images.html">mkosi — A Tool for Generating OS Images</a> introductory blog post by Lennart Poettering</li> <li><a href="https://lwn.net/Articles/726655/">The mkosi OS generation tool</a> story on LWN</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b>systemd-repart</b>(8), <b><a href="/docs/linux/man/8-dnf/">dnf</a></b>(8)</p>

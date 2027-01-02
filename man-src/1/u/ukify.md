---
title: "ukify(1)"
name: "ukify"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ukify/"
description: "ukify – Combine components into a signed Unified Kernel Image for UEFI systems"
---

<p>ukify – Combine components into a signed Unified Kernel Image for UEFI systems</p> <h2>SYNOPSIS</h2>
<p>ukify [OPTIONS...] build</p><p>ukify [OPTIONS...] genkey</p><p>ukify [OPTIONS...] inspect FILE...</p><h2>DESCRIPTION</h2>
<p><b>ukify</b> is a tool whose primary purpose is to combine components (usually a kernel, an initrd, and the <b><a href="/docs/linux/man/7-systemd-stub/">systemd-stub</a></b>(7) UEFI stub) to create a <b>UAPI.5 Unified Kernel Image (UKI)</b>[1] — a single PE binary that boots the system. When the UKI is executed, the stub extracts and boots the embedded linux kernel. The UKI can be started directly by the firmware or through a boot loader. When used with <b>qemu</b>[2], a UKI can also be executed through &quot;direct kernel boot&quot;, see example below.</p>
<p><b>ukify</b> can also be used generate other types of UKI-like images, in particular extensions. See the description of the <b>build</b> verb below. <b>ukify</b> can also generate certificates and keys for SecureBoot and PCR signing, see the description of the <b>genkey</b> verb below. <b>ukify</b> can also print detailed information about unified kernel images, see the description of <b>inspect</b> verb below.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p> <h3>build</h3>
<p>This command creates a Unified Kernel Image. The two primary options that should be specified for the <b>build</b> verb are <i>Linux=</i>/<b>--linux=</b>, and <i>Initrd=</i>/<b>--initrd=</b>. <i>Initrd=</i> accepts multiple whitespace-separated paths and <b>--initrd=</b> can be specified multiple times.</p>
<p>Additional sections will be inserted into the UKI, either automatically or only if a specific option is provided. See the discussions of <i>Microcode=</i>/<b>--microcode=</b>, <i>Cmdline=</i>/<b>--cmdline=</b>, <i>OSRelease=</i>/<b>--os-release=</b>, <i>DeviceTree=</i>/<b>--devicetree=</b>, <i>DeviceTreeAuto=</i>/<b>--devicetree-auto=</b>, <i>HWIDs=</i>/<b>--hwids=</b>, <i>Splash=</i>/<b>--splash=</b>, <i>PCRPKey=</i>/<b>--pcrpkey=</b>, <i>Uname=</i>/<b>--uname=</b>, <i>SBAT=</i>/<b>--sbat=</b>, and <b>--section=</b> below.</p>
<p><b>ukify</b> can also be used to assemble a PE binary that is not executable but contains auxiliary data, for example additional kernel command line entries.</p>
<p>If PCR signing keys are provided via the <i>PCRPrivateKey=</i>/<b>--pcr-private-key=</b> and <i>PCRPublicKey=</i>/<b>--pcr-public-key=</b> or <i>PCRCertificate=</i>/<b>--pcr-certificate=</b> options, PCR values that will be seen after booting with the given kernel, initrd, and other sections, will be calculated, signed, and embedded in the UKI. <b>systemd-measure</b>(1) is used to perform this calculation and signing.</p>
<p>The calculation of PCR values is done for specific boot phase paths. Those can be specified with the <i>Phases=</i>/<b>--phases=</b> option. If not specified, the default provided by <b>systemd-measure</b> is used. It is also possible to specify the <i>PCRPrivateKey=</i>/<b>--pcr-private-key=</b>, <i>PCRPublicKey=</i>/<b>--pcr-public-key=</b> or <i>PCRCertificate=</i>/<b>--pcr-certificate=</b>, and <i>Phases=</i>/<b>--phases=</b> arguments more than once. Signatures will then be performed with each of the specified keys. On the command line, when both <b>--phases=</b> and <b>--pcr-private-key=</b> are used, they must be specified the same number of times, and then the n-th boot phase path set will be signed by the n-th key. This can be used to build different trust policies for different phases of the boot. In the config file, <i>PCRPrivateKey=</i>, <i>PCRPublicKey=</i>, and <i>Phases=</i> are grouped into separate sections, describing separate boot phases. If one of <i>SigningEngine=</i>/<b>--signing-engine=</b> or <i>SigningProvider=</i>/<b>--signing-provider=</b> is specified, then the private key arguments will be passed verbatim to <b>openssl</b>(1) as URIs, and the public key arguments will be loaded as X.509 certificates, so that signing can be performed with an OpenSSL engine or provider respectively.</p>
<p>If a SecureBoot signing key is provided via the <i>SecureBootPrivateKey=</i>/<b>--secureboot-private-key=</b> option, the resulting PE binary will be signed as a whole, allowing the resulting UKI to be trusted by SecureBoot. Also see the discussion of automatic enrollment in <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7).</p>
<p>If the stub and/or the kernel contain &quot;.sbat&quot; sections they will be merged in the UKI so that revocation updates affecting either are considered when the UKI is loaded by Shim. For more information on SBAT see <b>Shim documentation</b>[3].</p> <h3>genkey</h3>
<p>This command creates the keys for PCR signing and the key and certificate used for SecureBoot signing. The same configuration options that determine what keys and in which paths will be needed for signing when <b>build</b> is used, here determine which keys will be created. See the discussion of <i>PCRPrivateKey=</i>/<b>--pcr-private-key=</b>, <i>PCRPublicKey=</i>/<b>--pcr-public-key=</b>, and <i>SecureBootPrivateKey=</i>/<b>--secureboot-private-key=</b> below.</p>
<p>The output files must not exist.</p> <h3>inspect</h3>
<p>Display information about the sections in a given binary or binaries. If <b>--all</b> is given, all sections are shown. Otherwise, if <b>--section=</b> option is specified at least once, only those sections are shown. Otherwise, well-known sections that are typically included in an UKI are shown. For each section, its name, size, and sha256-digest is printed. For text sections, the contents are printed.</p>
<p>Also see the description of <b>-j</b>/<b>--json=</b> and <b>--section=</b>.</p>
<p>Other tools that may be useful for inspect UKIs: <b><a href="/docs/linux/man/1-llvm-objdump/">llvm-objdump</a></b>(1) <b>-p</b> and <b>pe-inspect</b>.</p> <h2>CONFIGURATION SETTINGS</h2>
<p>Settings can appear in configuration files (the syntax with <i>SomeSetting=</i><i></i><i>value</i>) and on the command line (the syntax with <b>--some-setting=</b><b></b><i>value</i>). For some command line parameters, a single-letter shortcut is also allowed. In the configuration files, the setting must be in the appropriate section, so the descriptions are grouped by section below. When the same setting appears in the configuration file and on the command line, generally the command line setting has higher priority and overwrites the config file setting completely. If some setting behaves differently, this is described below.</p>
<p>If no config file is provided via the option <b>--config=</b><b></b><i>PATH</i>, <b>ukify</b> will try to look for a default configuration file in the following paths in this order: /etc/systemd/ukify.conf, /run/systemd/ukify.conf, /usr/local/lib/systemd/ukify.conf, and /usr/lib/systemd/ukify.conf, and then load the first one found. <b>ukify</b> will proceed normally if no configuration file is specified and no default one is found.</p>
<p>The <i>LINUX</i> and <i>INITRD</i> positional arguments, or the equivalent <i>Linux=</i> and <i>Initrd=</i> settings, are optional. If more than one initrd is specified, they will all be combined into a single PE section. This is useful to, for example, prepend microcode before the actual initrd.</p>
<p>The following options and settings are understood:</p> <h3>Command line-only options</h3>
<p><b>--config=</b><b></b><i>PATH</i></p>
<p>Load configuration from the given config file. In general, settings specified in the config file have lower precedence than the settings specified via options. In cases where the command line option does not fully override the config file setting are explicitly mentioned in the descriptions of individual options.</p><p>Added in version 254.</p> <p><b>--measure</b>, <b>--no-measure</b></p>
<p>Enable or disable a call to <b>systemd-measure</b>(1) to print pre-calculated PCR values. Defaults to false.</p><p>Added in version 253.</p> <p><b>--policy-digest</b>, <b>--no-policy-digest</b></p>
<p>Enable or disable a call to <b>systemd-measure</b>(1) to print pre-calculated TPM2 policy digests. Useful for offline signing of PCR policies. Defaults to false.</p><p>Added in version 258.</p> <p><b>--section=</b><b></b><i>NAME</i><b>:</b><b></b><i>TEXT</i><b>|</b><b></b><i>@PATH</i>, <b>--section=</b><b></b><i>NAME</i><b>:text|binary</b><b>[@</b><i>PATH</i>]</p>
<p>For all verbs except <b>inspect</b>, the first syntax is used. Specify an arbitrary additional section &quot;<i>NAME</i>&quot;. The argument may be a literal string, or &quot;@&quot; followed by a path name. This option may be specified more than once. Any sections specified in this fashion will be inserted (in order) before the &quot;.linux&quot; section which is always last.</p><p>For the <b>inspect</b> verb, the second syntax is used. The section <i>NAME</i> will be inspected (if found). If the second argument is &quot;text&quot;, the contents will be printed. If the third argument is given, the contents will be saved to the file named <i>PATH</i>.</p>
<p>Note that the name is used as-is, and if the section name should start with a dot, it must be included in <i>NAME</i>.</p>
<p>Added in version 253.</p> <p><b>--join-profile=</b><b></b><i>PATH</i></p>
<p>Takes a path to an existing PE file containing an additional profile to add to the unified kernel image. The profile can be generated beforehand with <b>ukify</b>. The profile does not need to be signed or contain PCR measurements. All UKI PE sections of the specified PE file are copied into the generated UKI. This is useful for generating multi-profile UKIs. Note that this only copies PE sections that are defined by the UKI specification, and ignores any other, for example &quot;.text&quot; or similar.</p><p>Added in version 257.</p> <p><b>--sign-profile=</b><b></b><i>ID</i></p>
<p>Takes a profile ID for which signed PCR measurements should be generated by ukify. This option can be used together with <b>--join-profile=</b> when building the final unified kernel image. If not specified, signed PCR measurements will be added for all profiles.</p><p>Added in version 258.</p> <p><b>--join-pcrsig=</b><b></b><i>PATH</i>, <b>--pcrsig=</b><b></b><i>TEXT</i><b>|</b><b></b><i>@PATH</i></p>
<p><b>--join-pcrsig=</b> takes a path to an existing PE file containing a previously built UKI. <b>--pcrsig=</b> takes a path to an existing pcrsig JSON blob, or a verbatim inline blob. They must be used together, and without specifying any other UKI section parameters. <b>ukify</b> will attach the pcrsig JSON blob to the UKI. This is useful in combination with <b>--policy-digest</b> to create a UKI and then sign the TPM2 policy digests offline.</p><p>Added in version 258.</p> <p><b>--tools=</b><b></b><i>DIRS</i></p>
<p>Specify one or more directories with helper tools. <b>ukify</b> will look for helper tools in those directories first, and if not found, try to load them from <i>$PATH</i> in the usual fashion.</p><p>Added in version 253.</p> <p><b>--output=</b><b></b><i>FILENAME</i></p>
<p>The output filename. If not specified, the name of the <i>LINUX</i> argument, with the suffix &quot;.unsigned.efi&quot; or &quot;.signed.efi&quot; will be used, depending on whether signing for SecureBoot was performed.</p><p>Added in version 253.</p> <p><b>--summary</b></p>
<p>Print a summary of loaded config and exit. This is useful to check how the options from the configuration file and the command line are combined.</p><p>Added in version 254.</p> <p><b>--all</b></p>
<p>Print all sections (with <b>inspect</b> verb).</p><p>Added in version 255.</p> <p><b>--json</b></p>
<p>Generate JSON output (with <b>inspect</b> verb). The output is an object whose keys are the names of the sections shared between all profiles (i.e. those preceding the first &quot;.profile&quot; section), each mapping to an object describing the section by its &quot;size&quot; and &quot;sha256&quot;, plus a &quot;text&quot; field for textual sections. UKI sections that can occur multiple times (in the same profile) are represented as array. If the image contains profiles, an additional &quot;_profiles&quot; key holds an array with one object per profile, each keyed by section name in the same way (starting with its &quot;.profile&quot; section).</p><p>Added in version 255.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h3>[UKI] section</h3>
<p><i>Linux=</i><i></i><i>LINUX</i>, <b>--linux=</b><b></b><i>LINUX</i></p>
<p>A path to the kernel binary.</p><p>Added in version 254.</p> <p><i>OSRelease=</i><i></i><i>TEXT</i><i>|</i><i></i><i>@PATH</i>, <b>--os-release=</b><b></b><i>TEXT</i><b>|</b><b></b><i>@PATH</i></p>
<p>The os-release description (the &quot;.osrel&quot; section). The argument may be a literal string, or &quot;@&quot; followed by a path name. If not specified, the <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) file will be picked up from the host system. If explicitly set to an empty string, the &quot;.osrel&quot; section is omitted from the UKI (this is not recommended in most cases, and causes the resulting artifact to not be recognized as a UKI by other tools like <b>kernel-install</b> and <b>bootctl</b>).</p><p>Added in version 253.</p> <p><i>Cmdline=</i><i></i><i>TEXT</i><i>|</i><i></i><i>@PATH</i>, <b>--cmdline=</b><b></b><i>TEXT</i><b>|</b><b></b><i>@PATH</i></p>
<p>The kernel command line (the &quot;.cmdline&quot; section). The argument may be a literal string, or &quot;@&quot; followed by a path name. If not specified, no command line will be embedded.</p><p>Added in version 253.</p> <p><i>Initrd=</i><i></i><i>INITRD</i><i>...</i>, <b>--initrd=</b><b></b><i>LINUX</i></p>
<p>Zero or more initrd paths. In the configuration file, items are separated by whitespace. The initrds are combined in the order of specification, with the initrds specified in the config file first.</p><p>Added in version 254.</p> <p><i>Microcode=</i><i></i><i>UCODE</i>, <b>--microcode=</b><b></b><i>UCODE</i></p>
<p>Path to initrd containing microcode updates. If not specified, the section will not be present.</p><p>Added in version 256.</p> <p><i>Splash=</i><i></i><i>PATH</i>, <b>--splash=</b><b></b><i>PATH</i></p>
<p>A picture to display during boot (the &quot;.splash&quot; section). The argument is a path to a BMP file. If not specified, the section will not be present.</p><p>Added in version 253.</p> <p><i>DeviceTree=</i><i></i><i>PATH</i>, <b>--devicetree=</b><b></b><i>PATH</i></p>
<p>The devicetree description (the &quot;.dtb&quot; section). The argument is a path to a compiled binary DeviceTree file. If not specified, the section will not be present.</p><p>Added in version 253.</p> <p><i>DeviceTreeAuto=</i><i></i><i>PATH</i><i>...</i>, <b>--devicetree-auto=</b><b></b><i>PATH</i></p>
<p>Zero or more automatically selectable DeviceTree files. In the configuration file, items are separated by whitespace. Each DeviceTree will be in a separate &quot;.dtbauto&quot; section.</p><p>Added in version 257.</p> <p><i>HWIDs=</i><i></i><i>PATH</i>, <b>--hwids=</b><b></b><i>PATH</i></p>
<p>The hardware ID device table (the &quot;.hwids&quot; section). The argument is a path to a directory with JSON HWID device description files. Each file needs to contain a single JSON object with a &quot;name&quot;, &quot;compatible&quot; and &quot;hwids&quot; keys. The &quot;name&quot; and &quot;compatible&quot; keys must have string values and the &quot;hwids&quot; key must have a list of strings as value, where the strings must be valid UUIDs that represent CHIDs/HWIDs. Example:</p> <pre>{
    &quot;type&quot;: &quot;devicetree&quot;,
    &quot;name&quot;: &quot;Example Laptop 16 Gen 7&quot;,
    &quot;compatible&quot;: &quot;example,laptop-16-g7&quot;,
    &quot;hwids&quot;: [
        &quot;5dc05bf4-01f6-4089-b464-a08c47ea9295&quot;,
        &quot;3e3f8f3c-2003-46f2-811c-85554f7d5952&quot;
    ]
}</pre> <p>Here &quot;Example Laptop 16 Gen 7&quot; is the device &quot;name&quot; (as defined by the manufacturer), &quot;example,laptop-16-g7&quot; is the &quot;compatible&quot; (as defined by the kernel) and &quot;hwids&quot; is an array of CHIDs/HWIDs (extracted i.e. from <b>fwupdtool hwids</b> output). If not specified, and the &quot;/usr/lib/systemd/boot/hwids/[EFI_ARCH]/&quot; directory exists, then the section will be automatically populated from that directory (specify an empty string as the parameter for this option to disable this behavior), otherwise it will not be present. It is recommended to specify this parameter if automatically selectable DeviceTrees are to be used.</p>
<p>Added in version 257.</p> <p><i>Uname=</i><i></i><i>VERSION</i>, <b>--uname=</b><b></b><i>VERSION</i></p>
<p>Specify the kernel version (as in <b>uname -r</b>, the &quot;.uname&quot; section). If not specified, an attempt will be made to extract the version string from the kernel image. It is recommended to pass this explicitly if known, because the extraction is based on heuristics and not very reliable. If not specified and extraction fails, the section will not be present.</p><p>Added in version 253.</p> <p><i>SBAT=</i><i></i><i>TEXT</i><i>|</i><i></i><i>@PATH</i>, <b>--sbat=</b><b></b><i>TEXT</i><b>|</b><b></b><i>@PATH</i></p>
<p>SBAT metadata associated with the UKI or addon. SBAT policies are useful to revoke whole groups of UKIs or addons with a single, static policy update that does not take space in DBX/MOKX. If not specified manually, a default metadata entry consisting of</p> <pre>uki,1,UKI,uki,1,https://uapi-group.org/specifications/specs/unified_kernel_image/</pre> <p>for UKIs and</p>
 <pre>uki-addon,1,UKI Addon,addon,1,https://www.freedesktop.org/software/systemd/man/latest/systemd-stub.html</pre> <p>for addons will be used, to ensure it is always possible to revoke them. For more information on SBAT see <b>Shim documentation</b>[3].</p>
<p>Added in version 254.</p> <p><i>PCRPKey=</i><i></i><i>PATH</i>, <b>--pcrpkey=</b><b></b><i>PATH</i></p>
<p>A path to a public key to embed in the &quot;.pcrpkey&quot; section. If not specified, and there's exactly one <i>PCRPublicKey=</i>/<b>--pcr-public-key=</b> or <i>PCRCertificate=</i>/<b>--pcr-certificate=</b> argument, that key will be used. Otherwise, the section will not be present.</p><p>Added in version 253.</p> <p><i>Profile=</i><i></i><i>PATH</i>, <b>--profile=</b><b></b><i>PATH</i></p>
<p>A path to a UKI profile to place in an &quot;.profile&quot; section. This option is useful for creating multi-profile UKIs, and is typically used in combination with <b>--join-profile=</b>, to extend the specified UKI with an additional profile.</p><p>Added in version 257.</p> <p><i>PCRBanks=</i><i></i><i>PATH</i>, <b>--pcr-banks=</b><b></b><i>PATH</i></p>
<p>A comma or space-separated list of PCR banks to sign a policy for. If not present, all known banks will be used (&quot;sha1&quot;, &quot;sha256&quot;, &quot;sha384&quot;, &quot;sha512&quot;), which will fail if not supported by the system.</p><p>Added in version 253.</p> <p><i>SecureBootSigningTool=</i><i></i><i>SIGNER</i>, <b>--signtool=</b><b></b><i>SIGNER</i></p>
<p>Whether to use &quot;sbsign&quot;, &quot;pesign&quot;, or &quot;systemd-sbsign&quot;. Depending on this choice, different parameters are required in order to sign an image. Defaults to &quot;sbsign&quot;.</p><p>Added in version 254.</p> <p><i>SecureBootPrivateKey=</i><i></i><i>SB_KEY</i>, <b>--secureboot-private-key=</b><b></b><i>SB_KEY</i></p>
<p>A path to a private key to use for signing of the resulting binary. If the <i>SigningEngine=</i>/<b>--signing-engine=</b> or <i>SigningProvider=</i>/<b>--signing-provider=</b> option is used, this may also be an engine or provider specific designation. This option is required by <i>SecureBootSigningTool=sbsign</i>/<b>--signtool=sbsign</b> and <i>SecureBootSigningTool=systemd-sbsign</i>/<b>--signtool=systemd-sbsign</b>.</p><p>Added in version 253.</p> <p><i>SecureBootCertificate=</i><i></i><i>SB_CERT</i>, <b>--secureboot-certificate=</b><b></b><i>SB_CERT</i></p>
<p>A path to a certificate to use for signing of the resulting binary. If the <i>SigningEngine=</i>/<b>--signing-engine=</b> or <i>SigningProvider=</i>/<b>--signing-provider=</b> option is used, this may also be an engine or provider specific designation. This option is required by <i>SecureBootSigningTool=sbsign</i>/<b>--signtool=sbsign</b> and <i>SecureBootSigningTool=systemd-sbsign</i>/<b>--signtool=systemd-sbsign</b>.</p><p>Added in version 253.</p> <p><i>SecureBootCertificateDir=</i><i></i><i>SB_PATH</i>, <b>--secureboot-certificate-dir=</b><b></b><i>SB_PATH</i></p>
<p>A path to a nss certificate database directory to use for signing of the resulting binary. Takes effect when <i>SecureBootSigningTool=pesign</i>/<b>--signtool=pesign</b> is used. Defaults to /etc/pki/pesign.</p><p>Added in version 254.</p> <p><i>SecureBootCertificateName=</i><i></i><i>SB_CERTNAME</i>, <b>--secureboot-certificate-name=</b><b></b><i>SB_CERTNAME</i></p>
<p>The name of the nss certificate database entry to use for signing of the resulting binary. This option is required by <i>SecureBootSigningTool=pesign</i>/<b>--signtool=pesign</b>.</p><p>Added in version 254.</p> <p><i>SecureBootCertificateValidity=</i><i></i><i>DAYS</i>, <b>--secureboot-certificate-validity=</b><b></b><i>DAYS</i></p>
<p>Period of validity (in days) for a certificate created by <b>genkey</b>. Defaults to 3650, i.e. 10 years.</p><p>Added in version 254.</p> <p><i>SigningEngine=</i><i></i><i>ENGINE</i>, <b>--signing-engine=</b><b></b><i>ENGINE</i></p>
<p>An OpenSSL engine to be used for signing the resulting binary and PCR measurements, see <b>openssl-engine</b>(1).</p><p>Added in version 253.</p> <p><i>SigningProvider=</i><i></i><i>PROVIDER</i>, <b>--signing-provider=</b><b></b><i>PROVIDER</i></p>
<p>An OpenSSL provider to be used for signing the resulting binary and PCR measurements, see <b>provider</b>(7). This option can only be used when <b>systemd-sbsign</b> is used as the signing tool.</p><p>Added in version 257.</p> <p><i>CertificateProvider=</i><i></i><i>PROVIDER</i>, <b>--certificate-provider=</b><b></b><i>PROVIDER</i></p>
<p>An OpenSSL provider to be used for loading the certificate used to sign the resulting binary and PCR measurements, see <b>provider</b>(7). This option can only be used when <b>systemd-sbsign</b> is used as the signing tool.</p><p>Added in version 257.</p> <p><i>SignKernel=</i><i></i><i>BOOL</i>, <b>--sign-kernel</b>, <b>--no-sign-kernel</b></p>
<p>Override the detection of whether to sign the Linux binary itself before it is embedded in the combined image. If not specified, it will be signed if a SecureBoot signing key is provided via the <i>SecureBootPrivateKey=</i>/<b>--secureboot-private-key=</b> option and the binary has not already been signed. If <i>SignKernel=</i>/<b>--sign-kernel</b> is true, and the binary has already been signed, the signature will be appended anyway.</p><p>Added in version 253.</p> <h3>[PCRSignature:<i>NAME</i>] section</h3>
<p>In the config file, those options are grouped by section. On the command line, they must be specified in the same order. The sections specified in both sources are combined.</p>
<p><i>PCRPrivateKey=</i><i></i><i>PATH</i>, <b>--pcr-private-key=</b><b></b><i>PATH</i></p>
<p>A private key to use for signing PCR policies. On the command line, this option may be specified more than once, in which case multiple signatures will be made.</p><p>Added in version 253.</p> <p><i>PCRPublicKey=</i><i></i><i>PATH</i>, <b>--pcr-public-key=</b><b></b><i>PATH</i></p>
<p>A public key to use for signing PCR policies.</p><p>On the command line, this option may be specified more than once, similarly to the <b>--pcr-private-key=</b> option. If not present, the public keys will be extracted from the private keys. On the command line, if present, this option must be specified the same number of times as the <b>--pcr-private-key=</b> option. Cannot be specified if <b>--pcr-certificate=</b> is used.</p>
<p>Added in version 253.</p> <p><i>PCRCertificate=</i><i></i><i>PATH</i>, <b>--pcr-certificate=</b><b></b><i>PATH</i></p>
<p>An X.509 certificate to use for signing PCR policies.</p><p>On the command line, this option may be specified more than once, similarly to the <b>--pcr-private-key=</b> option. If not present, the public keys will be extracted from the private keys. On the command line, if present, this option must be specified the same number of times as the <b>--pcr-private-key=</b> option. Cannot be specified if <b>--pcr-public-key=</b> is used.</p>
<p>Added in version 258.</p> <p><i>Phases=</i><i></i><i>LIST</i>, <b>--phases=</b><b></b><i>LIST</i></p>
<p>A comma or space-separated list of colon-separated phase paths to sign a policy for. Each set of boot phase paths will be signed with the corresponding private key. If not present, the default of <b>systemd-measure</b>(1) will be used.</p><p>On the command line, when this argument is present, it must appear the same number of times as the <b>--pcr-private-key=</b> option.</p>
<p>Added in version 253.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Minimal invocation</b></p>
 <pre>$ ukify build \
      --linux=/lib/modules/6.0.9-300.fc37.x86_64/vmlinuz \
      --initrd=/some/path/initramfs-6.0.9-300.fc37.x86_64.img \
      --cmdline='quiet rw'</pre> <p>This creates an unsigned UKI ./vmlinuz.unsigned.efi.</p>
<p><b>Example 2. Direct kernel boot in a virtual machine</b></p>
<p>When using <b>qemu</b>[2] with <b>OVMF</b>[4] (UEFI Firmware for virtual machines) the <b>-kernel</b> switch can be used directly with a UKI. Example:</p>
<p><b>qemu-kvm -drive if=pflash,format=qcow2,readonly=on,file=/usr/share/edk2/ovmf/OVMF_CODE_4M.qcow2 -kernel </b><b>./vmlinuz.unsigned.efi</b><b> </b><b></b><i>[ ... ]</i><b> </b></p>
<p>(The path to the firmware file might need to be adjusted depending on the distribution.) Usually, another <b>-drive</b> argument would to be used to attach an actual disk image, but this is not required.</p>
<p><b>Example 3. All the bells and whistles</b></p>
 <pre>$ ukify build \
      --linux=/lib/modules/6.0.9-300.fc37.x86_64/vmlinuz \
      --initrd=early_cpio \
      --initrd=/some/path/initramfs-6.0.9-300.fc37.x86_64.img \
      --sbat='sbat,1,SBAT Version,sbat,1,https://github.com/rhboot/shim/blob/main/SBAT.md
      uki.author.myimage,1,UKI for System,uki.author.myimage,1,https://uapi-group.org/specifications/specs/unified_kernel_image/' \
      --pcr-private-key=tpm2-pcr-initrd-private-key.pem \
      --pcr-public-key=tpm2-pcr-initrd-public-key.pem \
      --phases='enter-initrd' \
      --pcr-private-key=tpm2-pcr-private-key-system.pem \
      --pcr-public-key=tpm2-pcr-public-key-system.pem \
      --phases='enter-initrd:leave-initrd enter-initrd:leave-initrd:sysinit \
                enter-initrd:leave-initrd:sysinit:ready' \
      --pcr-banks=sha384,sha512 \
      --secureboot-private-key=secureboot-private-key.pem \
      --secureboot-certificate=secureboot-certificate.pem \
      --sign-kernel \
      --cmdline='quiet rw rhgb'</pre> <p>This creates a signed UKI ./vmlinuz.signed.efi. The initrd section contains two concatenated parts, early_cpio and initramfs-6.0.9-300.fc37.x86_64.img. The policy embedded in the &quot;.pcrsig&quot; section will be signed for the initrd (the <b>enter-initrd</b> phase) with the key tpm2-pcr-initrd-private-key.pem, and for the main system (phases <b>leave-initrd</b>, <b>sysinit</b>, <b>ready</b>) with the key tpm2-pcr-private-key-system.pem. The Linux binary and the resulting combined image will be signed with the SecureBoot key secureboot-private-key.pem.</p>
<p><b>Example 4. All the bells and whistles, via a config file</b></p>
<p>This is the same as the previous example, but this time the configuration is stored in a file:</p>
 <pre>$ cat ukify.conf
[UKI]
Initrd=early_cpio
Cmdline=quiet rw rhgb
SecureBootPrivateKey=secureboot-private-key.pem
SecureBootCertificate=secureboot-certificate.pem
SignKernel=yes
PCRBanks=sha384,sha512
[PCRSignature:initrd]
PCRPrivateKey=tpm2-pcr-initrd-private-key.pem
PCRPublicKey=tpm2-pcr-initrd-public-key.pem
Phases=enter-initrd
[PCRSignature:system]
PCRPrivateKey=tpm2-pcr-private-key-system.pem
PCRPublicKey=tpm2-pcr-public-key-system.pem
Phases=enter-initrd:leave-initrd
       enter-initrd:leave-initrd:sysinit
       enter-initrd:leave-initrd:sysinit:ready
$ ukify -c ukify.conf build \
        --linux=/lib/modules/6.0.9-300.fc37.x86_64/vmlinuz \
        --initrd=/some/path/initramfs-6.0.9-300.fc37.x86_64.img</pre> <p>One &quot;initrd&quot; (early_cpio) is specified in the config file, and the other initrd (initramfs-6.0.9-300.fc37.x86_64.img) is specified on the command line. This may be useful for example when the first initrd contains microcode for the CPU and does not need to be updated when the kernel version changes, unlike the actual initrd.</p>
<p><b>Example 5. Kernel command line PE addon</b></p>
 <pre>ukify build \
      --secureboot-private-key=secureboot-private-key.pem \
      --secureboot-certificate=secureboot-certificate.pem \
      --cmdline='debug' \
      --sbat='sbat,1,SBAT Version,sbat,1,https://github.com/rhboot/shim/blob/main/SBAT.md
      uki-addon.author,1,UKI Addon for System,uki-addon.author,1,https://www.freedesktop.org/software/systemd/man/systemd-stub.html'
      --output=debug.addon.efi</pre> <p>This creates a signed PE binary that contains the additional kernel command line parameter &quot;debug&quot; with SBAT metadata referring to the owner of the addon.</p>
<p><b>Example 6. Decide signing policy, and create certificate and keys</b></p>
<p>First, let's create a configuration file that specifies what signatures shall be made:</p>
 <pre># cat &gt;/etc/kernel/uki.conf &lt;&lt;EOF
[UKI]
SecureBootPrivateKey=/etc/kernel/secureboot-private-key.pem
SecureBootCertificate=/etc/kernel/secureboot-certificate.pem
[PCRSignature:initrd]
Phases=enter-initrd
PCRPrivateKey=/etc/systemd/tpm2-pcr-initrd-private-key.pem
PCRPublicKey=/etc/systemd/tpm2-pcr-initrd-public-key.pem
[PCRSignature:system]
Phases=enter-initrd:leave-initrd enter-initrd:leave-initrd:sysinit
       enter-initrd:leave-initrd:sysinit:ready
PCRPrivateKey=/etc/systemd/tpm2-pcr-private-key-system.pem
PCRPublicKey=/etc/systemd/tpm2-pcr-public-key-system.pem
EOF</pre> <p>Next, we can generate the certificate and keys:</p>
 <pre># ukify genkey --config=/etc/kernel/uki.conf
Writing SecureBoot private key to /etc/kernel/secureboot-private-key.pem
Writing SecureBoot certificate to /etc/kernel/secureboot-certificate.pem
Writing private key for PCR signing to /etc/systemd/tpm2-pcr-initrd-private-key.pem
Writing public key for PCR signing to /etc/systemd/tpm2-pcr-initrd-public-key.pem
Writing private key for PCR signing to /etc/systemd/tpm2-pcr-private-key-system.pem
Writing public key for PCR signing to /etc/systemd/tpm2-pcr-public-key-system.pem</pre> <p>(Both operations need to be done as root to allow write access to /etc/kernel/.)</p>
<p>Subsequent invocations using the config file (<b>ukify build --config=/etc/kernel/uki.conf</b>) will use this certificate and key files. Note that the <b><a href="/docs/linux/man/8-kernel-install/">kernel-install</a></b>(8) plugin 60-ukify.install uses /etc/kernel/uki.conf by default, so after this file has been created, installations of kernels that create a UKI on the local machine using <b>kernel-install</b> will perform signing using this config.</p>
<p><b>Example 7. Multi-Profile UKI</b></p>
<p>First, create a few profiles:</p>
 <pre>$ ukify build \
      --profile='TITLE=Base' \
      --output=profile0.efi</pre> <p>Add a second profile (@1):</p>
 <pre>$ ukify build \
      --profile='TITLE=Boot into Storage Target Mode
ID=storagetm' \
      --cmdline='quiet rw rd.systemd.unit=storage-target-mode.target' \
      --output=profile1.efi</pre> <p>Add a third profile (@2):</p>
 <pre>$ ukify build \
      --profile='TITLE=Factory Reset
ID=factory-reset' \
      --cmdline='quiet rw systemd.unit=factory-reset.target' \
      --output=profile2.efi</pre> <p>Then, create a UKI and include all the generated profiles:</p>
 <pre>$ ukify build \
      --linux=/lib/modules/6.0.9-300.fc37.x86_64/vmlinuz \
      --initrd=/some/path/initramfs-6.0.9-300.fc37.x86_64.img \
      --cmdline='quiet rw' \
      --join-profile=profile0.efi \
      --join-profile=profile1.efi \
      --join-profile=profile2.efi \
      --output=base.efi</pre> <p>The resulting UKI base-with-profile-0-1-2.efi will now contain three profiles.</p>
<p><b>Example 8. Offline signing of pcrsig section</b></p>
<p>First, create a UKI and save the PCR JSON blob:</p>
 <pre>$ ukify build \
      --linux=/lib/modules/6.0.9-300.fc37.x86_64/vmlinuz \
      --initrd=/some/path/initramfs-6.0.9-300.fc37.x86_64.img \
      --cmdline='quiet rw' \
      --pcr-public-key=tpm2-pcr-initrd-public-key.pem \
      --policy-digest \
      --json=short \
      --output=base.efi &gt;base.pcrs</pre> <p>Then, sign the PCR digests offline and insert them in the JSON blob:</p>
 <pre>#!/usr/bin/python3
import base64, json, subprocess
priv_key = '/home/zbyszek/src/systemd/tpm2-pcr-private.pem'
base_file = 'base.pcrs'
base = json.load(open(base_file))
for bank,policies in base.items():
    for policy in policies:
        pol = base64.b16decode(policy['pol'].upper())
        call = subprocess.run(['openssl', 'dgst', f'-{bank}', '-sign', priv_key],
                              input=pol,
                              check=True,
                              capture_output=True)
        sig = base64.b64encode(call.stdout).decode()
        policy['sig'] = sig
print(json.dumps(base))</pre> <p>Finally, attach the updated JSON blob to the UKI:</p>
 <pre>$ ukify build \
      --join-pcrsig=base.efi \
      --pcrsig=@base.pcrs \
      --json=short \
      --output=base-signed.efi</pre> <p>The resulting UKI base-signed.efi will now contain the signed PCR digests.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-systemd-stub/">systemd-stub</a></b>(7), <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), <b>systemd-measure</b>(1), <b>systemd-pcrphase.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.5 Unified Kernel Image (UKI)</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/unified_kernel_image/</p>
<dl> 
<dt> 2.</dt> 
<dd>qemu</dd>
</dl>
<p>https://www.qemu.org/docs/master/</p>
<dl> 
<dt> 3.</dt> 
<dd>Shim documentation</dd>
</dl>
<p>https://github.com/rhboot/shim/blob/main/SBAT.md</p>
<dl> 
<dt> 4.</dt> 
<dd>OVMF</dd>
</dl>
<p>https://www.linux-kvm.org/downloads/lersek/ovmf-whitepaper-c770f8c.txt</p>

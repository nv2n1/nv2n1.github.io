---
title: "ostree.repo-config(5)"
name: "ostree-repo-config"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ostree-repo-config/"
description: "ostree.repo-config – OSTree repository configuration"
---

<p>ostree.repo-config – OSTree repository configuration</p> <h2>DESCRIPTION</h2>
<p>The config file in an OSTree repository is a &quot;keyfile&quot; in the <b>XDG Desktop Entry Specification</b>[1] format. It has several global flags, as well as zero or more remote entries which describe how to access remote repositories.</p>
<p>See <b>ostree.repo</b>(5) for more information about OSTree repositories.</p> <h2>[CORE] SECTION OPTIONS</h2>
<p>Repository-global options. The following entries are defined:</p>
<p><i>mode</i></p>
<p>One of bare, bare-user, bare-user-only, or archive-z2 (note that archive is used everywhere else.)</p>
<p><i>repo_version</i></p>
<p>Currently, this must be set to 1.</p>
<p><i>auto-update-summary</i></p>
<p>Boolean value controlling whether or not to automatically update the summary file after any ref is added, removed, or updated. Other modifications which may render a summary file stale (like static deltas, or collection IDs) do not currently trigger an auto-update.</p>
<p><i>commit-update-summary</i></p>
<p>This option is deprecated. Use auto-update-summary instead, for which this option is now an alias.</p>
<p><i>fsync</i></p>
<p>Boolean value controlling whether or not to ensure files are on stable storage when performing operations such as commits, pulls, and checkouts. Defaults to true.</p><p>If you disable fsync, OSTree will no longer be robust against kernel crashes or power loss.</p>
<p>You might choose to disable this for local development repositories, under the assumption they can be recreated from source. Similarly, you could disable for a mirror where you could re-pull.</p>
<p>For the system repository, you might choose to disable fsync if you have uninterruptable power supplies and a well tested kernel.</p> <p><i>per-object-fsync</i></p>
<p>By default, OSTree will batch fsync() after writing everything; however, this can cause latency spikes for other processes which are also invoking fsync(). Turn on this boolean to reduce potential latency spikes, at the cost of slowing down OSTree updates. You most likely want this on by default for &quot;background&quot; OS updates.</p>
<p><i>min-free-space-percent</i></p>
<p>Integer percentage value (0-99) that specifies a minimum percentage of total space (in blocks) in the underlying filesystem to keep free. The default value is 3, which is enforced when neither this option nor <i>min-free-space-size</i> are set.</p><p>If <i>min-free-space-size</i> is set to a non-zero value, <i>min-free-space-percent</i> is ignored. Note that, <i>min-free-space-percent</i> is not enforced on metadata objects. It is assumed that metadata objects are relatively small in size compared to content objects and thus kept outside the scope of this option.</p> <p><i>min-free-space-size</i></p>
<p>Value (in power-of-2 MB, GB or TB) that specifies a minimum space in the underlying filesystem to keep free. Examples of acceptable values: 500MB (524 288 000 bytes), 1GB (1 073 741 824 bytes), 1TB (1 099 511 627 776 bytes).</p><p>If this option is set to a non-zero value, and <i>min-free-space-percent</i> is also set, this option takes priority. Note that, <i>min-free-space-size</i> is not enforced on metadata objects. It is assumed that metadata objects are relatively small in size compared to content objects and thus kept outside the scope of this option.</p> <p><i>add-remotes-config-dir</i></p>
<p>Boolean value controlling whether new remotes will be added in the remotes configuration directory. Defaults to true for system ostree repositories. When this is false, remotes will be added in the repository's config file.</p><p>This only applies to repositories that use a remotes configuration directory such as system ostree repositories, which use /etc/ostree/remotes.d. Non-system repositories do not use a remotes configuration directory unless one is specified when the repository is opened.</p> <p><i>payload-link-threshold</i></p>
<p>An integer value that specifies a minimum file size for creating a payload link. By default it is disabled.</p>
<p><i>collection-id</i></p>
<p>A reverse DNS domain name under your control, which enables peer to peer distribution of refs in this repository. See the --collection-id section in <b>ostree-init</b>(1)</p>
<p><i>locking</i></p>
<p>Boolean value controlling whether or not OSTree does repository locking internally. This uses file locks and is hence for multiple process exclusion (e.g. Flatpak and OSTree writing to the same repository separately). This is enabled by default since 2018.5.</p>
<p><i>lock-timeout-secs</i></p>
<p>Integer value controlling the number of seconds to block while attempting to acquire a lock (see above). A value of -1 means block indefinitely. The default value is 300. This timeout is now regarded as a mistake; because it's likely to cause flakes. It's recommended to set it to -1, and have timeouts at a higher application level if desired.</p>
<p><i>default-repo-finders</i></p>
<p>Semicolon separated default list of finders (sources for refs) to use when pulling. This can be used to disable pulling from mounted filesystems, peers on the local network, or the Internet. However note that it only applies when a set of finders isn't explicitly specified, either by a consumer of libostree API or on the command line. Possible values: config, lan, and mount (or any combination thereof). If unset, this defaults to config;mount; (since the LAN finder is costly).</p>
<p><i>no-deltas-in-summary</i></p>
<p>Boolean value controlling whether OSTree should skip putting an index of available deltas in the summary file. Defaults to false.</p><p>Since 2020.7 OSTree can use delta indexes outside the summary file, making the summary file smaller (especially for larger repositories). However by default we still create the index in the summary file to make older clients work. If you know all clients will be 2020.7 later you can enable this to save network bandwidth.</p> <h2>[REMOTE NAME&quot;] SECTION OPTIONS&quot;</h2>
<p>Describes a remote repository location.</p>
<p><i>url</i></p>
<p>Must be present; declares URL for accessing metadata and content for remote. See also contenturl. The supported schemes are documented below.</p>
<p><i>contenturl</i></p>
<p>Declares URL for accessing content (filez, static delta parts). When specified, url is used just for metadata: summary, static delta &quot;superblocks&quot;.</p>
<p><i>branches</i></p>
<p>A list of strings. Represents the default configured branches to fetch from the remote when no specific branches are requested during a pull operation.</p>
<p><i>proxy</i></p>
<p>A string value, if given should be a URL for a HTTP proxy to use for access to this repository.</p>
<p><i>gpg-verify</i></p>
<p>A boolean value, defaults to true. Controls whether or not OSTree will require commits to be signed by a known GPG key. For more information, see the <b>ostree</b>(1) manual under GPG.</p>
<p><i>gpg-verify-summary</i></p>
<p>A boolean value, defaults to false. Controls whether or not OSTree will check if the summary is signed by a known GPG key. For more information, see the <b>ostree</b>(1) manual under GPG.</p>
<p><i>tls-permissive</i></p>
<p>A boolean value, defaults to false. By default, server TLS certificates will be checked against the system certificate store. If this variable is set, any certificate will be accepted.</p>
<p><i>tls-client-cert-path</i></p>
<p>Path to file for client-side certificate, to present when making requests to this repository.</p>
<p><i>tls-client-key-path</i></p>
<p>Path to file containing client-side certificate key, to present when making requests to this repository.</p>
<p><i>tls-ca-path</i></p>
<p>Path to file containing trusted anchors instead of the system CA database.</p>
<p><i>http2</i></p>
<p>A boolean value, defaults to true. By default, libostree will use HTTP2; setting this to false will disable it. May be useful to work around broken servers.</p>
<p><i>unconfigured-state</i></p>
<p>If set, pulls from this remote will fail with the configured text. This is intended for OS vendors which have a subscription process to access content.</p>
<p><i>custom-backend</i></p>
<p>If set, pulls from this remote via libostree will fail with an error that mentions the value. It is recommended to make this a software identifier token (e.g. &quot;examplecorp-fetcher&quot;), not freeform text (&quot;ExampleCorp Fetcher&quot;). This is intended to be used by higher level software that wants to fetch ostree commits via some other mechanism, while still reusing the core libostree infrastructure around e.g. signatures.</p> <h2>[SYSROOT] SECTION OPTIONS</h2>
<p>Options for the sysroot, which contains the OSTree repository, deployments, and stateroots. The following entries are defined:</p>
<p><i>readonly</i></p>
<p>A boolean value. If this is set to true, then the /sysroot mount point is mounted read-only. This is configured a legacy repository configuration and the equivalent option in ostree/prepare-root.conf should be used instead - see <b>ostree-prepare-root</b>(1).</p>
<p><i>bootloader</i></p>
<p>Configure the bootloader that OSTree uses when deploying the sysroot. This may take the values bootloader=none, bootloader=auto, bootloader=grub2, bootloader=syslinux, bootloader=uboot or bootloader=zipl. Default is auto.</p><p>If none, then OSTree will generate only BLS (Boot Loader Specification) fragments in sysroot/boot/loader/entries/ for the deployment.</p>
<p>If auto, then in addition to generating BLS fragments, OSTree will dynamically check for the existence of grub2, uboot, and syslinux bootloaders. If one of the bootloaders is found, then OSTree will generate a config for the bootloader found. For example, grub2-mkconfig is run for the grub2 case.</p>
<p>A specific bootloader type may also be explicitly requested by choosing grub2, syslinux, uboot or zipl.</p> <p><i>boot-counting-tries</i></p>
<p>Integer value controlling the number of maximum boot attempts. The boot counting data is stored in the name of the boot loader entry. A boot loader entry file name may contain a plus (+) followed by a number. This may optionally be followed by a minus (-) followed by a second number. The dot (.) and file name suffix (conf or efi) must immediately follow. More details in the <b>The Boot Loader Specification</b>[2]</p>
<p><i>bls-append-except-default</i></p>
<p>A semicolon separated string list of key-value pairs. For example: bls-append-except-default=key1=value1;key2=value2. These key-value pairs will be injected into the generated BLS fragments of the non-default deployments. In other words, the BLS fragment of the default deployment will be unaffected by bls-append-except-default.</p>
<p><i>bootprefix</i></p>
<p>A boolean value; defaults to false. If set to true, the bootloader entries generated will include /boot as a prefix. This will likely be turned on by default in the future.</p> <h2>[EX-INTEGRITY] SECTION OPTIONS</h2>
<p>The &quot;ex-&quot; prefix here signifies experimental options. The ex-integrity section contains options related to system integrity. Information about experimental options is canonically found in upstream tracking issues.</p> <h2>/ETC/OSTREE/REMOTES.D</h2>
<p>In addition to the /ostree/repo/config file, remotes may also be specified in /etc/ostree/remotes.d. The remote configuration file must end in .conf; files whose name does not end in .conf will be ignored.</p> <h2>REPOSITORY URL/CONTENTURL</h2>
<p>Originally, OSTree had just a url option for remotes. Since then, the contenturl option was introduced. Both of these support file, http, and https schemes.</p>
<p>Additionally, both of these can be prefixed with the string mirrorlist=, which instructs the client that the target url is a &quot;mirrorlist&quot; format, which is a plain text file of newline-separated URLs. Earlier URLs will be given precedence.</p>
<p>Note that currently, the tls-ca-path and tls-client-cert-path options apply to every HTTP request, even when contenturl and/or mirrorlist are in use. This may change in the future to only apply to metadata (i.e. url, not contenturl) fetches.</p> <h2>PER-REMOTE GPG KEYRINGS AND VERIFICATION</h2>
<p>OSTree supports a per-remote GPG keyring, as well as a gpgkeypath option. For more information see <b>ostree</b>(1). in the section GPG verification.</p> <h2>PER-REMOTE HTTP COOKIES</h2>
<p>Some content providers may want to control access to remote repositories via HTTP cookies. The <b>ostree remote add-cookie</b> and <b>ostree remote delete-cookie</b> commands will update a per-remote lookaside cookie jar, named $remotename.cookies.txt.</p> <h2>SEE ALSO</h2>
<p><b>ostree</b>(1), <b>ostree.repo</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Desktop Entry Specification</dd>
</dl>
<p>http://standards.freedesktop.org/desktop-entry-spec/latest/</p>
<dl> 
<dt> 2.</dt> 
<dd>The Boot Loader Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/boot_loader_specification/#boot-counting</p>

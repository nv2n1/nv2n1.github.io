---
title: "extension-release(5)"
name: "extension-release"
section: "5"
letter: "e"
url: "/docs/linux/man/5-extension-release/"
description: "os-release, initrd-release, extension-release – Operating system identification"
---

<p>os-release, initrd-release, extension-release – Operating system identification</p> <h2>SYNOPSIS</h2>
<p>/etc/os-release</p><p>/usr/lib/os-release</p><p>/etc/initrd-release</p><p>/usr/lib/extension-release.d/extension-release.IMAGE</p><h2>DESCRIPTION</h2>
<p>The /etc/os-release and /usr/lib/os-release files contain operating system identification data.</p>
<p>The format of os-release is a newline-separated list of environment-like shell-compatible variable assignments. It is possible to source the configuration from Bourne shell scripts, however, beyond mere variable assignments, no shell features are supported (this means variable expansion is explicitly not supported), allowing applications to read the file without implementing a shell compatible execution engine. Variable assignment values must be enclosed in double or single quotes if they include spaces, semicolons or other special characters outside of A–Z, a–z, 0–9. (Assignments that do not include these special characters may be enclosed in quotes too, but this is optional.) Shell special characters (&quot;$&quot;, quotes, backslash, backtick) must be escaped with backslashes, following shell style. All strings should be in UTF-8 encoding, and non-printable characters should not be used. Concatenation of multiple individually quoted strings is not supported. Lines beginning with &quot;#&quot; are treated as comments. Blank lines are permitted and ignored.</p>
<p>The file /etc/os-release takes precedence over /usr/lib/os-release. Applications should check for the former, and exclusively use its data if it exists, and only fall back to /usr/lib/os-release if that is missing. Applications should not combine the data from both files. /usr/lib/os-release is the recommended place to store OS release information as part of vendor trees. /etc/os-release should be a relative symlink to /usr/lib/os-release, to provide compatibility with applications only looking at /etc/. A relative symlink instead of an absolute symlink is necessary to avoid breaking the link in a chroot or initrd environment.</p>
<p>os-release contains data that is defined by the operating system vendor and should generally not be changed by the administrator.</p>
<p>As this file only encodes names and identifiers it should not be localized.</p>
<p>The /etc/os-release and /usr/lib/os-release files might be symlinks to other files, but it is important that the file is available from earliest boot on, and hence must be located on the root file system.</p>
<p>os-release must not contain repeating keys. Nevertheless, readers should pick the entries later in the file in case of repeats, similarly to how a shell sourcing the file would. A reader may warn about repeating entries.</p>
<p>For a longer rationale for os-release please refer to the <b>Announcement of /etc/os-release</b>[1].</p> <h3>/etc/initrd-release</h3>
<p>In the <b>initrd</b>[2] and exitrd, /etc/initrd-release plays the same role as os-release in the main system. Additionally, the presence of that file means that the system is in the initrd/exitrd phase. /etc/os-release should be symlinked to /etc/initrd-release (or vice versa), so programs that only look for /etc/os-release (as described above) work correctly.</p>
<p>The rest of this document that talks about os-release should be understood to apply to initrd-release too.</p> <h3>/usr/lib/extension-release.d/extension-release.<i>IMAGE</i></h3>
<p>/usr/lib/extension-release.d/extension-release.<i>IMAGE</i> plays the same role for extension images as os-release for the main system, and follows the syntax and rules as described in the <b>Portable Services</b>[3] page. The purpose of this file is to identify the extension and to allow the operating system to verify that the extension image matches the base OS. This is typically implemented by checking that the extension <i>ID=</i> option either matches the host <i>ID=</i> option or is included the host <i>ID_LIKE=</i> option, and either <i>SYSEXT_LEVEL=</i> exists and matches too, or if it is not present, <i>VERSION_ID=</i> exists and matches. This ensures ABI/API compatibility between the layers and prevents merging of an incompatible image in an overlay.</p>
<p>In order to identify the extension image itself, the same fields defined below can be added to the extension-release file with a <i>SYSEXT_</i> prefix (to disambiguate from fields used to match on the base image). E.g.: <i>SYSEXT_ID=myext</i>, <i>SYSEXT_VERSION_ID=1.2.3</i>.</p>
<p>In the extension-release.<i>IMAGE</i> filename, the <i>IMAGE</i> part must exactly match the file name of the containing image with the suffix removed. In case it is not possible to guarantee that an image file name is stable and does not change between the build and the deployment phases, it is possible to relax this check: if exactly one file whose name matches &quot;extension-release.*&quot; is present in this directory, and the file is tagged with a <i>user.extension-release.strict</i> <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7) set to the string &quot;0&quot;, it will be used instead.</p>
<p>The rest of this document that talks about os-release should be understood to apply to extension-release too.</p> <h2>OPTIONS</h2>
<p>The following OS identifications parameters may be set using os-release:</p> <h3>General information identifying the operating system</h3>
<p><i>NAME=</i></p>
<p>A string identifying the operating system, without a version component, and suitable for presentation to the user. If not set, a default of &quot;NAME=Linux&quot; may be used.</p><p>Examples: &quot;NAME=Fedora&quot;, &quot;NAME=&quot;Debian GNU/Linux&quot;&quot;.</p> <p><i>ID=</i></p>
<p>A lower-case string (no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;) identifying the operating system, excluding any version information and suitable for processing by scripts or usage in generated filenames. If not set, a default of &quot;ID=linux&quot; may be used. Note that even though this string may not include characters that require shell quoting, quoting may nevertheless be used.</p><p>Examples: &quot;ID=fedora&quot;, &quot;ID=debian&quot;.</p> <p><i>ID_LIKE=</i></p>
<p>A space-separated list of operating system identifiers in the same syntax as the <i>ID=</i> setting. It should list identifiers of operating systems that are closely related to the local operating system in regards to packaging and programming interfaces, for example listing one or more OS identifiers the local OS is a derivative from. An OS should generally only list other OS identifiers it itself is a derivative of, and not any OSes that are derived from it, though symmetric relationships are possible. Build scripts and similar should check this variable if they need to identify the local operating system and the value of <i>ID=</i> is not recognized. Operating systems should be listed in order of how closely the local operating system relates to the listed ones, starting with the closest. This field is optional.</p><p>Examples: for an operating system with &quot;ID=centos&quot;, an assignment of &quot;ID_LIKE=&quot;rhel fedora&quot;&quot; would be appropriate. For an operating system with &quot;ID=ubuntu&quot;, an assignment of &quot;ID_LIKE=debian&quot; is appropriate.</p> <p><i>PRETTY_NAME=</i></p>
<p>A pretty operating system name in a format suitable for presentation to the user. May or may not contain a release code name or OS version of some kind, as suitable. If not set, a default of &quot;PRETTY_NAME=&quot;Linux&quot;&quot; may be used.</p><p>Example: &quot;PRETTY_NAME=&quot;Fedora 17 (Beefy Miracle)&quot;&quot;</p> <p><i>FANCY_NAME=</i></p>
<p>Similar to <i>PRETTY_NAME=</i>, but may contain ANSI sequences and fancy UTF-8 characters such as emojis. If defined this shall preferably used when displaying the OS name on modern terminal emulators. If the terminal emulator does not support emojis, <i>PRETTY_NAME=</i> shall be shown instead, possibly with <i>ANSI_COLOR=</i> coloring. Use &quot;\033&quot; to encode the ESC character and &quot;\\&quot; to encode the backslash character.</p><p>Unlike <i>PRETTY_NAME=</i> this field must not contain information that is present in other fields, in particular the version (already specified in <i>VERSION=</i>) or the codename (already specified in <i>VERSION_CODENAME=</i>).</p>
<p>Example: &quot;FANCY_NAME=&quot;🍅 \033[31mTomato\033[0;1mOS\033[0m&quot;&quot;</p>
<p>Added in version 260.</p> <p><i>CPE_NAME=</i></p>
<p>A CPE name for the operating system, in URI binding syntax, following the <b>Common Platform Enumeration Specification</b>[4] as proposed by the NIST. This field is optional.</p><p>Example: &quot;CPE_NAME=&quot;cpe:/o:fedoraproject:fedora:17&quot;&quot;</p> <p><i>VARIANT=</i></p>
<p>A string identifying a specific variant or edition of the operating system suitable for presentation to the user. This field may be used to inform the user that the configuration of this system is subject to a specific divergent set of rules or default configuration settings. This field is optional and may not be implemented on all systems.</p><p>Examples: &quot;VARIANT=&quot;Server Edition&quot;&quot;, &quot;VARIANT=&quot;Smart Refrigerator Edition&quot;&quot;.</p>
<p>Note: this field is for display purposes only. The <i>VARIANT_ID</i> field should be used for making programmatic decisions.</p>
<p>Added in version 220.</p> <p><i>VARIANT_ID=</i></p>
<p>A lower-case string (no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;), identifying a specific variant or edition of the operating system. This may be interpreted by other packages in order to determine a divergent default configuration. This field is optional and may not be implemented on all systems.</p><p>Examples: &quot;VARIANT_ID=server&quot;, &quot;VARIANT_ID=embedded&quot;.</p>
<p>Added in version 220.</p> <h3>Information about the version of the operating system</h3>
<p><i>VERSION=</i></p>
<p>A string identifying the operating system version, excluding any OS name information, possibly including a release code name, and suitable for presentation to the user. This field is optional.</p><p>Examples: &quot;VERSION=17&quot;, &quot;VERSION=&quot;17 (Beefy Miracle)&quot;&quot;.</p> <p><i>VERSION_ID=</i></p>
<p>A lower-case string (mostly numeric, no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;) identifying the operating system version, excluding any OS name information or release code name, and suitable for processing by scripts or usage in generated filenames. This field is optional.</p><p>Examples: &quot;VERSION_ID=17&quot;, &quot;VERSION_ID=11.04&quot;.</p> <p><i>VERSION_CODENAME=</i></p>
<p>A lower-case string (no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;) identifying the operating system release code name, excluding any OS name information or release version, and suitable for processing by scripts or usage in generated filenames. This field is optional and may not be implemented on all systems.</p><p>Examples: &quot;VERSION_CODENAME=buster&quot;, &quot;VERSION_CODENAME=xenial&quot;.</p>
<p>Added in version 231.</p> <p><i>BUILD_ID=</i></p>
<p>A string uniquely identifying the system image originally used as the installation base. In most cases, <i>VERSION_ID</i> or <i>IMAGE_ID</i>+<i>IMAGE_VERSION</i> are updated when the entire system image is replaced during an update. <i>BUILD_ID</i> may be used in distributions where the original installation image version is important: <i>VERSION_ID</i> would change during incremental system updates, but <i>BUILD_ID</i> would not. This field is optional.</p><p>Examples: &quot;BUILD_ID=&quot;2013-03-20.3&quot;&quot;, &quot;BUILD_ID=201303203&quot;.</p>
<p>Added in version 200.</p> <p><i>IMAGE_ID=</i></p>
<p>A lower-case string (no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;), identifying a specific image of the operating system. This is supposed to be used for environments where OS images are prepared, built, shipped and updated as comprehensive, consistent OS images. This field is optional and may not be implemented on all systems, in particularly not on those that are not managed via images but put together and updated from individual packages and on the local system.</p><p>Examples: &quot;IMAGE_ID=vendorx-cashier-system&quot;, &quot;IMAGE_ID=netbook-image&quot;.</p>
<p>Added in version 249.</p> <p><i>IMAGE_VERSION=</i></p>
<p>A lower-case string (mostly numeric, no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;) identifying the OS image version. This is supposed to be used together with <i>IMAGE_ID</i> described above, to discern different versions of the same image.</p><p>Examples: &quot;IMAGE_VERSION=33&quot;, &quot;IMAGE_VERSION=47.1rc1&quot;.</p>
<p>Added in version 249.</p> <p><i>RELEASE_TYPE=</i></p>
<p>A lower-case string (no spaces or other characters outside of 0-9, a-z, &quot;.&quot;, &quot;_&quot;, and &quot;-&quot;), describing what kind of release this version of the OS is. Known values follow:</p>
<p>•&quot;stable&quot; is for normal releases of the system, suitable for production use. Generally, stable releases become end-of-life soon after the next major stable release is out, although this might not be the case if, for example, a distribution adopts a rolling release model and still be production ready. Examples include Fedora 40, Ubuntu 23.10, OpenSUSE Tumbleweed, and Arch Linux.</p>

<p>•&quot;lts&quot; is for long term support releases of the system, suitable for production use and supported for an extended period of time. Generally, LTS releases continue to receive support even if newer major releases of the distribution are available. Examples include Ubuntu 24.04, Debian 12 Bookworm, and RHEL 9.4.</p>

<p>•&quot;development&quot; is for unstable versions of the system, unsuitable for production use, such as alpha, beta, or rolling unstable releases. Examples include Fedora Rawhide, Debian Testing, Fedora 40 Beta, and GNOME OS Nightly.</p>

<p>•&quot;experiment&quot; is for experimental builds of the system, created specifically to test some work-in-progress feature. This is meant to be used in combination with <i>EXPERIMENT=</i>.</p>
<p>If unset, or an unknown value, assume that the release is &quot;stable&quot;.</p>
<p>Examples: &quot;RELEASE_TYPE=development&quot;, &quot;RELEASE_TYPE=lts&quot;.</p>
<p>Added in version 257.</p> <p>To summarize: if the image updates are built and shipped as comprehensive units, <i>IMAGE_ID</i>+<i>IMAGE_VERSION</i> is the best fit. Otherwise, if updates eventually completely replace previously installed contents, as in a typical binary distribution, <i>VERSION_ID</i> should be used to identify major releases of the operating system. <i>BUILD_ID</i> may be used instead or in addition to <i>VERSION_ID</i> when the original system image version is important.</p> <h3>Presentation information and links</h3>
<p><i>HOME_URL=</i>, <i>DOCUMENTATION_URL=</i>, <i>SUPPORT_URL=</i>, <i>BUG_REPORT_URL=</i>, <i>PRIVACY_POLICY_URL=</i></p>
<p>Links to resources on the Internet related to the operating system. <i>HOME_URL=</i> should refer to the homepage of the operating system, or alternatively some homepage of the specific version of the operating system. <i>DOCUMENTATION_URL=</i> should refer to the main documentation page for this operating system. <i>SUPPORT_URL=</i> should refer to the main support page for the operating system, if there is any. This is primarily intended for operating systems which vendors provide support for. <i>BUG_REPORT_URL=</i> should refer to the main bug reporting page for the operating system, if there is any. This is primarily intended for operating systems that rely on community QA. <i>PRIVACY_POLICY_URL=</i> should refer to the main privacy policy page for the operating system, if there is any. These settings are optional, and providing only some of these settings is common. These URLs are intended to be exposed in &quot;About this system&quot; UIs behind links with captions such as &quot;About this Operating System&quot;, &quot;Obtain Support&quot;, &quot;Report a Bug&quot;, or &quot;Privacy Policy&quot;. The values should be in <b>RFC3986 format</b>[5], and should be &quot;http:&quot; or &quot;https:&quot; URLs, and possibly &quot;mailto:&quot; or &quot;tel:&quot;. Only one URL shall be listed in each setting. If multiple resources need to be referenced, it is recommended to provide an online landing page linking all available resources.</p><p>Examples: &quot;HOME_URL=&quot;https://fedoraproject.org/&quot;&quot;, &quot;BUG_REPORT_URL=&quot;https://bugzilla.redhat.com/&quot;&quot;.</p> <p><i>SUPPORT_END=</i></p>
<p>The date at which support for this version of the OS ends. (What exactly &quot;lack of support&quot; means varies between vendors, but generally users should assume that updates, including security fixes, will not be provided.) The value is a date in the ISO 8601 format &quot;YYYY-MM-DD&quot;, and specifies the first day on which support <i>is not</i> provided.</p><p>For example, &quot;SUPPORT_END=2001-01-01&quot; means that the system was supported until the end of the last day of the previous millennium.</p>
<p>Added in version 252.</p> <p><i>LOGO=</i></p>
<p>A string, specifying the name of an icon as defined by <b>freedesktop.org Icon Theme Specification</b>[6]. This can be used by graphical applications to display an operating system's or distributor's logo. This field is optional and may not necessarily be implemented on all systems.</p><p>Examples: &quot;LOGO=fedora-logo&quot;, &quot;LOGO=distributor-logo-opensuse&quot;</p>
<p>Added in version 240.</p> <p><i>ANSI_COLOR=</i></p>
<p>A suggested presentation (foreground) text color when showing the OS name on the console. This should be specified as string suitable for inclusion in the ESC [ m ANSI/ECMA-48 escape code for setting graphical rendition. This field is optional.</p><p>Examples: &quot;ANSI_COLOR=&quot;0;31&quot;&quot; for red, &quot;ANSI_COLOR=&quot;1;34&quot;&quot; for light blue, or &quot;ANSI_COLOR=&quot;0;38;2;60;110;180&quot;&quot; for Fedora blue.</p> <p><i>ANSI_COLOR_REVERSE=</i></p>
<p>Similar to <i>ANSI_COLOR=</i>, but should encode the desired presentation color as background color, along with a suitable foreground color. This is may be used by console applications to set off &quot;chrome&quot; UI elements from the main terminal contents. This field is optional.</p><p>Added in version 259.</p> <p><i>VENDOR_NAME=</i></p>
<p>The name of the OS vendor. This is the name of the organization or company which produces the OS. This field is optional.</p><p>This name is intended to be exposed in &quot;About this system&quot; UIs or software update UIs when needed to distinguish the OS vendor from the OS itself. It is intended to be human-readable.</p>
<p>Examples: &quot;VENDOR_NAME=&quot;Fedora Project&quot;&quot; for Fedora Linux, &quot;VENDOR_NAME=&quot;Canonical&quot;&quot; for Ubuntu.</p>
<p>Added in version 254.</p> <p><i>VENDOR_URL=</i></p>
<p>The homepage of the OS vendor. This field is optional. The <i>VENDOR_NAME=</i> field should be set if this one is, although clients must be robust against either field not being set.</p><p>The value should be in <b>RFC3986 format</b>[5], and should be &quot;http:&quot; or &quot;https:&quot; URLs. Only one URL shall be listed in the setting.</p>
<p>Examples: &quot;VENDOR_URL=&quot;https://fedoraproject.org/&quot;&quot;, &quot;VENDOR_URL=&quot;https://canonical.com/&quot;&quot;.</p>
<p>Added in version 254.</p> <p><i>EXPERIMENT=</i></p>
<p>A human-presentable description of what makes this build of the OS experimental. This field is optional. The <i>RELEASE_TYPE</i> field should be set to &quot;experiment&quot; if this field is set, otherwise clients should ignore this field.</p><p>This description is intended to be exposed at system installation time, or in &quot;About this system&quot; UIs, to warn the user that they're installing/running an experimental build of the OS. If <i>RELEASE_TYPE</i> is &quot;experiment&quot; but this field is unset, the UI should still warn the user, but it will be unable to explain what exactly is experimental about the current build of the OS.</p>
<p>Examples: &quot;EXPERIMENT=&quot;Switch to DNF5&quot;&quot; for an experimental build of Fedora Linux made to test DNF5, &quot;EXPERIMENT=&quot;Port to Apple M3 chip&quot;&quot; for experimental builds of Asahi Linux ported to the Apple M3 SoC, &quot;EXPERIMENT=&quot;Mutter !1441: Dynamic triple/double buffering (v4)&quot;&quot; for builds of GNOME OS created by Mutter's CI for merge request !1441.</p>
<p>Added in version 257.</p> <p><i>EXPERIMENT_URL=</i></p>
<p>The main informational page about what makes the current OS build experimental, where users can learn more about the experiment's status and potentially leave feedback. This field is optional. The <i>EXPERIMENT=</i> field should be set if this one is, although clients must be robust against either field not being set.</p><p>The value should be in <b>RFC3986 format</b>[5], and should be &quot;http:&quot; or &quot;https:&quot; URLs. Only one URL shall be listed in the setting.</p>
<p>Examples, corresponding to the examples above in <i>EXPERIMENT=</i>: &quot;EXPERIMENT_URL=&quot;https://fedoraproject.org/wiki/Changes/SwitchToDnf5&quot;&quot;, &quot;EXPERIMENT_URL=&quot;https://github.com/AsahiLinux/docs/wiki/M3-Series-Feature-Support&quot;&quot;, &quot;EXPERIMENT_URL=&quot;https://gitlab.gnome.org/GNOME/mutter/-/merge_requests/1441&quot;&quot;.</p>
<p>Added in version 257.</p> <h3>Distribution-level defaults and metadata</h3>
<p><i>DEFAULT_HOSTNAME=</i></p>
<p>A string specifying the hostname if <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5) is not present and no other configuration source specifies the hostname. Must be either a single DNS label (a string composed of 7-bit ASCII lower-case characters and no spaces or dots, limited to the format allowed for DNS domain name labels), or a sequence of such labels separated by single dots that forms a valid DNS FQDN. The hostname must be at most 64 characters, which is a Linux limitation (DNS allows longer names).</p><p>If the question mark character &quot;?&quot; appears in the hostname, it is automatically substituted by a hexadecimal character derived from the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) when applied, securely and deterministically by cryptographic hashing. Example: &quot;foobar-????-????&quot; will automatically expand to &quot;foobar-92a9-061c&quot; or similar, depending on the local machine ID.</p>
<p>See <b>org.freedesktop.hostname1</b>(5) for a description of how <b>systemd-hostnamed.service</b>(8) determines the fallback hostname.</p>
<p>Added in version 248.</p> <p><i>ARCHITECTURE=</i></p>
<p>A string that specifies which CPU architecture the userspace binaries require. The architecture identifiers are the same as for <i>ConditionArchitecture=</i> described in <b>systemd.unit</b>(5). The field is optional and should only be used when just single architecture is supported. It may provide redundant information when used in a GPT partition with a GUID type that already encodes the architecture. If this is not the case, the architecture should be specified in e.g., an extension image, to prevent an incompatible host from loading it.</p><p>Added in version 252.</p> <p><i>SYSEXT_LEVEL=</i></p>
<p>A lower-case string (mostly numeric, no spaces or other characters outside of 0–9, a–z, &quot;.&quot;, &quot;_&quot; and &quot;-&quot;) identifying the operating system extensions support level, to indicate which extension images are supported. See /usr/lib/extension-release.d/extension-release.<i>IMAGE</i>, <b>initrd</b>[2] and <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8)) for more information.</p><p>Examples: &quot;SYSEXT_LEVEL=2&quot;, &quot;SYSEXT_LEVEL=15.14&quot;.</p>
<p>Added in version 248.</p> <p><i>CONFEXT_LEVEL=</i></p>
<p>Semantically the same as <i>SYSEXT_LEVEL=</i> but for confext images. See /etc/extension-release.d/extension-release.<i>IMAGE</i> for more information.</p><p>Examples: &quot;CONFEXT_LEVEL=2&quot;, &quot;CONFEXT_LEVEL=15.14&quot;.</p>
<p>Added in version 254.</p> <p><i>SYSEXT_SCOPE=</i></p>
<p>Takes a space-separated list of one or more of the strings &quot;system&quot;, &quot;initrd&quot; and &quot;portable&quot;. This field is only supported in extension-release.d/ files and indicates what environments the system extension is applicable to: i.e. to regular systems, to initrds and exitrds, or to portable service images. If not specified, &quot;SYSEXT_SCOPE=system portable&quot; is implied, i.e. any system extension without this field is applicable to regular systems and to portable service environments, but not to initrd/exitrd environments.</p><p>Added in version 250.</p> <p><i>CONFEXT_SCOPE=</i></p>
<p>Semantically the same as <i>SYSEXT_SCOPE=</i> but for confext images.</p><p>Added in version 254.</p> <p><i>PORTABLE_PREFIXES=</i></p>
<p>Takes a space-separated list of one or more valid prefix match strings for the <b>Portable Services</b>[3] logic. This field serves two purposes: it is informational, identifying portable service images as such (and thus allowing them to be distinguished from other OS images, such as bootable system images). It is also used when a portable service image is attached: the specified or implied portable service prefix is checked against the list specified here, to enforce restrictions how images may be attached to a system.</p><p>Added in version 250.</p> <p><i>PORTABLE_SCOPE=</i></p>
<p>Specifies the scope of the portable service. Takes one of &quot;system&quot;, &quot;user&quot;, or &quot;any&quot;. When set to &quot;system&quot;, the portable service can only be attached to the system instance of <b>systemd-portabled</b>. When set to &quot;user&quot;, the portable service can only be attached to the user instance of <b>systemd-portabled</b>. When set to &quot;any&quot;, the portable service can be attached to both the system and user instances of <b>systemd-portabled</b>. If not set, &quot;PORTABLE_SCOPE=system&quot; is implied.</p><p>Added in version 259.</p> <h3>Notes</h3>
<p>If you are using this file to determine the OS or a specific version of it, use the <i>ID</i> and <i>VERSION_ID</i> fields, possibly with <i>ID_LIKE</i> as fallback for <i>ID</i>. When looking for an OS identification string for presentation to the user use the <i>PRETTY_NAME</i> field.</p>
<p>Note that operating system vendors may choose not to provide version information, for example to accommodate for rolling releases. In this case, <i>VERSION</i> and <i>VERSION_ID</i> may be unset. Applications should not rely on these fields to be set.</p>
<p>Operating system vendors may extend the file format and introduce new fields. It is highly recommended to prefix new fields with an OS-specific name in order to avoid name clashes. Applications reading this file must ignore unknown fields.</p>
<p>Example: &quot;DEBIAN_BTS=&quot;debbugs://bugs.debian.org/&quot;&quot;.</p>
<p>Container and sandbox runtime managers may make the host's identification data available to applications by providing the host's /etc/os-release (if available, otherwise /usr/lib/os-release as a fallback) as /run/host/os-release.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. os-release file for Fedora Workstation</b></p>
 <pre>NAME=Fedora
VERSION=&quot;32 (Workstation Edition)&quot;
ID=fedora
VERSION_ID=32
PRETTY_NAME=&quot;Fedora 32 (Workstation Edition)&quot;
ANSI_COLOR=&quot;0;38;2;60;110;180&quot;
LOGO=fedora-logo-icon
CPE_NAME=&quot;cpe:/o:fedoraproject:fedora:32&quot;
HOME_URL=&quot;https://fedoraproject.org/&quot;
DOCUMENTATION_URL=&quot;https://docs.fedoraproject.org/en-US/fedora/f32/system-administrators-guide/&quot;
SUPPORT_URL=&quot;https://fedoraproject.org/wiki/Communicating_and_getting_help&quot;
BUG_REPORT_URL=&quot;https://bugzilla.redhat.com/&quot;
REDHAT_BUGZILLA_PRODUCT=&quot;Fedora&quot;
REDHAT_BUGZILLA_PRODUCT_VERSION=32
REDHAT_SUPPORT_PRODUCT=&quot;Fedora&quot;
REDHAT_SUPPORT_PRODUCT_VERSION=32
PRIVACY_POLICY_URL=&quot;https://fedoraproject.org/wiki/Legal:PrivacyPolicy&quot;
VARIANT=&quot;Workstation Edition&quot;
VARIANT_ID=workstation</pre> <p><b>Example 2. extension-release file for an extension for Fedora Workstation 32</b></p>
 <pre>ID=fedora
VERSION_ID=32</pre> <p><b>Example 3. Reading os-release in <a href="/docs/linux/man/1-sh/">sh</a>(1)</b></p>
 <pre>#!/bin/sh -eu
# SPDX-License-Identifier: MIT-0
test -e /etc/os-release &amp;&amp; os_release='/etc/os-release' || os_release='/usr/lib/os-release'
. &quot;${os_release}&quot;
echo &quot;Running on ${PRETTY_NAME:-Linux}&quot;
if [ &quot;${ID:-linux}&quot; = &quot;debian&quot; ] || [ &quot;${ID_LIKE#*debian*}&quot; != &quot;${ID_LIKE}&quot; ]; then
    echo &quot;Looks like Debian!&quot;
fi</pre> <p><b>Example 4. Reading os-release in <a href="/docs/linux/man/1-python/">python</a>(1) (versions &gt;= 3.10)</b></p>
 <pre>#!/usr/bin/python
# SPDX-License-Identifier: MIT-0
import platform
os_release = platform.freedesktop_os_release()
pretty_name = os_release.get('PRETTY_NAME', 'Linux')
print(f'Running on {pretty_name!r}')
if 'fedora' in [os_release.get('ID', 'linux'), *os_release.get('ID_LIKE', '').split()]:
    print('Looks like Fedora!')</pre> <p>See docs for <b></b><b>platform.freedesktop_os_release</b>[7] for more details.</p>
<p><b>Example 5. Reading os-release in <a href="/docs/linux/man/1-python/">python</a>(1) (any version)</b></p>
 <pre>#!/usr/bin/python
# SPDX-License-Identifier: MIT-0
import ast
import re
import sys
def read_os_release():
    try:
        filename = '/etc/os-release'
        f = open(filename)
    except FileNotFoundError:
        filename = '/usr/lib/os-release'
        f = open(filename)
    for line_number, line in enumerate(f, start=1):
        line = line.rstrip()
        if not line or line.startswith('#'):
            continue
        if m := re.match(r'([A-Z][A-Z_0-9]+)=(.*)', line):
            name, val = m.groups()
            if val and val[0] in '&quot;\'':
                val = ast.literal_eval(val)
            yield name, val
        else:
            print(f'{filename}:{line_number}: bad line {line!r}', file=sys.stderr)
os_release = dict(read_os_release())
pretty_name = os_release.get('PRETTY_NAME', 'Linux')
print(f'Running on {pretty_name!r}')
if 'debian' in [os_release.get('ID', 'linux'), *os_release.get('ID_LIKE', '').split()]:
    print('Looks like Debian!')</pre> <p>Note that the above version that uses the built-in implementation is preferred in most cases, and the open-coded version here is provided for reference.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-lsb_release/">lsb_release</a></b>(1), <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Announcement of /etc/os-release</dd>
</dl>
<p>https://0pointer.de/blog/projects/os-release</p>
<dl> 
<dt> 2.</dt> 
<dd>initrd</dd>
</dl>
<p>https://docs.kernel.org/admin-guide/initrd.html</p>
<dl> 
<dt> 3.</dt> 
<dd>Portable Services</dd>
</dl>
<p>https://systemd.io/PORTABLE_SERVICES</p>
<dl> 
<dt> 4.</dt> 
<dd>Common Platform Enumeration Specification</dd>
</dl>
<p>http://scap.nist.gov/specifications/cpe/</p>
<dl> 
<dt> 5.</dt> 
<dd>RFC3986 format</dd>
</dl>
<p>https://tools.ietf.org/html/rfc3986</p>
<dl> 
<dt> 6.</dt> 
<dd>freedesktop.org Icon Theme Specification</dd>
</dl>
<p>https://standards.freedesktop.org/icon-theme-spec/latest</p>
<dl> 
<dt> 7.</dt> 
<dd>platform.freedesktop_os_release</dd>
</dl>
<p>https://docs.python.org/3/library/platform.html#platform.freedesktop_os_release</p>

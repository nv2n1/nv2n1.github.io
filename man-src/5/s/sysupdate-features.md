---
title: "sysupdate.features(5)"
name: "sysupdate-features"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sysupdate-features/"
description: "sysupdate.features – Definition Files for Optional Features"
---

<p>sysupdate.features – Definition Files for Optional Features</p> <h2>SYNOPSIS</h2>
<p>/etc/sysupdate.d/*.feature</p><p>/run/sysupdate.d/*.feature</p><p>/usr/local/lib/sysupdate.d/*.feature</p><p>/usr/lib/sysupdate.d/*.feature</p><h2>DESCRIPTION</h2>
<p>&quot;Optional Features&quot; are functionality provided by <b>systemd-sysupdate</b>(8), that allow a distribution to define sets of <b>sysupdate.d</b>(5) transfer definitions that are intended to be enabled or disabled by the system administrator.</p>
<p>When a feature is enabled, transfers belonging to it will be considered when checking for and downloading updates, when vacuuming, and in all other situations. In effect, transfers belonging to a feature will always be updated in lock-step with the rest of their target. This is the primary difference an Optional Feature and a <b>systemd-sysupdate</b>(8) component. When a feature is disabled, its transfers will not be considered when checking for and downloading updates, but <b>systemd-sysupdate</b> will still consider them while vacuuming and in other situations where it needs to determine ownership over previously downloaded system resources. <b>systemd-sysupdate</b> will clean up all instances of the feature's transfers whenever it is disabled, effectively uninstalling it.</p>
<p>Optional Features are described by sysupdate.d/*.feature files, which are defined below. Transfers can declare that they belong to a feature via the <i>Features=</i> setting. Feature definitions support drop-in files, which are most commonly used to override the <i>Enabled=</i> setting. They can also be masked to hide the availability of the feature entirely.</p>
<p>Each *.feature file contains one section: [Feature].</p> <h2>[FEATURE] SECTION OPTIONS</h2>
<p>This section defines general properties of this feature.</p>
<p><i>Description=</i></p>
<p>A short human-readable description of this feature. This may be used as a label for this feature, so the string should meaningfully identify the feature among the features available in sysupdate.d/.</p><p>Added in version 257.</p> <p><i>Documentation=</i></p>
<p>A user-presentable URL to documentation about this feature. This setting supports specifier expansion; see below for details on supported specifiers.</p><p>Added in version 257.</p> <p><i>AppStream=</i></p>
<p>A URL to an <b>AppStream catalog</b>[1] XML file. This may be used by software centers (such as GNOME Software or KDE Discover) to present rich metadata about this feature. This includes display names, changelogs, icons, and more. This setting supports specifier expansion; see below for details on supported specifiers.</p><p>Added in version 257.</p> <p><i>Enabled=</i></p>
<p>Whether or not this feature is enabled. If unspecified, the feature is disabled by default.</p><p>Added in version 257.</p> <h2>SPECIFIERS</h2>
<p>Specifiers may be used in the <i>Documentation=</i> and <i>AppStream=</i> settings. The following expansions are understood:</p>
<p><b>Table 1. Specifiers available</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Specifier</b></td> <td><b>Meaning</b></td> <td><b>Details</b></td> </tr> <tr> <td>&quot;%a&quot;</td> <td>Architecture</td> <td>A short string identifying the architecture of the local system. A string such as <b>x86</b>, <b>x86-64</b> or <b>arm64</b>. See the architectures defined for <i>ConditionArchitecture=</i> in <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a></b>(5) for a full list.</td> </tr> <tr> <td>&quot;%A&quot;</td> <td>Operating system image version</td> <td>The operating system image version identifier of the running system, as read from the <i>IMAGE_VERSION=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%b&quot;</td> <td>Boot ID</td> <td>The boot ID of the running system, formatted as string. See <b><a href="/docs/linux/man/4-random/">random</a></b>(4) for more information.</td> </tr> <tr> <td>&quot;%B&quot;</td> <td>Operating system build ID</td> <td>The operating system build identifier of the running system, as read from the <i>BUILD_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%H&quot;</td> <td>Host name</td> <td>The hostname of the running system.</td> </tr> <tr> <td>&quot;%l&quot;</td> <td>Short host name</td> <td>The hostname of the running system, truncated at the first dot to remove any domain component.</td> </tr> <tr> <td>&quot;%m&quot;</td> <td>Machine ID</td> <td>The machine ID of the running system, formatted as string. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%M&quot;</td> <td>Operating system image identifier</td> <td>The operating system image identifier of the running system, as read from the <i>IMAGE_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%o&quot;</td> <td>Operating system ID</td> <td>The operating system identifier of the running system, as read from the <i>ID=</i> field of /etc/os-release. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%v&quot;</td> <td>Kernel release</td> <td>Identical to <b>uname -r</b> output.</td> </tr> <tr> <td>&quot;%w&quot;</td> <td>Operating system version ID</td> <td>The operating system version identifier of the running system, as read from the <i>VERSION_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%W&quot;</td> <td>Operating system variant ID</td> <td>The operating system variant identifier of the running system, as read from the <i>VARIANT_ID=</i> field of /etc/os-release. If not set, resolves to an empty string. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for more information.</td> </tr> <tr> <td>&quot;%T&quot;</td> <td>Directory for temporary files</td> <td>This is either /tmp or the path &quot;$TMPDIR&quot;, &quot;$TEMP&quot; or &quot;$TMP&quot; are set to. (Note that the directory may be specified without a trailing slash.)</td> </tr> <tr> <td>&quot;%V&quot;</td> <td>Directory for larger and persistent temporary files</td> <td>This is either /var/tmp or the path &quot;$TMPDIR&quot;, &quot;$TEMP&quot; or &quot;$TMP&quot; are set to. (Note that the directory may be specified without a trailing slash.)</td> </tr> <tr> <td>&quot;%%&quot;</td> <td>Single percent sign</td> <td>Use &quot;%%&quot; in place of &quot;%&quot; to specify a single percent sign.</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p><b>Example 1. Development Tools for Image-Based OS</b> <br/>
</p>
<p>We'll use the hypothetical &quot;foobarOS&quot; described in <b>sysupdate.d</b>(5) as our example base OS. The vast majority of foobarOS's users have no need for a compiler, build system, debugger, and other such development tools to be part of their OS. However, the developers of foobarOS itself need this build tooling to be available. So, foobarOS needs to provide a system extension image (see <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8)) containing these development tools, and this image must be updated in lock-step with the underlying base OS. This is a great use case for an optional OS feature, so let's define one:</p>
 <pre># /usr/lib/sysupdate.d/devel.feature
[Feature]
Description=Development Tools
Documentation=https://developer.example.com/foobarOS/getting-started
Enabled=false</pre> <p>The above defines the &quot;devel&quot; feature, and disables it by default. Now let's define a transfer that's associated with this feature:</p>
 <pre># /usr/lib/sysupdate.d/50-devel.transfer
[Transfer]
Features=devel
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_devel.raw.xz
[Target]
Type=regular-file
Path=/var/lib/extensions
MatchPattern=foobarOS_@v_devel.raw
Mode=0444
InstancesMax=2</pre> <p>With these two files, we have created a feature called &quot;devel&quot; that, when enabled, will download and decompress the appropriate version of &quot;https://download.example.com/foobarOS_@v_devel.raw.xz&quot; into &quot;/var/lib/extensions/foobarOS_@v_devel.raw&quot; during each OS update.</p>
<p>The developers of foobarOS can enable the &quot;devel&quot; feature on their workstations by creating the following drop-in:</p>
 <pre># /etc/sysupdate.d/devel.feature.d/enable.conf
[Feature]
Enabled=true</pre> 
<p><b>Example 2. Proprietary Drivers</b></p>
<p>Suppose that many of foobarOS's users have a GPU manufactured by the MVISUAL corporation. Due to lack of documentation and difficulty in reverse-engineering the hardware, the open-source drivers for MVISUAL GPUs are unable to make proper use of available graphics and compute performance. MVISUAL provides a redistributable proprietary driver for their cards, and foobarOS's developers distribute them to address their users' needs.</p>
<p>MVISUAL's driver has a couple different parts that must be installed for it to function: a UKI addon to configure the kernel command-line, an initrd system extension image to add the MVISUAL kernel module into the initrd, and a regular system extension image to add the proprietary OpenGL and Vulkan userspace drivers. All of these should be version-locked to the core OS.</p>
<p>Let's start by defining an optional feature named &quot;mvisual-driver&quot;:</p>
 <pre># /usr/lib/sysupdate.d/mvisual-driver.feature
[Feature]
Description=MVISUAL Proprietary GPU Driver
Documentation=https://support.example.com/foobarOS/mvisual
AppStream=https://metadata.example.com/mvisual-driver-%A.xml.gz</pre> <p>Note that we define AppStream metadata for this feature, because we want software centers to present it to end-users. Next, let's define the corresponding transfers:</p>
 <pre># /usr/lib/sysupdate.d/50-mvisual-userspace.transfer
[Transfer]
Features=mvisual-driver
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_mvisual_userspace.raw.xz
[Target]
Type=regular-file
Path=/var/lib/extensions
MatchPattern=foobarOS_@v_mvisual.raw
Mode=0444
InstancesMax=2</pre>  <pre># /usr/lib/sysupdate.d/70-mvisual-initrd.transfer
[Transfer]
Features=mvisual-driver
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_mvisual_initrd.raw.xz
[Target]
Type=regular-file
Path=/EFI/Linux
PathRelativeTo=boot
MatchPattern=foobarOS_@v.efi.extra.d/foobarOS_mvisual.raw
Mode=0444
InstancesMax=2</pre>  <pre># /usr/lib/sysupdate.d/90-mvisual-addon.transfer
[Transfer]
Features=mvisual-driver
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_mvisual_addon.efi.xz
[Target]
Type=regular-file
Path=/EFI/Linux
PathRelativeTo=boot
MatchPattern=foobarOS_@v.efi.extra.d/foobarOS_mvisual.addon.efi
Mode=0444
InstancesMax=2</pre> 
<p><b>Example 3. Intersecting Features</b></p>
<p>Suppose that MVISUAL releases special tooling to help a distribution developer troubleshoot crashes in their proprietary driver. Let's define a transfer:</p>
 <pre># /usr/lib/sysupdate.d/50-mvisual-debugger.transfer
[Transfer]
RequisiteFeatures=devel mvisual-driver
ProtectVersion=%A
[Source]
Type=url-file
Path=https://download.example.com/
MatchPattern=foobarOS_@v_devel.raw.xz
[Target]
Type=regular-file
Path=/var/lib/extensions
MatchPattern=foobarOS_@v_devel.raw
Mode=0444
InstancesMax=2</pre> <p>This transfer will be used only if both the &quot;devel&quot; and &quot;mvisual-driver&quot; features are enabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-sysupdate</b>(8), <b>sysupdate.d</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>AppStream catalog</dd>
</dl>
<p>https://www.freedesktop.org/software/appstream/docs/chap-CatalogData.html</p>

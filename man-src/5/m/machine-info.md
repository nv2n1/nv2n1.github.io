---
title: "machine-info(5)"
name: "machine-info"
section: "5"
letter: "m"
url: "/docs/linux/man/5-machine-info/"
description: "machine-info – Local machine information file"
---

<p>machine-info – Local machine information file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/machine-info</code></pre><h2>DESCRIPTION</h2>
<p>The /etc/machine-info file contains machine metadata.</p>
<p>The format of machine-info is a newline-separated list of environment-like shell-compatible variable assignments, ignoring comments and empty lines. It is possible to source the configuration from shell scripts, however, beyond mere variable assignments no shell features are supported, allowing applications to read the file without implementing a shell compatible execution engine. See <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5) for a detailed description of the format.</p>
<p>/etc/machine-info contains metadata about the machine that is set by the user or administrator. The settings configured here have the highest precedence. When not set, appropriate values may be determined automatically, based on the information about the hardware or other configuration files. It is thus completely fine for this file to not be present.</p>
<p>You may use <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1) to change the settings of this file from the command line.</p> <h2>OPTIONS</h2>
<p>The following machine metadata parameters may be set using /etc/machine-info:</p> <h3>Machine Information</h3>
<p><i>PRETTY_HOSTNAME=</i></p>
<p>A pretty human-readable UTF-8 machine identifier string. This should contain a name like &quot;Lennart's Laptop&quot; which is useful to present to the user and does not suffer by the syntax limitations of internet domain names. If possible, the internet hostname as configured in /etc/hostname should be kept similar to this one. Example: if this value is &quot;Lennart's Computer&quot; an Internet hostname of &quot;lennarts-computer&quot; might be a good choice. If this parameter is not set, an application should fall back to the Internet hostname for presentation purposes.</p>
<p><i>ICON_NAME=</i></p>
<p>An icon identifying this machine according to the <b>XDG Icon Naming Specification</b>[1]. If this parameter is not set, an application should fall back to &quot;computer&quot; or a similar icon name.</p>
<p><i>CHASSIS=</i></p>
<p>The chassis type. Currently, the following chassis types are defined: &quot;desktop&quot;, &quot;laptop&quot;, &quot;convertible&quot;, &quot;server&quot;, &quot;tablet&quot;, &quot;handset&quot;, &quot;watch&quot;, and &quot;embedded&quot;, as well as the special chassis types &quot;vm&quot; and &quot;container&quot; for virtualized systems that lack an immediate physical chassis.</p><p>Note that most systems allow detection of the chassis type automatically (based on firmware information or suchlike). This setting should only be used to override a misdetection or to manually configure the chassis type where automatic detection is not available.</p>
<p>Added in version 197.</p> <p><i>DEPLOYMENT=</i></p>
<p>Describes the system deployment environment. One of the following is suggested: &quot;development&quot;, &quot;integration&quot;, &quot;staging&quot;, &quot;testing&quot;, &quot;production&quot;.</p><p>Added in version 216.</p> <p><i>LOCATION=</i></p>
<p>Describes the system location if applicable and known. Takes a human-friendly, free-form string. This may be as generic as &quot;Berlin, Germany&quot; or as specific as &quot;Left Rack, 2nd Shelf&quot;.</p><p>Added in version 216.</p> <p><i>TAGS=</i></p>
<p>A colon-separated list of tags attached to this machine. Tags are short labels that may be used to classify and group machines for management purposes, for example to identify the role a machine plays in a deployment (&quot;webserver&quot;, &quot;database&quot;), the fleet or organizational unit it belongs to, or any other administrator-defined attribute. Example: &quot;TAGS=webserver:frontend:berlin&quot;.</p><p>Each individual tag must be 1...255 characters long and may consist only of the ASCII alphanumeric characters, &quot;-&quot; and &quot;.&quot;.</p>
<p>The configured tags may be matched against with the <i>ConditionMachineTag=</i> and <i>AssertMachineTag=</i> unit settings, see <b>systemd.unit</b>(5) for details. They may be queried and changed with the <b>tags</b> command of <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1).</p>
<p>Added in version 261.</p> <p><i>HARDWARE_VENDOR=</i></p>
<p>Specifies the hardware vendor. If unspecified, the hardware vendor set in DMI or <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) will be used.</p><p>Added in version 251.</p> <p><i>HARDWARE_MODEL=</i></p>
<p>Specifies the hardware model. If unspecified, the hardware model set in DMI or <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) will be used.</p><p>Added in version 251.</p> <p><i>HARDWARE_SKU=</i></p>
<p>Specifies the hardware SKU (Stock-Keeping Unit). If unspecified, the hardware SKU set in DMI will be used.</p><p>Added in version 258.</p> <p><i>HARDWARE_VERSION=</i></p>
<p>Specifies the hardware version. If unspecified, the hardware version set in DMI will be used.</p><p>Added in version 258.</p> <h3>Custom Fields</h3>
<p>Operating system vendors and systemd administrators may extend the file format and introduce new fields. It is highly recommended to prefix new fields with an OS-specific name in order to avoid name clashes. Applications reading this file must ignore unknown fields.</p>
<p>Example: &quot;_LOCAL_EMERGENCY_CONTACT=&quot;user@example.org&quot;&quot;.</p> <h2>EXAMPLE</h2> <pre>PRETTY_HOSTNAME=&quot;Lennart's Tablet&quot;
ICON_NAME=computer-tablet
CHASSIS=tablet
DEPLOYMENT=production
TAGS=demo:berlin</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-os-release/">os-release</a></b>(5), <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1), <b>systemd-hostnamed.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Icon Naming Specification</dd>
</dl>
<p>https://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html</p>

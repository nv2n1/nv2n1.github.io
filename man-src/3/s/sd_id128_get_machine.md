---
title: "sd_id128_get_machine(3)"
name: "sd_id128_get_machine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_id128_get_machine/"
description: "sd_id128_get_machine, sd_id128_get_app_specific, sd_id128_get_machine_app_specific, sd_id128_get_boot, sd_id128_get_boot_app_specific, sd_id128_get_invocation – Retrieve 128-bit IDs"
---

<p>sd_id128_get_machine, sd_id128_get_app_specific, sd_id128_get_machine_app_specific, sd_id128_get_boot, sd_id128_get_boot_app_specific, sd_id128_get_invocation – Retrieve 128-bit IDs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-id128.h&gt;
int
    sd_id128_get_machine(sd_id128_t *ret);
int
    sd_id128_get_app_specific(sd_id128_t base,
    sd_id128_t app_id,
    sd_id128_t *ret);
int
    sd_id128_get_machine_app_specific(sd_id128_t app_id,
    sd_id128_t *ret);
int
    sd_id128_get_boot(sd_id128_t *ret);
int
    sd_id128_get_boot_app_specific(sd_id128_t app_id,
    sd_id128_t *ret);
int
    sd_id128_get_invocation(sd_id128_t *ret);
int
    sd_id128_get_invocation_app_specific(sd_id128_t app_id,
    sd_id128_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_id128_get_machine()</b> returns the machine ID of the executing host. This reads and parses the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) file. This function caches the machine ID internally to make retrieving the machine ID a cheap operation. This ID may be used wherever a unique identifier for the local system is needed. However, it is recommended to use this ID as-is only in trusted environments. In untrusted environments it is recommended to derive an application specific ID from this machine ID, in an irreversible (cryptographically secure) way. To make this easy <b>sd_id128_get_machine_app_specific()</b> is provided, see below.</p>
<p><b>sd_id128_get_app_specific()</b> returns a machine ID that is a combination of the <i>base</i> and <i>app_id</i> parameters. Internally, this function calculates HMAC-SHA256 of the <i>app_id</i> parameter keyed by the <i>base</i> parameter, and truncates this result to fit in sd_id128_t and turns it into a valid Variant 1 Version 4 UUID, in accordance with <b>RFC 4122</b>[1]. Neither of the two input parameters can be calculated from the output parameter <i>ret</i>.</p>
<p><b>sd_id128_get_machine_app_specific()</b> is similar to <b>sd_id128_get_machine()</b>, but retrieves a machine ID that is specific to the application that is identified by the indicated application ID. It is recommended to use this function instead of <b>sd_id128_get_machine()</b> when passing an ID to untrusted environments, in order to make sure that the original machine ID may not be determined externally. This way, the ID used by the application remains stable on a given machine, but cannot be easily correlated with IDs used in other applications on the same machine. The application-specific ID should be generated via a tool like <b>systemd-id128 new</b>, and may be compiled into the application. This function will return the same application-specific ID for each combination of machine ID and application ID. Internally, this function calls <b>sd_id128_get_app_specific()</b> with the result from <b>sd_id128_get_machine()</b> and the <i>app_id</i> parameter.</p>
<p><b>sd_id128_get_boot()</b> returns the boot ID of the executing kernel. This reads and parses the /proc/sys/kernel/random/boot_id file exposed by the kernel. It is randomly generated early at boot and is unique for every running kernel instance. See <b><a href="/docs/linux/man/4-random/">random</a></b>(4) for more information. This function also internally caches the returned ID to make this call a cheap operation. It is recommended to use this ID as-is only in trusted environments. In untrusted environments it is recommended to derive an application specific ID using <b>sd_id128_get_boot_app_specific()</b>, see below.</p>
<p><b>sd_id128_get_boot_app_specific()</b> is analogous to <b>sd_id128_get_machine_app_specific()</b>, but returns an ID that changes between boots. Some machines may be used for a long time without rebooting, hence the boot ID may remain constant for a long time, and has properties similar to the machine ID during that time.</p>
<p><b>sd_id128_get_invocation()</b> returns the invocation ID of the currently executed service. In its current implementation, this tries to read and parse the following:</p>

<p>•The <i>$INVOCATION_ID</i> environment variable that the service manager sets when activating a service.</p>

<p>•An entry in the kernel keyring that the system service manager sets when activating a service.</p>
<p>See <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5) for details. The ID is cached internally. In future a different mechanism to determine the invocation ID may be added.</p>
<p><b>sd_id128_get_invocation_app_specific()</b> derives an application-specific ID from the invocation ID.</p>
<p>Note that <b>sd_id128_get_machine_app_specific()</b>, <b>sd_id128_get_boot()</b>, <b>sd_id128_get_boot_app_specific()</b>, <b>sd_id128_get_invocation()</b> and <b>sd_id128_get_invocation_app_specific</b> always return UUID Variant 1 Version 4 compatible IDs. <b>sd_id128_get_machine()</b> will also return a UUID Variant 1 Version 4 compatible ID on new installations but might not on older. It is possible to convert the machine ID non-reversibly into a UUID Variant 1 Version 4 compatible one. For more information, see <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5). It is hence guaranteed that these functions will never return the ID consisting of all zero or all one bits (<b>SD_ID128_NULL</b>, <b>SD_ID128_ALLF</b>) — with the possible exception of <b>sd_id128_get_machine()</b>, as mentioned.</p>
<p>For more information about the &quot;sd_id128_t&quot; type see <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>Those calls return 0 on success (in which case <i>ret</i> is filled in), or a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOENT</b></p>
<p>Returned by <b>sd_id128_get_machine()</b> and <b>sd_id128_get_machine_app_specific()</b> when /etc/machine-id is missing.</p><p>Added in version 242.</p> <p><b>-ENOMEDIUM</b></p>
<p>Returned by <b>sd_id128_get_machine()</b> and <b>sd_id128_get_machine_app_specific()</b> when /etc/machine-id is empty or all zeros. Also returned by <b>sd_id128_get_invocation()</b> when the invocation ID is all zeros.</p><p>Added in version 242.</p> <p><b>-ENOPKG</b></p>
<p>Returned by <b>sd_id128_get_machine()</b> and <b>sd_id128_get_machine_app_specific()</b> when the content of /etc/machine-id is &quot;uninitialized&quot;.</p><p>Added in version 253.</p> <p><b>-ENOSYS</b></p>
<p>Returned by <b>sd_id128_get_boot()</b> and <b>sd_id128_get_boot_app_specific()</b> when /proc/ is not mounted.</p><p>Added in version 253.</p> <p><b>-ENXIO</b></p>
<p>Returned by <b>sd_id128_get_invocation()</b> if no invocation ID is set. Also returned by <b>sd_id128_get_app_specific()</b>, <b>sd_id128_get_machine_app_specific()</b>, and <b>sd_id128_get_boot_app_specific()</b> when the <i>app_id</i> parameter is all zeros.</p><p>Added in version 242.</p> <p><b>-EUCLEAN</b></p>
<p>Returned by any of the functions described here when the configured value has invalid format.</p><p>Added in version 253.</p> <p><b>-EPERM</b></p>
<p>Requested information could not be retrieved because of insufficient permissions.</p><p>Added in version 242.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Application-specific machine ID</b></p>
<p>First, generate the application ID:</p>
 <pre>$ systemd-id128 -p new
As string:
c273277323db454ea63bb96e79b53e97
As UUID:
c2732773-23db-454e-a63b-b96e79b53e97
As man:sd-id128(3) macro:
#define MESSAGE_XYZ SD_ID128_MAKE(c2,73,27,73,23,db,45,4e,a6,3b,b9,6e,79,b5,3e,97)
...</pre> <p>Then use the new identifier in an example application:</p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdio.h&gt;
#include &lt;systemd/sd-id128.h&gt;
#define OUR_APPLICATION_ID SD_ID128_MAKE(c2,73,27,73,23,db,45,4e,a6,3b,b9,6e,79,b5,3e,97)
int main(int argc, char *argv[]) {
  sd_id128_t id;
  sd_id128_get_machine_app_specific(OUR_APPLICATION_ID, &amp;id);
  printf(&quot;Our application ID: &quot; SD_ID128_FORMAT_STR &quot;\n&quot;, SD_ID128_FORMAT_VAL(id));
  return 0;
}</pre> <h2>HISTORY</h2>
<p><b>sd_id128_get_machine()</b> and <b>sd_id128_get_boot()</b> were added in version 187.</p>
<p><b>sd_id128_get_invocation()</b> was added in version 232.</p>
<p><b>sd_id128_get_machine_app_specific()</b> was added in version 233.</p>
<p><b>sd_id128_get_boot_app_specific()</b> was added in version 240.</p>
<p><b>sd_id128_get_app_specific()</b> was added in version 255.</p>
<p><b>sd_id128_get_invocation_app_specific()</b> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-id128/">systemd-id128</a></b>(1), <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5), <b><a href="/docs/linux/man/3-sd_id128_randomize/">sd_id128_randomize</a></b>(3), <b><a href="/docs/linux/man/4-random/">random</a></b>(4)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 4122</dd>
</dl>
<p>https://tools.ietf.org/html/rfc4122</p>

---

title: "systemd-id128(1)"
name: "systemd-id128"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-id128/"
description: "systemd-id128 – Generate and print sd-128 identifiers"
---

<p>systemd-id128 – Generate and print sd-128 identifiers</p> <h2>SYNOPSIS</h2>
<p>systemd-id128 [OPTIONS...] new</p><p>systemd-id128 [OPTIONS...] machine-id</p><p>systemd-id128 [OPTIONS...] boot-id</p><p>systemd-id128 [OPTIONS...] invocation-id</p><p>systemd-id128 [OPTIONS...] var-partition-uuid</p><p>systemd-id128 [OPTIONS...] show [NAME|UUID...]</p><h2>DESCRIPTION</h2>
<p><b>id128</b> may be used to conveniently print <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3) UUIDs. What identifier is printed depends on the specific verb.</p>
<p>With <b>new</b>, a new random identifier will be generated.</p>
<p>With <b>machine-id</b>, the identifier of the current machine will be printed. See <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5).</p>
<p>With <b>boot-id</b>, the identifier of the current boot will be printed.</p>
<p>With <b>invocation-id</b>, the identifier of the current service invocation will be printed. This is available in systemd services. See <b>systemd.exec</b>(5).</p>
<p>With <b>show</b>, well-known IDs are printed (for now, only GPT partition type UUIDs), along with brief identifier strings. When no arguments are specified, all known IDs are shown. When arguments are specified, they may be the identifiers or ID values of one or more known IDs, which are then printed with their name, or arbitrary IDs, which are then printed with a placeholder name. Combine with <b>--uuid</b> to list the IDs in UUID style, i.e. the way GPT partition type UUIDs are usually shown.</p>
<p><b>machine-id</b>, <b>boot-id</b>, and <b>show</b> may be combined with the <b>--app-specific=</b><b></b><i>app-id</i> switch to generate application-specific IDs. See <b><a href="/docs/linux/man/3-sd_id128_get_machine/">sd_id128_get_machine</a></b>(3) for the discussion when this is useful. Support for <b>show --app-specific=</b> was added in version 255.</p>
<p><b>var-partition-uuid</b> prints a UUID which, following the <b>UAPI.2 Discoverable Partitions Specification</b>[1], should be used as the GPT partition UUID for /var/, being derived from the GPT partition type, keyed by the local /etc/machine-id. Added in version 257.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-p</b>, <b>--pretty</b></p>
<p>Generate output as programming language snippets.</p><p>Added in version 240.</p> <p><b>-P</b>, <b>--value</b></p>
<p>Only print the value. May be combined with <b>-u</b>/<b>--uuid</b>.</p><p>Added in version 255.</p> <p><b>-a </b><b></b><i>app-id</i>, <b>--app-specific=</b><b></b><i>app-id</i></p>
<p>With this option, identifiers will be printed that are the result of hashing the application identifier <i>app-id</i> and another ID. The <i>app-id</i> argument must be a valid sd-id128 string identifying the application. When used with <b>machine-id</b>, the other ID will be the machine ID as described in <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), when used with <b>boot-id</b>, the other ID will be the boot ID, and when used with <b>show</b>, the other ID or IDs should be specified via the positional arguments.</p><p>Added in version 240.</p> <p><b>-u</b>, <b>--uuid</b></p>
<p>Generate output as a UUID formatted in the &quot;canonical representation&quot;, with five groups of digits separated by hyphens. See the Wikipedia entry for <b>Universally Unique Identifiers</b>[2] for more discussion.</p><p>Added in version 244.</p> <p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> if running on a terminal, and <b>--json=short</b> otherwise.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, and a non-zero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Show a well-known UUID</b></p>
 <pre>$ systemd-id128 show --value user-home
773f91ef66d449b5bd83d683bf40ad16
$ systemd-id128 show --value --uuid user-home
773f91ef-66d4-49b5-bd83-d683bf40ad16
$ systemd-id128 show 773f91ef-66d4-49b5-bd83-d683bf40ad16
NAME      ID
user-home 773f91ef66d449b5bd83d683bf40ad16</pre> <p><b>Example 2. Generate an application-specific UUID</b></p>
 <pre>$ systemd-id128 machine-id -u
3a9d668b-4db7-4939-8a4a-5e78a03bffb7
$ systemd-id128 new -u
1fb8f24b-02df-458d-9659-cc8ace68e28a
$ systemd-id128 machine-id -u -a 1fb8f24b-02df-458d-9659-cc8ace68e28a
47b82cb1-5339-43da-b2a6-1c350aef1bd1
$ systemd-id128 -Pu show 3a9d668b-4db7-4939-8a4a-5e78a03bffb7 \
    -a 1fb8f24b-02df-458d-9659-cc8ace68e28a
47b82cb1-5339-43da-b2a6-1c350aef1bd1</pre> <p>On a given machine with the ID 3a9d668b-4db7-4939-8a4a-5e78a03bffb7, for the application 1fb8f24b-02df-458d-9659-cc8ace68e28a, we generate an application-specific machine ID (47b82cb1-5339-43da-b2a6-1c350aef1bd1). If we want to later recreate the same calculation on a different machine, we need to specify both IDs explicitly as parameters to <b>show</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-id128/">sd-id128</a></b>(3), <b><a href="/docs/linux/man/3-sd_id128_get_machine/">sd_id128_get_machine</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
<dl> 
<dt> 2.</dt> 
<dd>Universally Unique Identifiers</dd>
</dl>
<p>https://en.wikipedia.org/wiki/Universally_unique_identifier#Format</p>

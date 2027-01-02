---
title: "systemd-imdsd-early-network.service(8)"
name: "systemd-imdsd-early-network-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-imdsd-early-network-service/"
description: "systemd-imdsd@.service, systemd-imdsd, systemd-imdsd.socket, systemd-imdsd-early-network.service – Cloud IMDS (Instance Metadata Service) client"
---

<p>systemd-imdsd@.service, systemd-imdsd, systemd-imdsd.socket, systemd-imdsd-early-network.service – Cloud IMDS (Instance Metadata Service) client</p> <h2>SYNOPSIS</h2>
<p>systemd-imdsd@.service</p><p>systemd-imdsd.socket</p><p>systemd-imdsd-early-network.service</p><p>/usr/lib/systemd/systemd-imdsd</p><h2>DESCRIPTION</h2>
<p><b>systemd-imdsd@.service</b> is a system service that provides local access to IMDS (Instance Metadata Service; or equivalent) functionality, as provided by many public clouds.</p>
<p>The service provides a Varlink IPC interface via /run/systemd/io.systemd.InstanceMetadata to query IMDS fields.</p>
<p>systemd-imdsd-early-network.service is a system service that generates a <b><a href="/docs/linux/man/8-systemd-networkd-service/">systemd-networkd.service</a></b>(8) compatible <b><a href="/docs/linux/man/5-systemd-network/">systemd.network</a></b>(5) file for configuring the early-boot network in order to be able to contact the IMDS endpoint.</p>
<p>The <b>systemd-imds</b>(1) tool may be used to query information from this service.</p> <h2>KERNEL COMMAND LINE OPTIONS</h2>
<p>The IMDS endpoint is typically determined automatically via <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7) records, but can also be configured explicitly via the kernel command line, via the following options:</p>
<p><i>systemd.imds.network=</i></p>
<p>Takes one of &quot;off&quot;, &quot;locked&quot;, &quot;unlocked&quot;. Controls whether and how to set up networking for IMDS endpoint access. Unless set to &quot;off&quot; early boot networking is enabled, ensuring that the IMDS endpoint can be reached. If set to &quot;locked&quot; direct access to the IMDS endpoint by regular unprivileged processes is disabled via a &quot;prohibit&quot; route, so that any access must be done through systemd-imdsd@.service or its associated tools. If set to &quot;unlocked&quot; (the default) this &quot;prohibit&quot; route is not created, and regular unprivileged processes can directly contact IMDS.</p><p>Added in version 261.</p> <p><i>systemd.imds.vendor=</i></p>
<p>A short string identifying the cloud vendor.</p><p>Example:</p>
 <pre>systemd.imds.vendor=foobarcloud</pre> <p>Added in version 261.</p> <p><i>systemd.imds.token_url=</i></p>
<p>If a bearer token must be acquired to talk to the IMDS service, this is the URL to acquire it from.</p><p>Added in version 261.</p> <p><i>systemd.imds.refresh_header_name=</i></p>
<p>Takes a HTTP header field name (excluding the &quot;:&quot;) that declares the header field for passing the TTL value (in seconds) to the HTTP server when acquiring a token. Only applies if <i>systemd.imds.token_url=</i> is set too.</p><p>Added in version 261.</p> <p><i>systemd.imds.data_url=</i></p>
<p>Takes the base URL to acquire the IMDS data from (the IMDS &quot;endpoint&quot;). All data fields are acquired from below this URL. This URL should typically not end in &quot;/&quot;.</p><p>The data URLs are concatenated from this base URL, the IMDS &quot;key&quot; and the suffix configured via <i>systemd.imds.data_url_suffix=</i> below. Well-known IMDS &quot;keys&quot; can be configured via the <i>systemd.imds.key=*</i> options below.</p>
<p>Example:</p>
 <pre>systemd.imds.data_url=http://169.254.169.254/metadata</pre> <p>Added in version 261.</p> <p><i>systemd.imds.data_url_suffix=</i></p>
<p>If specified, this field is appended to the end of the data URL (after appending the IMDS &quot;key&quot; to the data base URL), see above.</p><p>Example:</p>
 <pre>systemd.imds.data_url_suffix=?api-version=2025-04-07&amp;format=text</pre> <p>Added in version 261.</p> <p><i>systemd.imds.token_header_name=</i></p>
<p>Takes a HTTP header field name (excluding the &quot;:&quot;) that declares the header field to pass the bearer token acquired from the token URL (see above) in. Only applies if <i>systemd.imds.token_url=</i> is set too.</p><p>Added in version 261.</p> <p><i>systemd.imds.extra_header=</i></p>
<p>Takes a full HTTP header expression (both field name and value, separated by a colon &quot;:&quot;) to pass to the HTTP server when requesting data. May be used multiple times to set multiple headers.</p><p>Example:</p>
 <pre>systemd.imds.extra_header=Metadata:true</pre> <p>Added in version 261.</p> <p><i>systemd.imds.address_ipv4=</i></p>
<p>Configures the IPv4 address the IMDS endpoint is contacted on. This should typically be the IP address also configured via <i>systemd.imds.data_url=</i> (if IPv4 is used) and is used to set up IP routing.</p><p>Example:</p>
 <pre>systemd.imds.address_ipv4=169.254.169.254</pre> <p>Added in version 261.</p> <p><i>systemd.imds.address_ipv6=</i></p>
<p>Configures the IPv6 address the IMDS endpoint is contacted on. This should typically be the IP address also configured via <i>systemd.imds.data_url=</i> (if IPv6 is used) and is used to set up IP routing.</p><p>Added in version 261.</p> <p><i>systemd.imds.key.hostname=</i>, <i>systemd.imds.key.region=</i>, <i>systemd.imds.key.zone=</i>, <i>systemd.imds.key.ipv4_public=</i>, <i>systemd.imds.key.ipv6_public=</i>, <i>systemd.imds.key.ssh_key=</i>, <i>systemd.imds.key.userdata=</i>, <i>systemd.imds.key.userdata_base=</i>, <i>systemd.imds.key.userdata_base64=</i></p>
<p>Configures strings to concatenate to the data base URL (see above) to acquire data for various &quot;well-known&quot; fields. These strings must begin with a &quot;/&quot;. They should return the relevant data in plain text.</p><p>A special case are the three &quot;userdata&quot; keys: the option <i>systemd.imds.key.userdata_base=</i> should be used if the IMDS service knows a concept of multiple userdata fields, and a field identifier thus still needs to be appended to the userdata base URL. The option <i>systemd.imds.key.userdata=</i> should be used if only a single userdata field is supported. The option <i>systemd.imds.key.userdata_base64=</i> should be used in the same case, but only if the userdata field is encoded in Base64.</p>
<p>Example:</p>
 <pre>systemd.imds.key.hostname=/instance/compute/osProfile/computerName</pre> <p>Added in version 261.</p> <h2>CREDENTIALS</h2>
<p>systemd-imdsd@.service supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5) for details). The following credentials are used when passed in:</p>
<p><i>imds.vendor</i>, <i>imds.vendor_token</i>, <i>imds.refresh_header_name</i>, <i>imds.data_url</i>, <i>imds.data_url_suffix</i>, <i>imds.token_header_name</i>, <i>imds.extra_header</i>, <i>imds.extra_header2</i>, <i>imds.extra_header3</i>, <i>imds.extra_header...</i>, <i>imds.address_ipv4</i>, <i>imds.address_ipv6</i>, <i>imds.key_hostname</i>, <i>imds.key_region</i>, <i>imds.key_zone</i>, <i>imds.key_ipv4_public</i>, <i>imds.key_ipv6_public</i>, <i>imds.key_ssh_key</i>, <i>imds.key_userdata</i>, <i>imds.key_userdata_base</i>, <i>imds.key_userdata_base64</i></p>
<p>The various IMDS endpoint parameters. The semantics are very close to those configurable via kernel command line, see above for the matching list.</p><p>Added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-imds</b>(1), <b>systemd-imds-generator</b>(8), <b><a href="/docs/linux/man/8-systemd-networkd-service/">systemd-networkd.service</a></b>(8)</p>

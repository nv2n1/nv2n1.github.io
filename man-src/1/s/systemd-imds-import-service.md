---
title: "systemd-imds-import.service(1)"
name: "systemd-imds-import-service"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-imds-import-service/"
description: "systemd-imds, systemd-imds-import.service – Cloud IMDS (Instance Metadata Service) tool"
---

<p>systemd-imds, systemd-imds-import.service – Cloud IMDS (Instance Metadata Service) tool</p> <h2>SYNOPSIS</h2>
<p>systemd-imds-import.service</p><p>systemd-imds [OPTIONS...] [KEY]</p><h2>DESCRIPTION</h2>
<p><b>systemd-imds</b> is a tool for acquiring data from IMDS (Instance Metadata Service), as provided in many cloud environments. It is a client to <b>systemd-imdsd@.service</b>(8), and provides access to IMDS data from shell environments.</p>
<p>The tool can operate in one of five modes:</p>

<p>•Without positional arguments (and without the <b>--well-known=</b> switch) general IMDS service data and a few well known fields are displayed in human friendly form.</p>

<p>•With a positional argument (and without <b>--well-known=</b>) the IMDS data referenced by the specified key is acquired and written to standard output, in unprocessed form. IMDS keys are the part of the IMDS acquisition URL that are suffixed to the base URL. IMDS keys must begin with a slash (&quot;/&quot;). Note that IMDS keys are typically implementation-specific.</p>

<p>•With the <b>--well-known=</b> option specified (see below), the indicated well-known field is written to standard output, in unprocessed form. The concept of well-known fields abstracts IMDS implementation differences to some level, exposing a unified interface for IMDS fields that typically exist on many different implementations, but under implementation-specific keys.</p>

<p>•With the <b>--userdata</b> option specified (see below) the &quot;userdata&quot; provided via IMDS is written to standard output. Under the hood this is similar to <b>--well-known=userdata-base</b>, <b>--well-known=userdata</b> or <b>--well-known=userdata-base64</b>. Each of the three is tried in turn (in this order), and the first available is returned. For <b>--well-known=userdata-base</b> the &quot;systemd-userdata&quot; userdata item is requested. For <b>--well-known=userdata-base64</b> the returned data is automatically Base64-decoded.</p>

<p>•With the <b>--import</b> option specified, various well known and userdata fields are imported into the local credential store, where they are used to configure and parameterize the system. For details see below.</p> <h2>OPTIONS AND COMMANDS</h2>
<p><b>--well-known=</b>, <b>-K</b></p>
<p>Takes one of &quot;hostname&quot;, &quot;region&quot;, &quot;zone&quot;, &quot;ipv4-public&quot;, &quot;ipv6-public&quot;, &quot;ssh-key&quot;, &quot;userdata&quot;, &quot;userdata-base&quot;, &quot;userdata-base64&quot;. Acquires a specific &quot;well-known&quot; field from IMDS. Many of these fields are commonly supported by various IMDS implementations, but typically some fields are not. Note that if <b>--well-known=userdata-base</b> is used an additional subkey should be specified as positional argument, which encodes the specific userdata item to acquire.</p><p>Added in version 261.</p> <p><b>--refresh=</b></p>
<p>Takes a time in seconds as argument, and indicates the required &quot;freshness&quot; of the data, in case cached data is used.</p><p>Added in version 261.</p> <p><b>--cache=</b></p>
<p>Takes a boolean. If set to false local caching of IMDS is disabled, and the data is always acquired fresh from the IMDS endpoint.</p><p>Added in version 261.</p> <p><b>--userdata</b>, <b>-u</b></p>
<p>Acquire this instance's IMDS user data, if available. See above for details.</p><p>Added in version 261.</p> <p><b>--import</b></p>
<p>Acquires IMDS data and writes relevant fields as credentials to /run/credstore/. This currently covers:</p>
<p>•If the IMDS user data is a valid JSON object containing a field <i>systemd.credentials</i> (with a JSON array as value) it is processed, importing arbitrary credentials listed in the array. Each array item must have a <i>name</i> field indicating the credential name. It may have one <i>text</i>, <i>data</i> or <i>encrypted</i> field, containing the credential data. If <i>text</i> is used the value shall be a literal string of the credential value. If <i>data</i> is used the value may be arbitrary binary data encoded in a Base64 string. If <i>encrypted</i> is used the value shall be a Base64 encoded encrypted credential. See <b><a href="/docs/linux/man/7-systemd-system-credentials/">systemd.system-credentials</a></b>(7) for information about credentials that may be imported this way.</p>

<p>•If the well-known <i>ssh-key</i> field is available, its value will be imported into the <i>ssh.authorized_keys.root</i> credential.</p>

<p>•If the well-known <i>hostname</i> field is available, its value will be imported into the <i>firstboot.hostname</i> credential.</p>
<p>This command is invoked by the systemd-imds-import.service run at boot.</p>
<p>Added in version 261.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-imdsd@.service</b>(8), <b>systemd-imds-generator</b>(8), <b><a href="/docs/linux/man/7-systemd-system-credentials/">systemd.system-credentials</a></b>(7)</p>

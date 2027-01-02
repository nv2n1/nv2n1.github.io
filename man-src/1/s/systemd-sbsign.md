---
title: "systemd-sbsign(1)"
name: "systemd-sbsign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-sbsign/"
description: "systemd-sbsign – Sign PE binaries for EFI Secure Boot"
---

<p>systemd-sbsign – Sign PE binaries for EFI Secure Boot</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-sbsign [OPTIONS...] {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-sbsign</b> can be used to sign PE binaries for EFI Secure Boot.</p> <h2>COMMANDS</h2>
<p><b>sign</b></p>
<p>Signs the given PE binary for EFI Secure Boot. Takes a path to a PE binary as its argument. If the PE binary already has a certificate table, the new signature will be added to it. Otherwise, a new certificate table will be created. The signed PE binary will be written to the path specified with <b>--output=</b>.</p><p>Added in version 257.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--output=</b><b></b><i>PATH</i></p>
<p>Specifies the path where to write the signed PE binary or the data to be signed offline when using the <b>--prepare-offline-signing</b> option.</p><p>Added in version 257.</p> <p><b>--private-key=</b><b></b><i>PATH/URI</i>, <b>--private-key-source=</b><b></b><i>TYPE</i><b>[:</b><b></b><i>NAME</i><b>]</b>, <b>--certificate=</b><b></b><i>PATH</i>, <b>--certificate-source=</b><b></b><i>TYPE</i><b>[:</b><b></b><i>NAME</i><b>]</b></p>
<p>Set the Secure Boot private key and certificate for use with the <b>sign</b> verb. The <b>--certificate=</b> option takes a path to a PEM-encoded X.509 certificate or a URI that's passed to the OpenSSL provider configured with <b>--certificate-source</b>. The <b>--certificate-source</b> option takes one of &quot;file&quot; or &quot;provider&quot;, with the latter being followed by a specific provider identifier, separated with a colon, e.g. &quot;provider:pkcs11&quot;. The <b>--private-key=</b> option takes a path or a URI that will be passed to the OpenSSL engine or provider, as specified by <b>--private-key-source=</b> as a &quot;type:name&quot; tuple, such as &quot;engine:pkcs11&quot;. The specified OpenSSL signing engine or provider will be used to sign the PE binary.</p><p>Added in version 257.</p> <p><b>--prepare-offline-signing</b></p>
<p>When this option is specified, the <b>sign</b> command writes the data that should be signed to the path specified with <b>--output=</b> instead of writing the signed PE binary. This data can then be signed out of band after which the signature can be attached to the PE binary using the <b>--signed-data=</b> and <b>--signed-data-signature=</b> options.</p><p>Added in version 258.</p> <p><b>--signed-data=</b><b></b><i>PATH</i>, <b>--signed-data-signature=</b><b></b><i>PATH</i></p>
<p>Configure the signed data (as written to the path specified with <b>--output=</b> when using the <b>--prepare-offline-signing</b> option) and corresponding signature for the <b>sign</b> command.</p><p>Added in version 258.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Offline EFI secure boot signing of a PE binary</b></p>
<p>The following does offline secure boot signing of systemd-boot:</p>
 <pre>SD_BOOT=&quot;$(find /usr/lib/systemd/boot/efi/ -name &quot;systemd-boot*.efi&quot; | head -n1)&quot;
# Extract the data that should be signed offline.
/usr/lib/systemd/systemd-sbsign \
    sign \
    --certificate=secure-boot-certificate.pem \
    --output=signed-data.bin \
    --prepare-offline-signing \
    &quot;$SD_BOOT&quot;
# Sign the data out-of-band. This step usually happens out-of-band on a separate system.
openssl dgst -sha256 -sign secure-boot-private-key.pem -out signed-data.sig signed-data.bin
# Attach the signed data and its signature to the systemd-boot PE binary.
/usr/lib/systemd/systemd-sbsign \
    sign \
    --certificate=secure-boot-certificate.pem \
    --output=&quot;$SD_BOOT.signed&quot; \
    --signed-data=signed-data.bin \
    --signed-data-signature=signed-data.sig \
    &quot;$SD_BOOT&quot;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1)</p>

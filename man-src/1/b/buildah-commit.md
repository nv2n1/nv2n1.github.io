---
title: "buildah-commit(1)"
name: "buildah-commit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-commit/"
description: "buildah-commit – Create an image from a working container."
---

<p>buildah-commit – Create an image from a working container.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah commit [options] container [image]</code></pre><h2>DESCRIPTION</h2>
<p>Writes a new image using the specified container's read-write layer and if it is based on an image, the layers of that image. If <i>image</i> does not begin with a registry name component, <b>localhost</b> will be added to the name. If <i>image</i> is not provided, the image will have no name. When an image has no name, the <b>buildah images</b> command will display <b>&lt;none&gt;</b> in the <b>REPOSITORY</b> and <b>TAG</b> columns.</p>

<p>The <i>image</i> value supports all transports from <b><a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5)</b>. If no transport is specified, the <b>containers-storage</b> (i.e., local storage) transport is used.</p>
 <h2>RETURN VALUE</h2>
<p>The image ID of the image that was created. On error, 1 is returned and errno is returned.</p>
 <h2>OPTIONS</h2>
<p><b>--add-file</b> <i>source[:destination]</i></p>

<p>Read the contents of the file <b>source</b> and add it to the committed image as a file at <b>destination</b>. If <b>destination</b> is not specified, the path of <b>source</b> will be used. The new file will be owned by UID 0, GID 0, have 0644 permissions, and be given the timestamp specified to the <b>--timestamp</b> option if it is specified. This option can be specified multiple times.</p>

<p><b>--annotation</b> <i>annotation[=value]</i></p>

<p>Add an image <i>annotation</i> (e.g. annotation=<i>value</i>) to the image metadata. Can be used multiple times. If <i>annotation</i> is named, but neither <b>=</b> nor a <b>value</b> is provided, then the <i>annotation</i> is set to an empty value.</p>

<p>Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.</p>

<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. This file is created using <b>buildah login</b>.</p>

<p>If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--change</b>, <b>-c</b> <i>&quot;INSTRUCTION&quot;</i></p>

<p>Apply the change to the committed image that would have been made if it had been built using a Containerfile which included the specified instruction. This option can be specified multiple times.</p>

<p><b>--config</b> <i>filename</i></p>

<p>Read a JSON-encoded version of an image configuration object from the specified file, and merge the values from it with the configuration of the image being committed.</p>

<p><b>--created-annotation</b></p>

<p>Add an image <i>annotation</i> (see also <b>--annotation</b>) to the image metadata setting &quot;org.opencontainers.image.created&quot; to the current time, or to the datestamp specified to the <b>--source-date-epoch</b> or <b>--timestamp</b> flag, if either was used. If <i>false</i>, no such annotation will be present in the written image.</p>

<p>Note: this information is not present in Docker image formats, so it is discarded when writing images in Docker formats.</p>

<p><b>--creds</b> <i>creds</i></p>

<p>The [username[:password]] to use to authenticate with the registry if required. If one or both values are not supplied, a command line prompt will appear and the value can be entered. The password is entered without echo.</p>

<p><b>--cw</b> <i>options</i></p>

<p>Produce an image suitable for use as a confidential workload running in a trusted execution environment (TEE) using krun (i.e., <i>crun</i> built with the libkrun feature enabled and invoked as <i>krun</i>). Instead of the conventional contents, the root filesystem of the image will contain an encrypted disk image and configuration information for krun.</p>

<p>The value for <i>options</i> is a comma-separated list of key=value pairs, supplying configuration information which is needed for producing the additional data which will be included in the container image.</p>

<p>Recognized <i>keys</i> are:</p>

<p><i>attestation_url</i>: The location of a key broker / attestation server. If a value is specified, the new image's workload ID, along with the passphrase used to encrypt the disk image, will be registered with the server, and the server's location will be stored in the container image. At run-time, krun is expected to contact the server to retrieve the passphrase using the workload ID, which is also stored in the container image. If no value is specified, a <i>passphrase</i> value <i>must</i> be specified.</p>

<p><i>cpus</i>: The number of virtual CPUs which the image expects to be run with at run-time. If not specified, a default value will be supplied.</p>

<p><i>firmware_library</i>: The location of the libkrunfw-sev shared library. If not specified, <b>buildah</b> checks for its presence in a number of hard-coded locations.</p>

<p><i>memory</i>: The amount of memory which the image expects to be run with at run-time, as a number of megabytes. If not specified, a default value will be supplied.</p>

<p><i>passphrase</i>: The passphrase to use to encrypt the disk image which will be included in the container image. If no value is specified, but an <i>attestation_url</i> value is specified, a randomly-generated passphrase will be used. The authors recommend setting an <i>attestation_url</i> but not a <i>passphrase</i>.</p>

<p><i>slop</i>: Extra space to allocate for the disk image compared to the size of the container image's contents, expressed either as a percentage (..%) or a size value (bytes, or larger units if suffixes like KB or MB are present), or a sum of two or more such specifications separated by &quot;+&quot;. If not specified, <b>buildah</b> guesses that 25% more space than the contents will be enough, but this option is provided in case its guess is wrong. If the specified or computed size is less than 10 megabytes, it will be increased to 10 megabytes.</p>

<p><i>type</i>: The type of trusted execution environment (TEE) which the image should be marked for use with. Accepted values are &quot;SEV&quot; (AMD Secure Encrypted Virtualization - Encrypted State) and &quot;SNP&quot; (AMD Secure Encrypted Virtualization - Secure Nested Paging). If not specified, defaults to &quot;SNP&quot;.</p>

<p><i>workload_id</i>: A workload identifier which will be recorded in the container image, to be used at run-time for retrieving the passphrase which was used to encrypt the disk image. If not specified, a semi-random value will be derived from the base image's image ID.</p>

<p><b>--disable-compression</b>, <b>-D</b></p>

<p>Don't compress filesystem layers when building the image unless it is required by the location where the image is being written. This is the default setting, because image layers are compressed automatically when they are pushed to registries, and images being written to local storage would only need to be decompressed again to be stored. Compression can be forced in all cases by specifying <b>--disable-compression=false</b>.</p>

<p><b>--encrypt-layer</b> <i>layer(s)</i></p>

<p>Layer(s) to encrypt: 0-indexed layer indices with support for negative indexing (e.g. 0 is the first layer, -1 is the last layer). If not defined, will encrypt all layers if encryption-key flag is specified.</p>

<p><b>--encryption-key</b> <i>key</i></p>

<p>The [protocol:keyfile] specifies the encryption protocol, which can be JWE (RFC7516), PGP (RFC4880), and PKCS7 (RFC2315) and the key material required for image encryption. For instance, jwe:/path/to/key.pem or pgp:admin@example.com or pkcs7:/path/to/x509-file.</p>

<p><b>--format</b>, <b>-f</b> <i>[oci | docker]</i></p>

<p>Control the format for the image manifest and configuration data. Recognized formats include <i>oci</i> (OCI image-spec v1.0, the default) and <i>docker</i> (version 2, using schema format 2 for the manifest).</p>

<p>Note: You can also override the default format by setting the BUILDAH_FORMAT environment variable. <b>export BUILDAH_FORMAT=docker</b></p>

<p><b>--identity-label</b> <i>bool-value</i></p>

<p>Adds a label <b>io.buildah.version</b> with its value set to the version of buildah which committed the image (default true unless <b>--timestamp</b> or <b>--source-date-epoch</b> is used).</p>

<p><b>--iidfile</b> <i>ImageIDfile</i></p>

<p>Write the image ID to the file.</p>

<p><b>--manifest</b> &quot;listName&quot;</p>

<p>Name of the manifest list to which the built image will be added. Creates the manifest list if it does not exist. This option is useful for building multi architecture images.</p>

<p><b>--omit-history</b> <i>bool-value</i></p>

<p>Omit build history information in the built image. (default false).</p>

<p>This option is useful for the cases where end users explicitly want to set <b>--omit-history</b> to omit the optional <b>History</b> from built images or when working with images built using build tools that do not include <b>History</b> information in their images.</p>

<p><b>--pull</b></p>

<p>When the <i>--pull</i> flag is enabled or set explicitly to <b>true</b> (with <i>--pull=true</i>), attempt to pull the latest versions of SBOM scanner images from the registries listed in registries.conf if a local SBOM scanner image does not exist or the image in the registry is newer than the one in local storage. Raise an error if the SBOM scanner image is not in any listed registry and is not present locally.</p>

<p>If the flag is disabled (with <i>--pull=false</i>), do not pull SBOM scanner images from registries, use only local versions. Raise an error if a SBOM scanner image is not present locally.</p>

<p>If the pull flag is set to <b>always</b> (with <i>--pull=always</i>), pull SBOM scanner images from the registries listed in registries.conf. Raise an error if a SBOM scanner image is not found in the registries, even if an image with the same name is present locally.</p>

<p>If the pull flag is set to <b>missing</b> (with <i>--pull=missing</i>), pull SBOM scanner images only if they could not be found in the local containers storage. Raise an error if no image could be found and the pull fails.</p>

<p>If the pull flag is set to <b>never</b> (with <i>--pull=never</i>), do not pull SBOM scanner images from registries, use only the local versions. Raise an error if the image is not present locally.</p>

<p><b>--quiet</b>, <b>-q</b></p>

<p>When writing the output image, suppress progress output.</p>

<p><b>--rewrite-timestamp</b></p>

<p>When generating the new layer for the image, ensure that no newly added content bears a timestamp later than the value used by the <b>--source-date-epoch</b> flag, if one was provided, by replacing any timestamps which are later than that value, with that value.</p>

<p><b>--rm</b> Remove the working container and its contents after creating the image. Default leaves the container and its content in place.</p>

<p><b>--sbom</b> <i>preset</i></p>

<p>Generate SBOMs (Software Bills Of Materials) for the output image by scanning the working container and build contexts using the named combination of scanner image, scanner commands, and merge strategy. Must be specified with one or more of <b>--sbom-image-output</b>, <b>--sbom-image-purl-output</b>, <b>--sbom-output</b>, and <b>--sbom-purl-output</b>. Recognized presets, and the set of options which they equate to:</p>
<ul> <li>&quot;syft&quot;, &quot;syft-cyclonedx&quot;: <br/> --sbom-scanner-image=ghcr.io/anchore/syft <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{ROOTFS} --output cyclonedx-json={OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{CONTEXT} --output cyclonedx-json={OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version</li> <li>&quot;syft-spdx&quot;: <br/> --sbom-scanner-image=ghcr.io/anchore/syft <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{ROOTFS} --output spdx-json={OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;/syft scan -q dir:{CONTEXT} --output spdx-json={OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo</li> <li>&quot;trivy&quot;, &quot;trivy-cyclonedx&quot;: <br/> --sbom-scanner-image=ghcr.io/aquasecurity/trivy <br/> --sbom-scanner-command=&quot;trivy filesystem -q {ROOTFS} --format cyclonedx --output {OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;trivy filesystem -q {CONTEXT} --format cyclonedx --output {OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-cyclonedx-by-component-name-and-version</li> <li>&quot;trivy-spdx&quot;: <br/> --sbom-scanner-image=ghcr.io/aquasecurity/trivy <br/> --sbom-scanner-command=&quot;trivy filesystem -q {ROOTFS} --format spdx-json --output {OUTPUT}&quot; <br/> --sbom-scanner-command=&quot;trivy filesystem -q {CONTEXT} --format spdx-json --output {OUTPUT}&quot; <br/> --sbom-merge-strategy=merge-spdx-by-package-name-and-versioninfo  </li>
</ul>
<p><b>--sbom-image-output</b> <i>path</i></p>

<p>When generating SBOMs, store the generated SBOM in the specified path in the output image. There is no default.</p>

<p><b>--sbom-image-purl-output</b> <i>path</i></p>

<p>When generating SBOMs, scan them for PURL (package URL ⟨https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst⟩) information, and save a list of found PURLs to the named file in the local filesystem. There is no default.</p>

<p><b>--sbom-merge-strategy</b> <i>method</i></p>

<p>If more than one <b>--sbom-scanner-command</b> value is being used, use the specified method to merge the output from later commands with output from earlier commands. Recognized values include:</p>
<ul> <li>cat <br/> Concatenate the files.</li> <li>merge-cyclonedx-by-component-name-and-version <br/> Merge the &quot;component&quot; fields of JSON documents, ignoring values from <br/> documents when the combination of their &quot;name&quot; and &quot;version&quot; values is <br/> already present. Documents are processed in the order in which they are <br/> generated, which is the order in which the commands that generate them <br/> were specified.</li> <li>merge-spdx-by-package-name-and-versioninfo <br/> Merge the &quot;package&quot; fields of JSON documents, ignoring values from <br/> documents when the combination of their &quot;name&quot; and &quot;versionInfo&quot; values is <br/> already present. Documents are processed in the order in which they are <br/> generated, which is the order in which the commands that generate them <br/> were specified.  </li>
</ul>
<p><b>--sbom-output</b> <i>file</i></p>

<p>When generating SBOMs, store the generated SBOM in the named file on the local filesystem. There is no default.</p>

<p><b>--sbom-purl-output</b> <i>file</i></p>

<p>When generating SBOMs, scan them for PURL (package URL ⟨https://github.com/package-url/purl-spec/blob/master/PURL-SPECIFICATION.rst⟩) information, and save a list of found PURLs to the named file in the local filesystem. There is no default.</p>

<p><b>--sbom-scanner-command</b> <i>image</i></p>

<p>Generate SBOMs by running the specified command from the scanner image. If multiple commands are specified, they are run in the order in which they are specified. These text substitutions are performed: <br/> - {ROOTFS} <br/> The root of the built image's filesystem, bind mounted. <br/> - {CONTEXT} <br/> The build context and additional build contexts, bind mounted. <br/> - {OUTPUT} <br/> The name of a temporary output file, to be read and merged with others or copied elsewhere.</p>

<p><b>--sbom-scanner-image</b> <i>image</i></p>

<p>Generate SBOMs using the specified scanner image.</p>

<p><b>--sign-by</b> <i>fingerprint</i></p>

<p>Sign the new image using the GPG key that matches the specified fingerprint.</p>

<p><b>--source-date-epoch</b> <i>seconds</i></p>

<p>Set the &quot;created&quot; timestamp for the image to this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) to make it easier to create deterministic builds (defaults to $SOURCE_DATE_EPOCH if set, otherwise the current time will be used).</p>

<p>The &quot;created&quot; timestamp is written into the image's configuration and manifest when the image is committed, so committing the same working container at two different times will produce images with different sha256 hashes, even if no other changes were made to the working container in between.</p>

<p>When --source-date-epoch is set, the &quot;created&quot; timestamp is always set to the time specified, which should allow for identical images to be committed at different times.</p>

<p>Conflicts with the similar <b>--timestamp</b> flag, which also sets its specified time on layer contents.</p>

<p><b>--squash</b></p>

<p>Squash all of the new image's layers (including those inherited from a base image) into a single new layer.</p>

<p><b>--timestamp</b> <i>seconds</i></p>

<p>Set the &quot;created&quot; timestamp for the image to this number of seconds since the epoch (Unix time 0, i.e., 00:00:00 UTC on 1 January 1970) to make it easier to create deterministic builds (defaults to current time).</p>

<p>The &quot;created&quot; timestamp is written into the image's configuration and manifest when the image is committed, so committing the same working container at two different times will produce images with different sha256 hashes, even if no other changes were made to the working container in between.</p>

<p>When --timestamp is set, the &quot;created&quot; timestamp is always set to the time specified, which should allow for identical images to be committed at different times. All content in the new layer added as part of the image will also bear this timestamp.</p>

<p>Conflicts with the similar <b>--source-date-epoch</b> flag, which by default does not affect the timestamps of layer contents.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>

<p><b>--unsetannotation</b> <i>annotation</i></p>

<p>Unset the image annotation, causing the annotation not to be inherited from the base image.</p>

<p><b>--unsetenv</b> <i>env</i></p>

<p>Unset environment variables from the final image.</p>
 <h2>EXAMPLE</h2>
<p>This example saves an image based on the container. <br/> <b>buildah commit containerID newImageName</b></p>

<p>This example saves an image named newImageName based on the container and removes the working container. <br/> <b>buildah commit --rm containerID newImageName</b></p>

<p>This example commits to an OCI archive file named /tmp/newImageName based on the container. <br/> <b>buildah commit containerID oci-archive:/tmp/newImageName</b></p>

<p>This example saves an image with no name, removes the working container, and creates a new container using the image's ID. <br/> <b>buildah from $(buildah commit --rm containerID)</b></p>

<p>This example saves an image based on the container disabling compression. <br/> <b>buildah commit --disable-compression containerID</b></p>

<p>This example saves an image named newImageName based on the container disabling compression. <br/> <b>buildah commit --disable-compression containerID newImageName</b></p>

<p>This example commits the container to the image on the local registry while turning off tls verification. <br/> <b>buildah commit --tls-verify=false containerID docker://localhost:5000/imageId</b></p>

<p>This example commits the container to the image on the local registry using credentials and certificates for authentication. <br/> <b>buildah commit --cert-dir ~/auth --tls-verify=true --creds=username:password containerID docker://localhost:5000/imageId</b></p>

<p>This example commits the container to the image on the local registry using credentials from the /tmp/auths/myauths.json file and certificates for authentication. <br/> <b>buildah commit --authfile /tmp/auths/myauths.json --cert-dir ~/auth --tls-verify=true --creds=username:password containerID docker://localhost:5000/imageName</b></p>

<p>This example saves an image based on the container, but stores dates based on epoch time. <b>buildah commit --timestamp=0 containerID newImageName</b></p>
 <h3>Building an multi-architecture image using the --manifest option (requires emulation software)</h3>
<pre>#!/bin/sh
build() {
	ctr=$(./bin/buildah from --arch $1 ubi8)
	./bin/buildah run $ctr dnf install -y iputils
	./bin/buildah commit --manifest ubi8ping $ctr
}
build arm
build amd64
build s390x
</pre>
 <h2>ENVIRONMENT</h2>
<p><b>BUILD_REGISTRY_SOURCES</b></p>

<p>BUILD_REGISTRY_SOURCES, if set, is treated as a JSON object which contains lists of registry names under the keys <b>insecureRegistries</b>, <b>blockedRegistries</b>, and <b>allowedRegistries</b>.</p>

<p>When committing an image, if the image is to be given a name, the portion of the name that corresponds to a registry is compared to the items in the <b>blockedRegistries</b> list, and if it matches any of them, the commit attempt is denied. If there are registries in the <b>allowedRegistries</b> list, and the portion of the name that corresponds to the registry is not in the list, the commit attempt is denied.</p>

<p><b>TMPDIR</b> The TMPDIR environment variable allows the user to specify where temporary files are stored while pulling and pushing images. Defaults to '/var/tmp'.</p>
 <h2>FILES</h2>
<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion.</p>

<p><b>policy.json</b> (<b>/etc/containers/policy.json</b>)</p>

<p>Signature policy file. This defines the trust policy for container images. Controls which container registries can be used for image, and whether or not the tool should trust the images.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-images(1), <a href="/docs/linux/man/5-containers-policy-json/">containers-policy.json</a>(5), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), <a href="/docs/linux/man/5-containers-transports/">containers-transports</a>(5), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>

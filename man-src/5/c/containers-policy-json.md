---
title: "containers-policy.json(5)"
name: "containers-policy-json"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-policy-json/"
description: "containers-policy.json – syntax for the signature verification policy file"
---

<p>Miloslav Trmač September 2016</p> <h2>NAME</h2>
<p>containers-policy.json - syntax for the signature verification policy file</p>
 <h2>DESCRIPTION</h2>
<p>Signature verification policy files are used to specify policy, e.g. trusted keys, applicable when deciding whether to accept an image, or individual signatures of that image, as valid.</p>

<p>By default, the policy is read from <b>$HOME/.config/containers/policy.json</b>, if it exists, otherwise from <b>/etc/containers/policy.json</b>; applications performing verification may allow using a different policy instead.</p>
 <h2>FORMAT</h2>
<p>The signature verification policy file, usually called <b>policy.json</b>, uses a JSON format. Unlike some other JSON files, its parsing is fairly strict: unrecognized, duplicated or otherwise invalid fields cause the entire file, and usually the entire operation, to be rejected.</p>

<p>The purpose of the policy file is to define a set of <i>policy requirements</i> for a container image, usually depending on its location (where it is being pulled from) or otherwise defined identity.</p>

<p>Policy requirements can be defined for:</p>
<dl> 
<dt>•</dt> 
<dd>An individual <i>scope</i> in a <i>transport</i>. The <i>transport</i> values are the same as the transport prefixes when pushing/pulling images (e.g. <b>docker:</b>, <b>atomic:</b>), and <i>scope</i> values are defined by each transport; see below for more details.  </dd>
</dl>
<p>Usually, a scope can be defined to match a single image, and various prefixes of <br/> such a most specific scope define namespaces of matching images.</p>
<ul> <li>A default policy for a single transport, expressed using an empty string as a scope</li> <li>A global default policy.  </li>
</ul>
<p>If multiple policy requirements match a given image, only the requirements from the most specific match apply, the more general policy requirements definitions are ignored.</p>

<p>This is expressed in JSON using the top-level syntax</p>

<pre>{
    &quot;default&quot;: [/* policy requirements: global default */]
    &quot;transports&quot;: {
        transport_name: {
            &quot;&quot;: [/* policy requirements: default for transport $transport_name */],
            scope_1: [/* policy requirements: default for $scope_1 in $transport_name */],
            scope_2: [/*…*/]
            /*…*/
        },
        transport_name_2: {/*…*/}
        /*…*/
    }
}
</pre>

<p>The global <b>default</b> set of policy requirements is mandatory; all of the other fields (<b>transports</b> itself, any specific transport, the transport-specific default, etc.) are optional.</p>
 <h2>Supported transports and their scopes</h2>
<p>See containers-transports(5) for general documentation about the transports and their reference syntax.</p>
 <h3><b>atomic:</b></h3>
<p>The deprecated <b>atomic:</b> transport refers to images in an Atomic Registry.</p>

<p>Supported scopes use the form <i>hostname</i>[<b>:</b><i>port</i>][<b>/</b><i>namespace</i>[<b>/</b><i>imagestream</i> [<b>:</b><i>tag</i>]]], i.e. either specifying a complete name of a tagged image, or prefix denoting a host/namespace/image stream, or a wildcarded expression starting with <b>*.</b> for matching all subdomains. For wildcarded subdomain matching, <b>*.example.com</b> is a valid case, but <b>example*.*.com</b> is not.</p>

<p><i>Note:</i> The <i>hostname</i> and <i>port</i> refer to the container registry host and port (the one used e.g. for <b>docker pull</b>), <i>not</i> to the OpenShift API host and port.</p>
 <h3><b>containers-storage:</b></h3>
<p>Supported scopes have the form <b>[</b><i>storage-specifier</i><b>]</b><i>image-scope</i>.</p>

<p><b>[</b><i>storage-specifier</i><b>]</b> is usually <b>[</b><i>graph-driver-name</i><b>@</b><i>graph-root</i><b>]</b>, e.g. <b>[overlay@/var/lib/containers/storage]</b>.</p>

<p><i>image-scope</i> matching the individual image is - a named Docker reference <i>in the fully expanded form</i>, either using a tag or digest. For example, <b>docker.io/library/busybox:latest</b> (<i>not</i> <b>busybox:latest</b>) - and/or (depending on which one the user’s input provides) <b>@</b><i>image-id</i></p>

<p>More general scopes are prefixes of individual-image scopes, and specify a less-precisely-specified image, or a repository (by omitting first the image ID, if any; then the digest, if any; and finally a tag, if any), a repository namespace, or a registry host (by only specifying the host name and possibly a port number).</p>

<p>Finally, two full-store specifiers matching all images in the store are valid scopes: - <b>[</b><i>graph-driver-name</i><b>@</b><i>graph-root</i><b>]</b> and - <b>[</b><i>graph-root</i><b>]</b></p>

<p>Note that some tools like Podman and Buildah hard-code overrides of the signature verification policy for “push” operations, allowing these operations regardless of configuration in <b>policy.json</b>.</p>
 <h3><b>dir:</b></h3>
<p>The <b>dir:</b> transport refers to images stored in local directories.</p>

<p>Supported scopes are paths of directories (either containing a single image or subdirectories possibly containing images).</p>

<p><i>Note:</i> - The paths must be absolute and contain no symlinks. Paths violating these requirements may be silently ignored. - The top-level scope <b>&quot;/&quot;</b> is forbidden; use the transport default scope <b>&quot;&quot;</b>, <br/> for consistency with other transports.</p>
 <h3><b>docker:</b></h3>
<p>The <b>docker:</b> transport refers to images in a registry implementing the &quot;Docker Registry HTTP API V2&quot;.</p>

<p>Scopes matching individual images are named Docker references <i>in the fully expanded form</i>, either using a tag or digest. For example, <b>docker.io/library/busybox:latest</b> (<i>not</i> <b>busybox:latest</b>).</p>

<p>More general scopes are prefixes of individual-image scopes, and specify a repository (by omitting the tag or digest), a repository namespace, or a registry host (by only specifying the host name and possibly a port number) or a wildcarded expression starting with <b>*.</b>, for matching all subdomains (not including a port number). For wildcarded subdomain matching, <b>*.example.com</b> is a valid case, but <b>example*.*.com</b> is not.</p>
 <h3><b>docker-archive:</b></h3>
<p>Only the default <b>&quot;&quot;</b> scope is supported.</p>
 <h3><b>docker-daemon:</b></h3>
<p>For references using the <i>algo:digest</i> format (referring to an image ID), only the default <b>&quot;&quot;</b> scope is used.</p>

<p>For images using a named reference, scopes matching individual images are <i>in the fully expanded form</i>, either using a tag or digest. For example, <b>docker.io/library/busybox:latest</b> (<i>not</i> <b>busybox:latest</b>).</p>

<p>More general named scopes are prefixes of individual-image scopes, and specify a repository (by omitting the tag or digest), a repository namespace, or a registry host (by only specifying the host name and possibly a port number) or a wildcarded expression starting with <b>*.</b>, for matching all subdomains (not including a port number). For wildcarded subdomain matching, <b>*.example.com</b> is a valid case, but <b>example*.*.com</b> is not.</p>
 <h3><b>oci:</b></h3>
<p>The <b>oci:</b> transport refers to images in directories compliant with &quot;Open Container Image Layout Specification&quot;.</p>

<p>Supported scopes are paths to directories (either containing an OCI layout, or subdirectories possibly containing OCI layout directories). The <i>reference</i> annotation value, if any, is not used.</p>

<p><i>Note:</i> - The paths must be absolute and contain no symlinks. Paths violating these requirements may be silently ignored. - The top-level scope <b>&quot;/&quot;</b> is forbidden; use the transport default scope <b>&quot;&quot;</b>, <br/> for consistency with other transports.</p>
 <h3><b>oci-archive:</b></h3>
<p>Supported scopes are paths to OCI archives, and their parent directories (either containing a single archive, or subdirectories possibly containing archives). The <i>reference</i> annotation value, if any, is not used.</p>

<p><i>Note:</i> - The paths must be absolute and contain no symlinks. Paths violating these requirements may be silently ignored. - The top-level scope <b>&quot;/&quot;</b> is forbidden; use the transport default scope <b>&quot;&quot;</b>, <br/> for consistency with other transports.</p>
 <h3><b>sif:</b></h3>
<p>Supported scopes are paths to Singularity images, and their parent directories (either containing images, or subdirectories possibly containing images).</p>

<p><i>Note:</i> - The paths must be absolute and contain no symlinks. Paths violating these requirements may be silently ignored. - The top-level scope <b>&quot;/&quot;</b> is forbidden; use the transport default scope <b>&quot;&quot;</b>, <br/> for consistency with other transports.</p>
 <h3><b>tarball:</b></h3>
<p>The <b>tarball:</b> transport is an implementation detail of some import workflows. Only the default <b>&quot;&quot;</b> scope is supported.</p>
 <h2>Policy Requirements</h2>
<p>Using the mechanisms above, a set of policy requirements is looked up. The policy requirements are represented as a JSON array of individual requirement objects. For an image to be accepted, <i>all</i> of the requirements must be satisfied simultaneously.</p>

<p>The policy requirements can also be used to decide whether an individual signature is accepted (= is signed by a recognized key of a known author); in that case some requirements may apply only to some signatures, but each signature must be accepted by <i>at least one</i> requirement object.</p>

<p>The following requirement objects are supported:</p>
 <h3><b>insecureAcceptAnything</b></h3>
<p>A simple requirement with the following syntax</p>

<pre>{&quot;type&quot;:&quot;insecureAcceptAnything&quot;}
</pre>

<p>This requirement accepts any image (but note that other requirements in the array still apply).</p>

<p>When deciding to accept an individual signature, this requirement does not have any effect; it does <i>not</i> cause the signature to be accepted, though.</p>

<p>This is useful primarily for policy scopes where no signature verification is required; because the array of policy requirements must not be empty, this requirement is used to represent the lack of requirements explicitly.</p>
 <h3><b>reject</b></h3>
<p>A simple requirement with the following syntax:</p>

<pre>{&quot;type&quot;:&quot;reject&quot;}
</pre>

<p>This requirement rejects every image, and every signature.</p>
 <h3><b>signedBy</b></h3>
<p>This requirement requires an image to be signed using “simple signing” with an expected identity, or accepts a signature if it is using an expected identity and key.</p>

<pre>{
    &quot;type&quot;:    &quot;signedBy&quot;,
    &quot;keyType&quot;: &quot;GPGKeys&quot;, /* The only currently supported value */
    &quot;keyPath&quot;: &quot;/path/to/local/keyring/file&quot;,
    &quot;keyPaths&quot;: [&quot;/path/to/local/keyring/file1&quot;,&quot;/path/to/local/keyring/file2&quot;…],
    &quot;keyData&quot;: &quot;base64-encoded-keyring-data&quot;,
    &quot;signedIdentity&quot;: identity_requirement
}
</pre>

<p>Exactly one of <b>keyPath</b>, <b>keyPaths</b> and <b>keyData</b> must be present, containing a GPG keyring of one or more public keys. Only signatures made by these keys are accepted.</p>

<p>The <b>signedIdentity</b> field, a JSON object, specifies what image identity the signature claims about the image. One of the following alternatives are supported:</p>
<ul> <li>The identity in the signature must exactly match the image identity. Note that with this, referencing an image by digest (with a signature claiming a <i>repository</i><b>:</b><i>tag</i> identity) will fail.  <pre>  {&quot;type&quot;:&quot;matchExact&quot;}
    </pre>  </li> <li>If the image identity carries a tag, the identity in the signature must exactly match; if the image identity uses a digest reference, the identity in the signature must be in the same repository as the image identity (using any tag).  </li>
</ul>
<p>(Note that with images identified using digest references, the digest from the reference is validated even before signature verification starts.)</p>

<pre>  {&quot;type&quot;:&quot;matchRepoDigestOrExact&quot;}
</pre>

<ul> <li>The identity in the signature must be in the same repository as the image identity. This is useful e.g. to pull an image using the <b>:latest</b> tag when the image is signed with a tag specifying an exact image version.  <pre>  {&quot;type&quot;:&quot;matchRepository&quot;}
    </pre>  </li> <li>The identity in the signature must exactly match a specified identity. This is useful e.g. when locally mirroring images signed using their public identity.  <pre>  {
      &quot;type&quot;: &quot;exactReference&quot;,
      &quot;dockerReference&quot;: docker_reference_value
  }
    </pre>  </li> <li>The identity in the signature must be in the same repository as a specified identity. This combines the properties of <b>matchRepository</b> and <b>exactReference</b>.  <pre>  {
      &quot;type&quot;: &quot;exactRepository&quot;,
      &quot;dockerRepository&quot;: docker_repository_value
  }
    </pre>  </li> <li>Prefix remapping:  </li>
</ul>
<p>If the image identity matches the specified prefix, that prefix is replaced by the specified “signed prefix” <br/> (otherwise it is used as unchanged and no remapping takes place); <br/> matching then follows the <b>matchRepoDigestOrExact</b> semantics documented above <br/> (i.e. if the image identity carries a tag, the identity in the signature must exactly match, <br/> if it uses a digest reference, the repository must match).</p>

<p>The <b>prefix</b> and <b>signedPrefix</b> values can be either host[:port] values <br/> (matching exactly the same host[:port], string), <br/> repository namespaces, or repositories (i.e. they must not contain tags/digests), <br/> and match as prefixes <i>of the fully expanded form</i>. <br/> For example, <b>docker.io/library/busybox</b> (<i>not</i> <b>busybox</b>) to specify that single repository, <br/> or <b>docker.io/library</b> (not an empty string) to specify the parent namespace of <b>docker.io/library/busybox</b>==<b>busybox</b>).</p>

<p>The <b>prefix</b> value is usually the same as the scope containing the parent <b>signedBy</b> requirement.</p>

<pre>  {
      &quot;type&quot;: &quot;remapIdentity&quot;,
      &quot;prefix&quot;: prefix,
      &quot;signedPrefix&quot;: prefix,
  }
</pre>

<p>If the <b>signedIdentity</b> field is missing, it is treated as <b>matchRepoDigestOrExact</b>.</p>

<p><i>Note</i>: <b>matchExact</b>, <b>matchRepoDigestOrExact</b> and <b>matchRepository</b> can be only used if a Docker-like image identity is provided by the transport. In particular, the <b>dir:</b> and <b>oci:</b> transports can be only used with <b>exactReference</b> or <b>exactRepository</b>.</p>
 <h3><b>sigstoreSigned</b></h3>
<p>This requirement requires an image to be signed using a sigstore signature with an expected identity and key.</p>

<pre>{
    &quot;type&quot;:    &quot;sigstoreSigned&quot;,
    &quot;keyPath&quot;: &quot;/path/to/local/public/key/file&quot;,
    &quot;keyPaths&quot;: [&quot;/path/to/first/public/key/one&quot;, &quot;/path/to/first/public/key/two&quot;],
    &quot;keyData&quot;: &quot;base64-encoded-public-key-data&quot;,
    &quot;keyDatas&quot;: [&quot;base64-encoded-public-key-one-data&quot;, &quot;base64-encoded-public-key-two-data&quot;]
    &quot;fulcio&quot;: {
        &quot;caPath&quot;: &quot;/path/to/local/CA/file&quot;,
        &quot;caData&quot;: &quot;base64-encoded-CA-data&quot;,
        &quot;oidcIssuer&quot;: &quot;https://expected.OIDC.issuer/&quot;,
        &quot;subjectEmail&quot;, &quot;expected-signing-user@example.com&quot;,
    },
    &quot;pki&quot;: {
        &quot;caRootsPath&quot;: &quot;/path/to/local/CARoots/file&quot;,
        &quot;caRootsData&quot;: &quot;base64-encoded-CARoots-data&quot;,
        &quot;caIntermediatesPath&quot;: &quot;/path/to/local/CAIntermediates/file&quot;,
        &quot;caIntermediatesData&quot;: &quot;base64-encoded-CAIntermediates-data&quot;,
        &quot;subjectHostname&quot;: &quot;expected-signing-hostname.example.com&quot;,
        &quot;subjectEmail&quot;: &quot;expected-signing-user@example.com&quot;
    },
    &quot;rekorPublicKeyPath&quot;: &quot;/path/to/local/public/key/file&quot;,
    &quot;rekorPublicKeyPaths&quot;: [&quot;/path/to/local/public/key/one&quot;,&quot;/path/to/local/public/key/two&quot;],
    &quot;rekorPublicKeyData&quot;: &quot;base64-encoded-public-key-data&quot;,
    &quot;rekorPublicKeyDatas&quot;: [&quot;base64-encoded-public-key-one-data&quot;,&quot;base64-encoded-public-key-two-data&quot;],
    &quot;signedIdentity&quot;: identity_requirement
}
</pre>

<p>Exactly one of <b>keyPath</b>, <b>keyPaths</b>, <b>keyData</b>, <b>keyDatas</b>, <b>fulcio</b> and <b>pki</b> must be present.</p>

<p>If <b>keyPath</b> or <b>keyData</b> is present, it contains a sigstore public key. Only signatures made by this key are accepted.</p>

<p>If <b>keyPaths</b> or <b>keyDatas</b> is present, it contains sigstore public keys. Only signatures made by any key in the list are accepted.</p>

<p>If <b>fulcio</b> is present, the signature must be based on a Fulcio-issued certificate. One of <b>caPath</b> and <b>caData</b> must be specified, containing the public key of the Fulcio instance. Both <b>oidcIssuer</b> and <b>subjectEmail</b> are mandatory, exactly specifying the expected identity provider, and the identity of the user obtaining the Fulcio certificate.</p>

<p>If <b>pki</b> is present, the signature must be based on a non-Fulcio X.509 certificate. One of <b>caRootsPath</b> and <b>caRootsData</b> must be specified, containing certificates of the CAs. Only one of <b>caIntermediatesPath</b> and <b>caIntermediatesData</b> can be present, containing certificates of the intermediate CAs. One of <b>subjectEmail</b> and <b>subjectHostname</b> must be specified, exactly specifying the expected identity to which the certificate was issued.</p>

<p>At most one of <b>rekorPublicKeyPath</b>, <b>rekorPublicKeyPaths</b>, <b>rekorPublicKeyData</b> and <b>rekorPublicKeyDatas</b> can be present; it is mandatory if <b>fulcio</b> is specified. If a Rekor public key is specified, the signature must have been uploaded to a Rekor server and the signature must contain an (offline-verifiable) “signed entry timestamp” proving the existence of the Rekor log record, signed by one of the provided public keys.</p>

<p>The <b>signedIdentity</b> field has the same semantics as in the <b>signedBy</b> requirement described above. Note that <b>cosign</b>-created signatures only contain a repository, so only <b>matchRepository</b> and <b>exactRepository</b> can be used to accept them (and that does not protect against substitution of a signed image with an unexpected tag).</p>

<p>To use this with images hosted on image registries, the <b>use-sigstore-attachments</b> option needs to be enabled for the relevant registry or repository in the client's containers-registries.d(5).</p>
 <h2>Examples</h2>
<p>It is <i>strongly</i> recommended to set the <b>default</b> policy to <b>reject</b>, and then selectively allow individual transports and scopes as desired.</p>
 <h3>A reasonably locked-down system</h3>
<p>(Note that the <b>/*</b>…<b>*/</b> comments are not valid in JSON, and must not be used in real policies.)</p>

<pre>{
    &quot;default&quot;: [{&quot;type&quot;: &quot;reject&quot;}], /* Reject anything not explicitly allowed */
    &quot;transports&quot;: {
        &quot;docker&quot;: {
            /* Allow installing images from a specific repository namespace, without cryptographic verification.
               This namespace includes images like openshift/hello-openshift and openshift/origin. */
            &quot;docker.io/openshift&quot;: [{&quot;type&quot;: &quot;insecureAcceptAnything&quot;}],
            /* Similarly, allow installing the “official” busybox images.  Note how the fully expanded
               form, with the explicit /library/, must be used. */
            &quot;docker.io/library/busybox&quot;: [{&quot;type&quot;: &quot;insecureAcceptAnything&quot;}],
            /* Allow installing images from all subdomains */
            &quot;*.temporary-project.example.com&quot;: [{&quot;type&quot;: &quot;insecureAcceptAnything&quot;}],
            /* A sigstore-signed repository */
            &quot;hostname:5000/myns/sigstore-signed-with-full-references&quot;: [
                {
                    &quot;type&quot;: &quot;sigstoreSigned&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/sigstore-pubkey.pub&quot;
                }
            ],
            /* A sigstore-signed repository using the community Fulcio+Rekor servers.
               The community servers’ public keys can be obtained from
               https://github.com/sigstore/sigstore/tree/main/pkg/tuf/repository/targets .  */
            &quot;hostname:5000/myns/sigstore-signed-fulcio-rekor&quot;: [
                {
                    &quot;type&quot;: &quot;sigstoreSigned&quot;,
                    &quot;fulcio&quot;: {
                        &quot;caPath&quot;: &quot;/path/to/fulcio_v1.crt.pem&quot;,
                        &quot;oidcIssuer&quot;: &quot;https://github.com/login/oauth&quot;,
                        &quot;subjectEmail&quot;: &quot;test-user@example.com&quot;
                    },
                    &quot;rekorPublicKeyPath&quot;: &quot;/path/to/rekor.pub&quot;,
                }
            ],
            /* A Sigstore-signed repository using a certificate generated by a custom public-key infrastructure.*/
            &quot;hostname:5000/myns/sigstore-signed-byopki&quot;: [
                {
                    &quot;type&quot;: &quot;sigstoreSigned&quot;,
                    &quot;pki&quot;: {
                        &quot;caRootsPath&quot;: &quot;/path/to/pki_root_crts.pem&quot;,
                        &quot;caIntermediatesPath&quot;: &quot;/path/to/pki_intermediate_crts.pem&quot;,
                        &quot;subjectHostname&quot;: &quot;test-user.example.com&quot;
                        &quot;subjectEmail&quot;: &quot;test-user@example.com&quot;
                    }
                }
            ],
            /* A sigstore-signed repository, accepts signatures by /usr/bin/cosign */
            &quot;hostname:5000/myns/sigstore-signed-allows-malicious-tag-substitution&quot;: [
                {
                    &quot;type&quot;: &quot;sigstoreSigned&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/sigstore-pubkey.pub&quot;,
                    &quot;signedIdentity&quot;: {&quot;type&quot;: &quot;matchRepository&quot;}
                }
            ],
            /* A sigstore-signed repository using the community Fulcio+Rekor servers,
               accepts signatures by /usr/bin/cosign.
               The community servers’ public keys can be obtained from
               https://github.com/sigstore/sigstore/tree/main/pkg/tuf/repository/targets .  */
            &quot;hostname:5000/myns/sigstore-signed-fulcio-rekor- allows-malicious-tag-substitution&quot;: [
                {
                    &quot;type&quot;: &quot;sigstoreSigned&quot;,
                    &quot;fulcio&quot;: {
                        &quot;caPath&quot;: &quot;/path/to/fulcio_v1.crt.pem&quot;,
                        &quot;oidcIssuer&quot;: &quot;https://github.com/login/oauth&quot;,
                        &quot;subjectEmail&quot;: &quot;test-user@example.com&quot;
                    },
                    &quot;rekorPublicKeyPath&quot;: &quot;/path/to/rekor.pub&quot;,
                    &quot;signedIdentity&quot;: { &quot;type&quot;: &quot;matchRepository&quot; }
                }
            ]
              /* Other docker: images use the global default policy and are rejected */
        },
        &quot;dir&quot;: {
            &quot;&quot;: [{&quot;type&quot;: &quot;insecureAcceptAnything&quot;}] /* Allow any images originating in local directories */
        },
        &quot;atomic&quot;: {
            /* The common case: using a known key for a repository or set of repositories */
            &quot;hostname:5000/myns/official&quot;: [
                {
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/official-pubkey.gpg&quot;
                }
            ],
            /* A more complex example, for a repository which contains a mirror of a third-party product,
               which must be signed-off by local IT */
            &quot;hostname:5000/vendor/product&quot;: [
                { /* Require the image to be signed by the original vendor, using the vendor's repository location. */
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/vendor-pubkey.gpg&quot;,
                    &quot;signedIdentity&quot;: {
                        &quot;type&quot;: &quot;exactRepository&quot;,
                        &quot;dockerRepository&quot;: &quot;vendor-hostname/product/repository&quot;
                    }
                },
                { /* Require the image to _also_ be signed by a local reviewer. */
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/reviewer-pubkey.gpg&quot;
                }
            ],
            /* A way to mirror many repositories from a single vendor */
            &quot;private-mirror:5000/vendor-mirror&quot;: [
                { /* Require the image to be signed by the original vendor, using the vendor's repository location.
                     For example, private-mirror:5000/vendor-mirror/productA/image1:latest needs to be signed as
                     vendor.example/productA/image1:latest . */
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/path/to/vendor-pubkey.gpg&quot;,
                    &quot;signedIdentity&quot;: {
                        &quot;type&quot;: &quot;remapIdentity&quot;,
                        &quot;prefix&quot;: &quot;private-mirror:5000/vendor-mirror&quot;,
                        &quot;signedPrefix&quot;: &quot;vendor.example.com&quot;
                    }
                }
            ]
        }
    }
}
</pre>
 <h3>Completely disable security, allow all images, do not trust any signatures</h3>
<pre>{
    &quot;default&quot;: [{&quot;type&quot;: &quot;insecureAcceptAnything&quot;}]
}
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-atomic/">atomic</a>(1)</p>
 <h2>HISTORY</h2>
<p>August 2018, Rename to containers-policy.json(5) by Valentin Rothberg vrothberg@suse.com ⟨mailto:vrothberg@suse.com⟩</p>

<p>September 2016, Originally compiled by Miloslav Trmač mitr@redhat.com ⟨mailto:mitr@redhat.com⟩</p>

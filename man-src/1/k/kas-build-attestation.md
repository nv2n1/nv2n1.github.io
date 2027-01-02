---
title: "kas-build-attestation(1)"
name: "kas-build-attestation"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-build-attestation/"
description: "kas-build-attestation – working with SLSA / in-toto attestations"
---

<p>kas-build-attestation – working with SLSA / in-toto attestations</p> <h2>BUILD ATTESTATION</h2>
<p>kas supports the generation of SLSA / in-toto build attestation data. Currently, support for the following attestation formats is implemented:</p> <dl> 
<dt>•</dt> 
<dd>provenance v1 &lt;https://slsa.dev/spec/v1.0/provenance&gt;</dd>
</dl><h3>Provenance</h3>
<p>The provenance data provides information about the build. This includes data about the build environment, as well as all primary (first-level) dependencies. The attestation will be stored in <b>attestation/kas-build.provenance.json</b></p>
<p>The following modes are supported: <b>mode=min</b>, <b>mode=max</b>, whereby the mode controls the amount of information that is included in the attestation. The CLI options hereby loosely follow the <b>docker buildx</b> provenance options, which are described in detail in Provenance attestations &lt;https://docs.docker.com/build/attestations/slsa-provenance/&gt;. For compatibility with the <b>docker buildx</b> CLI options, we also support <b>--provenance true</b>, which is equivalent to <b>--provenance mode=min</b>.</p>
<p>In min mode, the provenance attestation will contain information about:</p> <ul> <li>Build timestamps</li> <li>Build materials (project-config files)</li> <li>Source repositories and revisions</li> <li>Build platform</li>
</ul><p>In max mode, it will also contain the build environment, i.e. all environment variables of the <b>env</b> section along with their values.</p>
<p><b>Warning:</b></p> <p>In max mode, the provenance attestation captures all environment variables specified in the <b>env</b> section. Make sure to not expose any secrets.</p><p>For example, to build the configuration described in the file <b>kas-project.yml</b> and emit provenance attestations, you could run:</p> 
<pre>kas build --provenance mode=max kas-project.yml
</pre>
<h3>Working with sigstore cosign</h3>
<p>The cosign tool &lt;https://github.com/sigstore/cosign&gt; from the sigstore project &lt;https://www.sigstore.dev/&gt; (documentation &lt;https://docs.sigstore.dev/&gt;) has native support for in-toto build predicates. However, it currently can only operate directly on the predicate but not on the enclosing attestation (cosign 2.2.4). By that, the predicate first needs to be extracted (provenance in this example):</p> 
<pre>cat build/attestation/kas-build.provenance.json | jq '.predicate' &gt; provenance.json
</pre>
<h3>Attestation Signing</h3>
<p><b>Warning:</b></p> <p>The following command operates on the public append-only transparency log. Make sure to understand the implications before executing.</p><p>The following example shows how to create a signed build attestation from a provenance predicate and a local artifact, using the OIDC keyless signing workflow:</p> 
<pre>cosign attest-blob \
    --type=slsaprovenance1 \
    --predicate=provenance.json \
    --output-signature=kas-build.dsse.json \
    --output-certificate=cert.pem \
    &lt;image&gt;.wic
</pre>
<p><b>Note:</b></p> <p>Currently the attestation can only be created for a single artifact file.</p><p>For later verification, both the signed attestation (<b>kas-build.dsse.json</b>), as well as the certificate (<b>cert.pem</b>) are needed. Make sure to ship them along with the artifact.</p> <h3>Attestation Verification</h3>
<p>The previously signed blob can be verified again:</p> 
<pre>cosign verify-blob-attestation \
    --certificate=cert.pem \
    --signature=kas-build.dsse.json \
    --certificate-identity=&quot;&lt;redacted&gt;&quot; \
    --certificate-oidc-issuer=&quot;&lt;oidc issuer&gt;&quot; \
    --type=slsaprovenance1 \
    &lt;image&gt;.wic
</pre>
<h3>Attestation Restoration</h3>
<p>The dsse record (<b>kas-build.dsse.json</b>) contains the original attestation data as base64 encoded string. To restore the attestation, run:</p> 
<pre>cat kas-build.dsse.json | jq -r '.payload' | base64 -d | jq
</pre>
<h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>

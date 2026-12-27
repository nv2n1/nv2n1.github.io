---
title: "containers-sigstore-signing-params.yaml(5)"
name: "containers-sigstore-signing-params-yaml"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containers-sigstore-signing-params-yaml/"
description: "containers-sigstore-signing-params.yaml – syntax for the sigstore signing parameter file"
---

<p>Miloslav Trmač January 2023</p> <h2>NAME</h2>
<p>containers-sigstore-signing-params.yaml - syntax for the sigstore signing parameter file</p>

 <h2>DESCRIPTION</h2>
<p>Sigstore signing parameter files are used to store options that may be required to create sigstore signatures. There is no default location for these files; they are user-managed, and used as inputs to a container image signing operation, e.g. <b>skopeo copy --sign-by-sigstore=</b><i>param-file</i><b>.yaml</b> or <b>podman push --sign-by-sigstore=</b><i>param-file</i><b>.yaml</b> .</p>
 <h2>FORMAT</h2>
<p>Sigstore signing parameter files use YAML.</p>

<p>Many parameters are optional, but the file must specify enough to create a signature; in particular either a private key, or Fulcio.</p>
 <h3>Signing with Private Keys</h3>
<dl> 
<dt>•</dt> 
<dd><b>privateKeyFile:</b> <i>path</i>  </dd>
</dl>
<p>Create a signature using a private key at <i>path</i>. <br/> Existence of this field triggers the use of a private key.</p>
<dl> 
<dt>•</dt> 
<dd><b>privateKeyPassphraseFile:</b> <i>passphrasePath</i>  </dd>
</dl>
<p>Read the passphrase required to use <b>privateKeyFile</b> from <i>passphrasePath</i>. <br/> Optional: if this is not set, the user must provide the passphrase interactively.</p>
 <h3>Signing with Fulcio-generated Certificates</h3>
<p>Instead of a static private key, the signing process generates a short-lived key pair and requests a Fulcio server to issue a certificate for that key pair, based on the user authenticating to an OpenID Connect provider.</p>

<p>To specify Fulcio, include a <b>fulcio</b> sub-object with one or more of the following keys. In addition, a Rekor server must be specified as well.</p>
<dl> 
<dt>•</dt> 
<dd><b>fulcioURL:</b> <i>URL</i>  </dd>
</dl>
<p>Required. URL of the Fulcio server to use.</p>
<dl> 
<dt>•</dt> 
<dd><b>oidcMode:</b> <b>interactive</b> | <b>deviceGrant</b> | <b>staticToken</b>  </dd>
</dl>
<p>Required. Specifies how to obtain the necessary OpenID Connect credential.</p>

<p><b>interactive</b> opens a web browser on the same machine, or if that is not possible, <br/> asks the user to open a browser manually and to type in the provided code. <br/> It requires the user to be able to directly interact with the signing process.</p>

<p><b>deviceGrant</b> uses a device authorization grant flow (RFC 8628). <br/> It requires the user to be able to read text printed by the signing process, and to act on it reasonably promptly.</p>

<p><b>staticToken</b> provides a pre-existing OpenID Connect “ID token”, which must have been obtained separately.</p>
<dl> 
<dt>•</dt> 
<dd><b>oidcIssuerURL:</b> <i>URL</i>  </dd>
</dl>
<p>Required for <b>oidcMode:</b> <b>interactive</b> or <b>deviceGrant</b>. URL of an OpenID Connect issuer server to authenticate with.</p>
<dl> 
<dt>•</dt> 
<dd><b>oidcClientID:</b> <i>client ID</i>  </dd>
</dl>
<p>Used for <b>oidcMode:</b> <b>interactive</b> or <b>deviceGrant</b> to identify the client when contacting the issuer. <br/> Optional but likely to be necessary in those cases.</p>
<dl> 
<dt>•</dt> 
<dd><b>oidcClientSecret:</b> <i>client secret</i>  </dd>
</dl>
<p>Used for <b>oidcMode:</b> <b>interactive</b> or <b>deviceGrant</b> to authenticate the client when contacting the issuer. <br/> Optional.</p>
<dl> 
<dt>•</dt> 
<dd><b>oidcIDToken:</b> <i>token</i>  </dd>
</dl>
<p>Required for <b>oidcMode: staticToken</b>. <br/> An OpenID Connect ID token that identifies the user (and authorizes certificate issuance).</p>
 <h3>Recording the Signature to a Rekor Transparency Server</h3>
<p>This can be combined with either a private key or Fulcio. It is, practically speaking, required for Fulcio; it is optional when a static private key is used, but necessary for interoperability with the default configuration of <b>cosign</b>.</p>
<dl> 
<dt>•</dt> 
<dd><b>rekorURL</b>: <i>URL</i>  </dd>
</dl>
<p>URL of the Rekor server to use.</p>

 <h2>EXAMPLES</h2> <h3>Sign Using a Pre-existing Private Key</h3>
<p>Uses the ”community infrastructure” Rekor server.</p>

<pre>privateKeyFile: &quot;/home/user/sigstore/private-key.key&quot;
privateKeyPassphraseFile: &quot;/mnt/user/sigstore-private-key&quot;
rekorURL: &quot;https://rekor.sigstore.dev&quot;
</pre>
 <h3>Sign Using a Fulcio-Issued Certificate</h3>
<p>Uses the ”community infrastructure” Fulcio and Rekor server, and the Dex OIDC issuer which delegates to other major issuers like Google and GitHub.</p>

<p>Other configurations will very likely need to also provide an OIDC client secret.</p>

<pre>fulcio:
  fulcioURL: &quot;https://fulcio.sigstore.dev&quot;
  oidcMode: &quot;interactive&quot;
  oidcIssuerURL: &quot;https://oauth2.sigstore.dev/auth&quot;
  oidcClientID: &quot;sigstore&quot;
rekorURL: &quot;https://rekor.sigstore.dev&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), podman(1)</p>

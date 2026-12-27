---
title: "podman-image-trust(1)"
name: "podman-image-trust"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-trust/"
description: "podman-image-trust – Manage container registry image trust policy"
---

<p>podman-image-trust – Manage container registry image trust policy</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image trust set|show [options] registry[/repository]</code></pre><h2>DESCRIPTION</h2>
<p>Manages which registries to trust as a source of container images based on its location. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<p>The location is determined by the transport and the registry host of the image. Using this container image <b>docker://docker.io/library/busybox</b> as an example, <b>docker</b> is the transport and <b>docker.io</b> is the registry host.</p>

<p>Trust is defined in <b>/etc/containers/policy.json</b> and is enforced when a user attempts to pull a remote image from a registry. The trust policy in policy.json describes a registry scope (registry and/or repository) for the trust. This trust can use public keys for signed images.</p>

<p>The scope of the trust is evaluated from most specific to the least specific. In other words, a policy may be:</p>
<ul> <li>Defined to an entire registry.</li> <li>Defined to a particular repository in that registry.</li> <li>Defined to a specific signed image inside of the registry.  </li>
</ul>
<p>The following list are examples of valid scope values used in policy.json from most specific to the least specific:</p>

<p>docker.io/library/busybox:notlatest</p>

<p>docker.io/library/busybox</p>

<p>docker.io/library</p>

<p>docker.io</p>

<p>If no configuration is found for any of these scopes, the default value (specified by using &quot;default&quot; instead of REGISTRY[/REPOSITORY]) is used.</p>

<p>Trust <b>type</b> provides a way to:</p>

<p>Allowlist (&quot;accept&quot;) or Denylist (&quot;reject&quot;) registries or Require a simple signing signature (“signedBy”), Require a sigstore signature (&quot;sigstoreSigned&quot;).</p>

<p>Trust may be updated using the command <b>podman image trust set</b> for an existing trust scope.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement.</p>
 <h3>set OPTIONS</h3> <h3><b>--pubkeysfile</b>, <b>-f</b>=<i>KEY1</i></h3>
<p>A path to an exported public key on the local system. Key paths <br/> are referenced in policy.json. Any path to a file may be used but locating the file in <b>/etc/pki/containers</b> is recommended. Options may be used multiple times to <br/> require an image be signed by multiple keys. The <b>--pubkeysfile</b> option is required for the <b>signedBy</b> and <b>sigstoreSigned</b> types.</p>
 <h3><b>--type</b>, <b>-t</b>=<i>value</i></h3>
<p>The trust type for this policy entry. <br/> Accepted values: <br/> <b>signedBy</b> (default): Require simple signing signatures with corresponding list of <br/> public keys <br/> <b>sigstoreSigned</b>: Require sigstore signatures with corresponding list of <br/> public keys <br/> <b>accept</b>: do not require any signatures for this <br/> registry scope <br/> <b>reject</b>: do not accept images for this registry scope</p>
 <h3>show OPTIONS</h3> <h3><b>--json</b>, <b>-j</b></h3>
<p>Output trust as JSON for machine parsing</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--raw</b></h3>
<p>Output trust policy file as raw JSON</p>
 <h2>EXAMPLES</h2>
<p>Accept all unsigned images from a registry:</p>

<pre>sudo podman image trust set --type accept docker.io
</pre>

<p>Modify default trust policy:</p>

<pre>sudo podman image trust set -t reject default
</pre>

<p>Display system trust policy:</p>

<pre>podman image trust show
TRANSPORT      NAME                        TYPE        ID                   STORE
all            default                     reject
repository     docker.io/library           accept
repository     registry.access.redhat.com  signed      security@redhat.com  https://access.redhat.com/webassets/docker/content/sigstore
repository     registry.redhat.io          signed      security@redhat.com  https://registry.redhat.io/containers/sigstore
repository     docker.io                   reject
docker-daemon                              accept
</pre>

<p>Display trust policy file:</p>

<pre>podman image trust show --raw
{
    &quot;default&quot;: [
        {
            &quot;type&quot;: &quot;reject&quot;
        }
    ],
    &quot;transports&quot;: {
        &quot;docker&quot;: {
            &quot;docker.io&quot;: [
                {
                    &quot;type&quot;: &quot;reject&quot;
                }
            ],
            &quot;docker.io/library&quot;: [
                {
                    &quot;type&quot;: &quot;insecureAcceptAnything&quot;
                }
            ],
            &quot;registry.access.redhat.com&quot;: [
                {
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release&quot;
                }
            ],
            &quot;registry.redhat.io&quot;: [
                {
                    &quot;type&quot;: &quot;signedBy&quot;,
                    &quot;keyType&quot;: &quot;GPGKeys&quot;,
                    &quot;keyPath&quot;: &quot;/etc/pki/rpm-gpg/RPM-GPG-KEY-redhat-release&quot;
                }
            ]
        },
        &quot;docker-daemon&quot;: {
            &quot;&quot;: [
                {
                    &quot;type&quot;: &quot;insecureAcceptAnything&quot;
                }
            ]
        }
    }
}
</pre>

<p>Display trust as JSON:</p>

<pre>podman image trust show --json
[
  {
    &quot;transport&quot;: &quot;all&quot;,
    &quot;name&quot;: &quot;* (default)&quot;,
    &quot;repo_name&quot;: &quot;default&quot;,
    &quot;type&quot;: &quot;reject&quot;
  },
  {
    &quot;transport&quot;: &quot;repository&quot;,
    &quot;name&quot;: &quot;docker.io&quot;,
    &quot;repo_name&quot;: &quot;docker.io&quot;,
    &quot;type&quot;: &quot;reject&quot;
  },
  {
    &quot;transport&quot;: &quot;repository&quot;,
    &quot;name&quot;: &quot;docker.io/library&quot;,
    &quot;repo_name&quot;: &quot;docker.io/library&quot;,
    &quot;type&quot;: &quot;accept&quot;
  },
  {
    &quot;transport&quot;: &quot;repository&quot;,
    &quot;name&quot;: &quot;registry.access.redhat.com&quot;,
    &quot;repo_name&quot;: &quot;registry.access.redhat.com&quot;,
    &quot;sigstore&quot;: &quot;https://access.redhat.com/webassets/docker/content/sigstore&quot;,
    &quot;type&quot;: &quot;signed&quot;,
    &quot;gpg_id&quot;: &quot;security@redhat.com&quot;
  },
  {
    &quot;transport&quot;: &quot;repository&quot;,
    &quot;name&quot;: &quot;registry.redhat.io&quot;,
    &quot;repo_name&quot;: &quot;registry.redhat.io&quot;,
    &quot;sigstore&quot;: &quot;https://registry.redhat.io/containers/sigstore&quot;,
    &quot;type&quot;: &quot;signed&quot;,
    &quot;gpg_id&quot;: &quot;security@redhat.com&quot;
  },
  {
    &quot;transport&quot;: &quot;docker-daemon&quot;,
    &quot;type&quot;: &quot;accept&quot;
  }
]
</pre>
 <h2>SEE ALSO</h2>
<p><b>containers-policy.json(5)</b></p>
 <h2>HISTORY</h2>
<p>January 2019, updated by Tom Sweeney (tsweeney at redhat dot com) December 2018, originally compiled by Qi Wang (qiwan at redhat dot com)</p>

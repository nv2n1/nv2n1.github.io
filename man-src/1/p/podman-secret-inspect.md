---
title: "podman-secret-inspect(1)"
name: "podman-secret-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-secret-inspect/"
description: "podman-secret-inspect – Display detailed information on one or more secrets"
---

<p>podman-secret-inspect – Display detailed information on one or more secrets</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman secret inspect [options] secret [...]</code></pre><h2>DESCRIPTION</h2>
<p>Inspects the specified secret.</p>

<p>By default, this renders all results in a JSON array. If a format is specified, the given template is executed for each result. Secrets can be queried individually by providing their full name or a unique partial name.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Format secret output using Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.CreatedAt ...</td> <td>When secret was created (relative timestamp, human-readable)</td> </tr> <tr> <td>.ID</td> <td>ID of secret</td> </tr> <tr> <td>.SecretData</td> <td>Secret Data (Displayed only with --showsecret option)		</td> </tr> <tr> <td>.Spec ...</td> <td>Details of secret</td> </tr> <tr> <td>.Spec.Driver ...</td> <td>Driver info</td> </tr> <tr> <td>.Spec.Driver.Name</td> <td>Driver name (string)</td> </tr> <tr> <td>.Spec.Driver.Options ...</td> <td>Driver options (map of driver-specific options)</td> </tr> <tr> <td>.Spec.Labels ...</td> <td>Labels for this secret</td> </tr> <tr> <td>.Spec.Name</td> <td>Name of secret</td> </tr> <tr> <td>.UpdatedAt ...</td> <td>When secret was last updated (relative timestamp, human-readable)</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--pretty</b></h3>
<p>Print inspect output in human-readable format. Ignores fields from <b>--format</b>.</p>
 <h3><b>--showsecret</b></h3>
<p>Display secret data</p>
 <h2>EXAMPLES</h2>
<p>Inspect the secret mysecret.</p>

<pre>$ podman secret inspect mysecret
</pre>

<p>Inspect the secret mysecret and print it in a human readable format instead of JSON, with the default fields.</p>

<pre>$ podman secret inspect --pretty mysecret
</pre>

<p>Inspect the secret mysecret and display the Name and Labels field.</p>

<pre>$ podman secret inspect --format &quot;{{.Spec.Name}} {{.Spec.Labels}}&quot; mysecret
</pre>

<p>Inspect the secret mysecret and display the Name and SecretData fields. Note this will display the secret data to the screen.</p>

<pre>$ podman secret inspect --showsecret --format &quot;{{.Spec.Name}} {{.SecretData}}&quot; mysecret
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-secret(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>

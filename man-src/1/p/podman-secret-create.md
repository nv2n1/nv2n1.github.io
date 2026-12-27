---
title: "podman-secret-create(1)"
name: "podman-secret-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-secret-create/"
description: "podman-secret-create – Create a new secret"
---

<p>podman-secret-create – Create a new secret</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman secret create [options] name file|-</code></pre><h2>DESCRIPTION</h2>
<p>Creates a secret using standard input or from a file for the secret content.</p>

<p>Create accepts a path to a file, or <b>-</b>, which tells podman to read the secret from stdin</p>

<p>A secret is a blob of sensitive data which a container needs at runtime but is not stored in the image or in source control, such as usernames and passwords, TLS certificates and keys, SSH keys or other important generic strings or binary content (up to 512 kB in size).</p>

<p>Secrets are not committed to an image with <b>podman commit</b>, and do not get committed in the archive created by a <b>podman export</b> command.</p>

<p>Secrets can also be used to store passwords for <b>podman login</b> to authenticate against container registries.</p>
 <h2>OPTIONS</h2> <h3><b>--driver</b>, <b>-d</b>=<i>driver</i></h3>
<p>Specify the secret driver (default <b>file</b>).</p>
 <h3><b>--driver-opts</b>=<i>key1=val1,key2=val2</i></h3>
<p>Specify driver specific options.</p>
 <h3><b>--env</b>=<i>false</i></h3>
<p>Read secret data from environment variable.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--ignore</b>=<i>false</i></h3>
<p>If a secret with the same name already exists, do not return an error and return the existing secret's ID instead of creating a new one. Cannot be used with <b>--replace</b>. The default is <b>false</b>.</p>
 <h3><b>--label</b>, <b>-l</b>=<i>key=val1,key2=val2</i></h3>
<p>Add label to secret. These labels can be viewed in podman secrete inspect or ls.</p>
 <h3><b>--replace</b>=<i>false</i></h3>
<p>If existing secret with the same name already exists, update the secret. The <b>--replace</b> option does not change secrets within existing containers, only newly created containers. Cannot be used with <b>--ignore</b>. <br/> The default is <b>false</b>.</p>
 <h2>SECRET DRIVERS</h2> <h3>file</h3>
<p>Secret resides in a read-protected file.</p>
 <h3>pass</h3>
<p>Secret resides in a GPG-encrypted file.</p>
 <h3>shell</h3>
<p>Secret is managed by custom scripts. An environment variable <b>SECRET_ID</b> is passed to the scripts (except for <b>list</b>), and secrets are communicated via stdin/stdout (where applicable). Driver options <b>list</b>, <b>lookup</b>, <b>store</b>, and <b>delete</b> serve to install the scripts:</p>

<pre>[secrets]
driver = &quot;shell&quot;
[secrets.opts]
list =
lookup =
store =
delete =
</pre>
 <h2>EXAMPLES</h2>
<p>Create the specified secret based on a local file.</p>

<pre>echo -n mysecret &gt; ./secret.txt
$ podman secret create my_secret ./secret.txt
</pre>

<p>Create the specified secret via stdin.</p>

<pre>$ printf &lt;secret&gt; | podman secret create my_secret -
</pre>

<p>Create or rotate a cryptographically secure random secret just under the maximum <b>512000</b> bytes via stdin.</p>

<pre>openssl rand -base64 378000 | podman secret create --replace my_secret -
</pre>

<p>Mount a local file-based secret securely in a container.</p>

<pre>podman run --rm --secret source=my_secret,type=mount,uid=1001,gid=1001,mode=440 docker.io/library/alpine ls -l /run/secrets/my_secret
</pre>

<p>Create gpg encrypted secret based on a local file using the pass driver.</p>

<pre>$ podman secret create --driver=pass my_secret ./secret.txt.gpg
</pre>

<p>Create a secret from an environment variable called 'MYSECRET'.</p>

<pre>$ podman secret create --env=true my_secret MYSECRET
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-secret(1)</b>, <b>podman-login(1)</b>, <b>podman-run(1)</b></p>
 <h2>HISTORY</h2>
<ul> <li>January 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</li> <li>February 2024, Added example showing secret creation from an environment variable by Brett Calliss brett@obligatory.email ⟨mailto:brett@obligatory.email⟩</li> <li>May 2025, Added example showing secure secret generation / rotation &amp; mounting by Stuart Cardall</li>
</ul>

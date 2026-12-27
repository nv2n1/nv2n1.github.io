---
title: "podman-container-runlabel(1)"
name: "podman-container-runlabel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-runlabel/"
description: "podman-container-runlabel – Execute a command as described by a container-image label"
---

<p>podman-container-runlabel – Execute a command as described by a container-image label</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container runlabel [options] label image [arg...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container runlabel</b> reads the specified <b>label</b> of the <b>image</b> and executes it as command on the host. If the label does not exist, Podman exits with an error. Additional arguments are appended to the command.</p>

<p>Historically, container images describe the contents (e.g., layers) and how a container runtime (e.g., <a href="/docs/linux/man/1-crun/">crun</a>(1) or runc(1)) executes the container. For instance, an image may set the environment and the command in its configuration. However, a container image cannot directly specify how a container engine such as Podman executes it. For instance, an image configuration does not include information about log drivers, namespaces, or which capabilities it needs to run correctly.</p>

<p><b>podman container runlabel</b> addresses the limitation of container images in a simple yet efficient way. Podman reads the contents of the label and interpret it as a command that is executed on the host. This way an image can describe exactly how it is executed by Podman. For instance, a label with the content <b>/usr/bin/podman run -d --pid=host --privileged \${IMAGE}</b> instructs the image to be executed in a detached, privileged container that is using the PID namespace of the host. This lifts the self-description of a container image from &quot;what&quot; to &quot;how&quot;.</p>

<p>Note that the <b>runlabel</b> command is intended to be run in trusted environments exclusively. Using the command on untrusted images is not recommended.</p>
 <h2>VARIABLES</h2>
<p>The contents of a label may refer to the following variables which is substituted while processing the label.</p>

<p><b>IMAGE</b> The name of the image. When executing <b>podman container runlabel label fedora</b> the <b>IMAGE</b> variable is replaced with <b>fedora</b>. Valid formats are <b>IMAGE</b>, <b>$IMAGE</b>, <b>${IMAGE}</b> and <b>=IMAGE</b>.</p>

<p><b>NAME</b> As specified by the <b>--name</b> option. The format is identical to the one of the IMAGE attribute.</p>

<p><b>PWD</b> Will be replaced with the current working directory.</p>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--display</b></h3>
<p>Display the label's value of the image having populated its environment variables. The runlabel command is not executed if --display is specified.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--name</b>, <b>-n</b>=<i>name</i></h3>
<p>Use this name for creating content for the container. If not specified, name defaults to the name of the image.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress output information when pulling images</p>
 <h3><b>--replace</b></h3>
<p>If a container exists with the current name, it is stopped, deleted and a new container is created from this image.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLES</h2>
<p>Execute the <b>run</b> label of an image called foobar.</p>

<pre>$ podman container runlabel run foobar
</pre>

<p>Execute the <b>install</b> label of an image called foobar with additional arguments.</p>

<pre>$ podman container runlabel install foobar apples oranges
</pre>

<p>Display the contents of the <b>run</b> label of image foobar.</p>

<pre>$ podman container runlabel --display run foobar
</pre>

<p>Re-run a container using a label that sets a fixed container name. The --replace flag ensures any existing container is removed first.</p>

<pre>$ podman ps -a
CONTAINER ID  IMAGE                             COMMAND               CREATED         STATUS                     PORTS       NAMES
1254c038d892  docker.io/library/busybox:latest  echo Hello from r...  26 seconds ago  Exited (0) 26 seconds ago              test-runlabel
$ podman container runlabel --replace RUN runlabel-test
Hello from runlabel
$ podman ps -a
CONTAINER ID  IMAGE                             COMMAND               CREATED        STATUS                    PORTS       NAMES
28efd9600d0c  docker.io/library/busybox:latest  echo Hello from r...  4 seconds ago  Exited (0) 4 seconds ago              test-runlabel
</pre>

<p>This command is useful when the label uses a fixed name (e.g., <b>--name mycontainer</b>) and you want to repeatedly run it without manually removing the previous container.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b><a href="/docs/linux/man/1-crun/">crun</a>(1)</b>, <b><a href="/docs/linux/man/8-runc/">runc</a>(8)</b>, <b>containers-certs.d(5)</b>, <b>containers-auth.json(5)</b>, <b>containers-registries.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>August 2021, Refinements by Valentin Rothberg (rothberg at redhat dot com)</p>

<p>September 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>

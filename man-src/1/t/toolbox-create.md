---
title: "toolbox-create(1)"
name: "toolbox-create"
section: "1"
letter: "t"
url: "/docs/linux/man/1-toolbox-create/"
description: "toolbox-create – Create a new toolbox container"
---

<p>toolbox-create – Create a new toolbox container</p>
 <h2>SYNOPSIS</h2>
<pre><code>toolbox create [--authfile FILE]
[--distro DISTRO | -d DISTRO]
[--image NAME | -i NAME]
[--release RELEASE | -r RELEASE]
[CONTAINER]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new toolbox container. You can then use the <b>toolbox enter</b> command to interact with the container at any point.</p>

<p>A toolbox container is an OCI container created from an OCI image. On Fedora, the default image is known as <b>fedora-toolbox:N</b>, where N is the release of the host. If the image is not present locally, then it is pulled from a well-known registry like <b>registry.fedoraproject.org</b>. Other images may be used on other host operating systems. If the host is not recognized, then the Fedora image will be used.</p>

<p>The container is created with <b>podman create</b>, and its entry point is set to <b>toolbox init-container</b>.</p>

<p>By default, a toolbox container is named after its corresponding image. If the image had a tag, then the tag is included in the name of the container, but it's separated by a hyphen, not a colon. A different name can be assigned by using the CONTAINER argument.</p>
 <h3>Container Configuration</h3>
<p>A toolbox container seamlessly integrates with the rest of the operating system by providing access to the user's home directory, the Wayland and X11 sockets, networking (including Avahi), removable devices (like USB sticks), systemd journal, SSH agent, D-Bus, ulimits, /dev and the udev database, etc..</p>

<p>The user ID and account details from the host is propagated into the toolbox container, SELinux label separation is disabled, and the host file system can be accessed by the container at /run/host. The container has access to the host's Kerberos credentials cache if it's configured to use KCM caches.</p>

<p>A toolbox container can be identified by the <b>com.github.containers.toolbox</b> label or the <b>/run/.toolboxenv</b> file.</p>

<p>The entry point of a toolbox container is the <b>toolbox init-container</b> command which plays a role in setting up the container, along with the options passed to <b>podman create</b>.</p>
 <h3>Entry Point</h3>
<p>A key feature of toolbox containers is their entry point, the <b>toolbox</b> <b>init-container</b> command.</p>

<p>OCI containers are inherently immutable. Configuration options passed through <b>podman create</b> are baked into the definition of the OCI container, and can't be changed later. This means that changes and improvements made in newer versions of Toolbox can't be applied to pre-existing toolbox containers created by older versions of Toolbox. This is avoided by using the entry point to configure the container at runtime.</p>

<p>The entry point of a toolbox container customizes the container to fit the current user by ensuring that it has a user that matches the one on the host, and grants it <b>sudo</b> and <b>root</b> access.</p>

<p>Crucial configuration files, such as <b>/etc/host.conf</b>, <b>/etc/hosts</b>, <b>/etc/localtime</b>, <b>/etc/resolv.conf</b> and <b>/etc/timezone</b>, inside the container are kept synchronized with the host. The entry point also bind mounts various subsets of the host's filesystem hierarchy to their corresponding locations inside the container to provide seamless integration with the host. This includes <b>/run/libvirt</b>, <b>/run/systemd/journal</b>, <b>/run/udev/data</b>, <b>/var/lib/libvirt</b>, <b>/var/lib/systemd/coredump</b>, <b>/var/log/journal</b> and others.</p>

<p>On some host operating systems, important paths like <b>/home</b>, <b>/media</b> or <b>/mnt</b> are symbolic links to other locations. The entry point ensures that paths inside the container match those on the host, to avoid needless confusion.</p>
 <h2>OPTIONS</h2>
<p><b>--authfile</b> FILE</p>

<p>Path to a FILE with credentials for authenticating to the registry for private images. The FILE is usually set using <b>podman login</b>, and will be used by <b>podman pull</b> to get the image.</p>

<p>The default location for FILE is <b>$XDG_RUNTIME_DIR/containers/auth.json</b> and its format is specified in <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</b>.</p>

<p><b>--distro</b> DISTRO, <b>-d</b> DISTRO</p>

<p>Create a toolbox container for a different operating system DISTRO than the host. Cannot be used with <b>--image</b>. Has to be coupled with <b>--release</b> unless the selected DISTRO matches the host.</p>

<p><b>--image</b> NAME, <b>-i</b> NAME</p>

<p>Change the NAME of the image used to create the toolbox container. This is useful for creating containers from custom-built images. Cannot be used with <b>--distro</b> and <b>--release</b>.</p>

<p>If NAME does not contain a registry, the local image storage will be consulted, and if it's not present there then it will be pulled from a suitable remote registry.</p>

<p><b>--release</b> RELEASE, <b>-r</b> RELEASE</p>

<p>Create a toolbox container for a different operating system RELEASE than the host. Cannot be used with <b>--image</b>.</p>
 <h2>EXAMPLES</h2> <h3>Create a toolbox container using the default image matching the host OS</h3>
<pre>$ toolbox create
</pre>
 <h3>Create a toolbox container using the default image for Fedora 36</h3>
<pre>$ toolbox create --distro fedora --release f36
</pre>
 <h3>Create a custom toolbox container from a custom image</h3>
<pre>$ toolbox create --image bar foo
</pre>
 <h3>Create a custom toolbox container from a custom image that's private</h3>
<pre>$ toolbox create --authfile ~/auth.json --image registry.example.com/bar
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b>toolbox-init-container(1)</b>, <b><a href="/docs/linux/man/1-podman/">podman</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-create/">podman-create</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-login/">podman-login</a>(1)</b>, <b><a href="/docs/linux/man/1-podman-pull/">podman-pull</a>(1)</b>, <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</b></p>

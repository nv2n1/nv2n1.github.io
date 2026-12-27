---
title: "podman-quadlet-install(1)"
name: "podman-quadlet-install"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-quadlet-install/"
description: "podman-quadlet-install – Install a quadlet file or quadlet application"
---

<p>podman-quadlet-install – Install a quadlet file or quadlet application</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman quadlet install [options] quadlet-path-or-url [files-path-or-url]...</code></pre><h2>DESCRIPTION</h2>
<p>Install a Quadlet file or an application (which may include multiple Quadlet files) for the current user. You can specify Quadlet files as local files or web URLs.</p>

<p>This command allows you to:</p>

<pre>* Install a single Quadlet file, optionally followed by additional non-Quadlet files.
* Specify a directory containing multiple Quadlet files and other non-Quadlet files for installation ( example a config file for a quadlet container ).
* Install multiple Quadlets from a single file with the `.quadlets` extension, where each Quadlet is separated by a `---` delimiter. When using multiple quadlets in a single `.quadlets` file, each quadlet section must include a `# FileName=&lt;name&gt;` comment to specify the name for that quadlet.
</pre>

<p>Note: If a quadlet is part of an application, removing that specific quadlet will remove the entire application. When a quadlet is installed from a directory, all files installed from that directory—including both quadlet and non-quadlet files—are considered part of a single application. Similarly, when multiple quadlets are installed from a single <b>.quadlets</b> file, they are all considered part of the same application.</p>

<p>Note: In case user wants to install Quadlet application then first path should be the path to application directory.</p>
 <h2>OPTIONS</h2> <h3><b>--reload-systemd</b></h3>
<p>Reload systemd after installing Quadlets (default true). In order to disable it users need to manually set the value of this flag to <b>false</b>.</p>
 <h3><b>--replace</b>, <b>-r</b></h3>
<p>Replace the Quadlet installation even if the generated unit file already exists (default false). In order to enable it, users need to manually set the value of this flag to <b>true</b>. This flag is used primarily to update an existing unit.</p>
 <h2>EXAMPLES</h2>
<p>Install quadlet from a file.</p>

<pre>$ podman quadlet install test-service-quadlet.container
/home/user/.config/containers/systemd/test-service-quadlet.container
</pre>

<p>Install quadlet from a dir.</p>

<pre>$ podman quadlet install /home/user/work/quadlet-app/
/home/user/.config/containers/systemd/myquadlet1.container
/home/user/.config/containers/systemd/myquadlet2.container
/install/path/myquadlet1.container
/install/path/myquadlet2.container
</pre>

<p>Install quadlet from a url</p>

<pre>$ podman quadlet install https://github.com/containers/podman/blob/main/test/e2e/quadlet/basic.container
/home/user/.config/containers/systemd/basic.container
</pre>

<p>Install multiple quadlets from a single .quadlets file</p>

<pre>$ cat webapp.quadlets
# FileName=web-server
[Container]
Image=nginx:latest
ContainerName=web-server
PublishPort=8080:80
---
# FileName=app-storage
[Volume]
Label=app=webapp
---
# FileName=app-network
[Network]
Subnet=10.0.0.0/24
$ podman quadlet install webapp.quadlets
/home/user/.config/containers/systemd/web-server.container
/home/user/.config/containers/systemd/app-storage.volume
/home/user/.config/containers/systemd/app-network.network
</pre>

<p>Note: Multi-quadlet functionality requires the <b>.quadlets</b> file extension. Files with other extensions will only be processed as single quadlets or asset files.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-quadlet(1)</b>, <b>podman-systemd.unit(5)</b></p>

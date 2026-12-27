---
title: "podman-container-cp(1)"
name: "podman-container-cp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-cp/"
description: "podman-cp – Copy files/folders between a container and the local filesystem"
---

<p>podman-cp – Copy files/folders between a container and the local filesystem</p>
 <h2>SYNOPSIS</h2>
<p>podman cp [options] [container:]src_path [container:]dest_path</p><p>podman container cp [options] [container:]src_path [container:]dest_path</p><h2>DESCRIPTION</h2>
<p><b>podman cp</b> allows copying the contents of <b>src_path</b> to the <b>dest_path</b>. Files can be copied from a container to the local machine and vice versa or between two containers. If <b>-</b> is specified for either the <b>SRC_PATH</b> or <b>DEST_PATH</b>, one can also stream a tar archive from <b>STDIN</b> or to <b>STDOUT</b>.</p>

<p>The containers can be either running or stopped and the <i>src_path</i> or <i>dest_path</i> can be a file or directory.</p>

<p>*IMPORTANT: The <b>podman cp</b> command assumes container paths are relative to the container's root directory (<b>/</b>), which means supplying the initial forward slash is optional and therefore sees <b>compassionate_darwin:/tmp/foo/myfile.txt</b> and <b>compassionate_darwin:tmp/foo/myfile.txt</b> as identical.*</p>

<p>Local machine paths can be an absolute or relative value. The command interprets a local machine's relative paths as relative to the current working directory where <b>podman cp</b> is run.</p>

<p>Assuming a path separator of <b>/</b>, a first argument of <b>src_path</b> and second argument of <b>dest_path</b>, the behavior is as follows:</p>

<p><b>src_path</b> specifies a file: <br/> - <b>dest_path</b> does not exist <br/> - the file is saved to a file created at <b>dest_path</b> (note that parent directory must exist). <br/> - <b>dest_path</b> exists and is a file <br/> - the destination is overwritten with the source file's contents. <br/> - <b>dest_path</b> exists and is a directory <br/> - the file is copied into this directory using the base name from <b>src_path</b>.</p>

<p><b>src_path</b> specifies a directory: <br/> - <b>dest_path</b> does not exist <br/> - <b>dest_path</b> is created as a directory and the contents of the source directory are copied into this directory. <br/> - <b>dest_path</b> exists and is a file <br/> - Error condition: cannot copy a directory to a file. <br/> - <b>dest_path</b> exists and is a directory <br/> - <b>src_path</b> ends with <b>/</b> <br/> - the source directory is copied into this directory. <br/> - <b>src_path</b> ends with <b>/.</b> (i.e., slash followed by dot) <br/> - the content of the source directory is copied into this directory.</p>

<p>The command requires <b>src_path</b> and <b>dest_path</b> to exist according to the above rules.</p>

<p>If <b>src_path</b> is local and is a symbolic link, the symbolic target, is copied by default.</p>

<p>A <i>colon</i> ( : ) is used as a delimiter between a container and its path, it can also be used when specifying paths to a <b>src_path</b> or <b>dest_path</b> on a local machine, for example, <b>file:name.txt</b>.</p>

<p>*IMPORTANT: while using a <i>colon</i> ( : ) in a local machine path, one must be explicit with a relative or absolute path, for example: <b>/path/to/file:name.txt</b> or <b>./file:name.txt</b>*</p>

<p>Using <b>-</b> as the <b>src_path</b> streams the contents of <b>STDIN</b> as a tar archive. The command extracts the content of the tar to the <b>DEST_PATH</b> in the container. In this case, <b>dest_path</b> must specify a directory. Using <b>-</b> as the <b>dest_path</b> streams the contents of the resource (can be a directory) as a tar archive to <b>STDOUT</b>.</p>

<p>Note that <b>podman cp</b> ignores permission errors when copying from a running rootless container. The TTY devices inside a rootless container are owned by the host's root user and hence cannot be read inside the container's user namespace.</p>

<p>Further note that <b>podman cp</b> does not support globbing (e.g., <b>cp dir/*.txt</b>). To copy multiple files from the host to the container use <a href="/docs/linux/man/1-xargs/">xargs</a>(1) or <a href="/docs/linux/man/1-find/">find</a>(1) (or similar tools for chaining commands) in conjunction with <b>podman cp</b>. To copy multiple files from the container to the host, use <b>podman mount CONTAINER</b> and operate on the returned mount point instead (see ALTERNATIVES below).</p>
 <h2>OPTIONS</h2> <h3><b>--archive</b>, <b>-a</b></h3>
<p>Archive mode (copy all UID/GID information). When set to true, files copied to a container have changed ownership to the primary UID/GID of the container. When set to false, maintain UID/GID from archive sources instead of changing them to the primary UID/GID of the destination container. The default is <b>true</b>.</p>
 <h3><b>--overwrite</b></h3>
<p>Allow directories to be overwritten with non-directories and vice versa. By default, <b>podman cp</b> errors out when attempting to overwrite, for instance, a regular file with a directory.</p>
 <h2>ALTERNATIVES</h2>
<p>Podman has much stronger capabilities than just <b>podman cp</b> to achieve copying files between the host and containers.</p>

<p>Using standard <b>podman-mount(1)</b> and <b>podman-unmount(1)</b> takes advantage of the entire Linux tool chain, rather than just <b>cp</b>.</p>

<p>Copying contents out of a container or into a container can be achieved with a few simple commands. For example:</p>

<p>To copy the <b>/etc/foobar</b> directory out of a container and onto <b>/tmp</b> on the host, the following commands can be executed:</p>

<pre>mnt=$(podman mount CONTAINERID)
cp -R ${mnt}/etc/foobar /tmp
podman umount CONTAINERID
</pre>

<p>To untar a tar ball into a container, following commands can be executed:</p>

<pre>mnt=$(podman mount CONTAINERID)
tar xf content.tgz -C ${mnt}
podman umount CONTAINERID
</pre>

<p>To install a package into a container that does not have dnf installed, following commands can be executed:</p>

<pre>mnt=$(podman mount CONTAINERID)
dnf install --installroot=${mnt} httpd
chroot ${mnt} rm -rf /var/log/dnf /var/cache/dnf
podman umount CONTAINERID
</pre>

<p>By using <b>podman mount</b> and <b>podman unmount</b>, one can use all of the standard Linux tools for moving files into and out of containers, not just the <b>cp</b> command.</p>
 <h2>EXAMPLES</h2>
<p>Copy a file from the host to a container:</p>

<pre>podman cp /myapp/app.conf containerID:/myapp/app.conf
</pre>

<p>Copy a file from a container to a directory on another container:</p>

<pre>podman cp containerID1:/myfile.txt containerID2:/tmp
</pre>

<p>Copy a directory on a container to a directory on the host:</p>

<pre>podman cp containerID:/myapp/ /myapp/
</pre>

<p>Copy the contents of a directory on a container to a directory on the host:</p>

<pre>podman cp containerID:/home/myuser/. /home/myuser/
</pre>

<p>Copy a directory on a container into a directory on another:</p>

<pre>podman cp containerA:/myapp containerB:/newapp
</pre>

<p>Stream a tar archive from <b>STDIN</b> to a container:</p>

<pre>podman cp - containerID:/myfiles.tar.gz &lt; myfiles.tar.gz
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-mount(1)</b>, <b>podman-unmount(1)</b></p>

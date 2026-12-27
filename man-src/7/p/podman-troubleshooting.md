---
title: "podman-troubleshooting(7)"
name: "podman-troubleshooting"
section: "7"
letter: "p"
url: "/docs/linux/man/7-podman-troubleshooting/"
description: "podman-troubleshooting"
---

<h2>A list of common issues and solutions for Podman</h2>

 <h3>1) Variety of issues - Validate Version</h3>
<p>A large number of issues reported against Podman are often found to already be fixed in more current versions of the project. Before reporting an issue, please verify the version you are running with <b>podman version</b> and compare it to the latest release documented on the top of Podman's ⟨README.md⟩.</p>

<p>If they differ, please update your version of PODMAN to the latest possible and retry your command before reporting the issue.</p>

 <h3>2) Can't use volume mount, get permission denied</h3>
<pre>$ podman run -v ~/mycontent:/content fedora touch /content/file
touch: cannot touch '/content/file': Permission denied
</pre>
 <h3>Solution</h3>
<p>This is sometimes caused by SELinux, and sometimes by user namespaces.</p>

<p>Labeling systems like SELinux require that proper labels are placed on volume content mounted into a container. Without a label, the security system might prevent the processes running inside the container from using the content. By default, Podman does not change the labels set by the OS.</p>

<p>To change a label in the container context, you can add either of two suffixes <b>:z</b> or <b>:Z</b> to the volume mount. These suffixes tell Podman to relabel file objects on the shared volumes. The <b>z</b> option tells Podman that two containers share the volume content. As a result, Podman labels the content with a shared content label. Shared volume labels allow all containers to read/write content. The <b>Z</b> option tells Podman to label the content with a private unshared label. Only the current container can use a private volume.</p>

<pre>$ podman run -v ~/mycontent:/content:Z fedora touch /content/file
</pre>

<p>Make sure the content is private for the container. Do not relabel system directories and content. Relabeling system content might cause other confined services on your machine to fail. For these types of containers we recommend having SELinux separation disabled. The option <b>--security-opt label=disable</b> will disable SELinux separation for the container.</p>

<pre>$ podman run --security-opt label=disable -v ~:/home/user fedora touch /home/user/file
</pre>

<p>In cases where the container image runs as a specific, non-root user, though, the solution is to fix the user namespace. This would include container images such as the Jupyter Notebook image (which runs as &quot;jovyan&quot;) and the Postgres image (which runs as &quot;postgres&quot;). In either case, use the <b>--userns</b> switch to map user namespaces, most of the time by using the <b>keep-id</b> option.</p>

<pre>$ podman run -v &quot;$PWD&quot;:/home/jovyan/work --userns=keep-id jupyter/scipy-notebook
</pre>

 <h3>3) No such image or Bare keys cannot contain ':'</h3>
<p>When doing a <b>podman pull</b> or <b>podman build</b> command and a &quot;common&quot; image cannot be pulled, it is likely that the <b>/etc/containers/registries.conf</b> file is either not installed or possibly misconfigured.</p>
 <h3>Symptom</h3>
<pre>$ sudo podman build -f Dockerfile
STEP 1: FROM alpine
error building: error creating build container: no such image &quot;alpine&quot; in registry: image not known
</pre>

<p>or</p>

<pre>$ sudo podman pull fedora
error pulling image &quot;fedora&quot;: unable to pull fedora: error getting default registries to try: Near line 9 (last key parsed ''): Bare keys cannot contain ':'.
</pre>
 <h3>Solution</h3>
<ul> <li>Verify that the <b>/etc/containers/registries.conf</b> file exists. If not, verify that the containers-common package is installed.</li> <li>Verify that the entries in the <b>unqualified-search-registries</b> list of the <b>/etc/containers/registries.conf</b> file are valid and reachable.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>i.e. <b>unqualified-search-registries = [&quot;registry.fedoraproject.org&quot;, &quot;quay.io&quot;, &quot;registry.access.redhat.com&quot;]</b></dd>
</dl> 
 <h3>4) http: server gave HTTP response to HTTPS client</h3>
<p>When doing a Podman command such as <b>build</b>, <b>commit</b>, <b>pull</b>, or <b>push</b> to a registry, TLS verification is turned on by default. If encryption is not used with those commands, this error can occur.</p>
 <h3>Symptom</h3>
<pre>$ sudo podman push alpine docker://localhost:5000/myalpine:latest
Getting image source signatures
Get https://localhost:5000/v2/: http: server gave HTTP response to HTTPS client
</pre>
 <h3>Solution</h3>
<p>By default TLS verification is turned on when communicating to registries from Podman. If the registry does not require encryption the Podman commands such as <b>build</b>, <b>commit</b>, <b>pull</b> and <b>push</b> will fail unless TLS verification is turned off using the <b>--tls-verify</b> option. <b>NOTE:</b> It is not at all recommended to communicate with a registry and not use TLS verification.</p>
<ul> <li>Turn off TLS verification by passing false to the tls-verify option.</li> <li>I.e. <b>podman push --tls-verify=false alpine docker://localhost:5000/myalpine:latest</b>  </li>
</ul>
<p>For a global workaround, users[1] can create the file <b>/etc/containers/registries.conf.d/registry-NAME.conf</b> (replacing NAME with the name of this registry) with the following content (replacing FULLY.QUALIFIED.NAME.OF.REGISTRY with the address of this registry):</p>

<pre>[[registry]]
location = &quot;FULLY.QUALIFIED.NAME.OF.REGISTRY&quot;
insecure = true
</pre>

<p>[1] If you are using a Mac / Windows, you should execute <b>podman machine ssh</b> to login into podman machine before adding the insecure entry to the registry—conf file.</p>

<p><b>This is an insecure method and should be used cautiously.</b></p>

 <h3>5) rootless containers cannot ping hosts</h3>
<p>When using the ping command from a non-root container, the command may fail because of a lack of privileges.</p>
 <h3>Symptom</h3>
<pre>$ podman run --rm fedora ping -W10 -c1 redhat.com
PING redhat.com (209.132.183.105): 56 data bytes
--- redhat.com ping statistics ---
1 packets transmitted, 0 packets received, 100% packet loss
</pre>
 <h3>Solution</h3>
<p>It is most likely necessary to enable unprivileged pings on the host. Be sure the UID of the user is part of the range in the <b>/proc/sys/net/ipv4/ping_group_range</b> file.</p>

<p>To change its value you can use something like:</p>

<pre># sysctl -w &quot;net.ipv4.ping_group_range=0 2000000&quot;
</pre>

<p>To make the change persistent, you'll need to add a file in <b>/etc/sysctl.d</b> that contains <b>net.ipv4.ping_group_range=0 $MAX_UID</b>.</p>

 <h3>6) Build hangs when the Dockerfile contains the useradd command</h3>
<p>When the Dockerfile contains a command like <b>RUN useradd -u 99999000 -g users newuser</b> the build can hang.</p>
 <h3>Symptom</h3>
<p>If you are using a useradd command within a Dockerfile with a large UID/GID, it will create a large sparse file <b>/var/log/lastlog</b>. This can cause the build to hang forever. Go language does not support sparse files correctly, which can lead to some huge files being created in your container image.</p>
 <h3>Solution</h3>
<p>If the entry in the Dockerfile looked like: RUN useradd -u 99999000 -g users newuser then add the <b>--no-log-init</b> parameter to change it to: <b>RUN useradd --no-log-init -u 99999000 -g users newuser</b>. This option tells useradd to stop creating the lastlog file.</p>
 <h3>7) Permission denied when running Podman commands</h3>
<p>When rootless Podman attempts to execute a container on a non exec home directory a permission error will be raised.</p>
 <h3>Symptom</h3>
<p>If you are running Podman or Buildah on a home directory that is mounted noexec, then they will fail with a message like:</p>

<pre>$ podman run centos:7
standard_init_linux.go:203: exec user process caused &quot;permission denied&quot;
</pre>
 <h3>Solution</h3>
<p>Since the administrator of the system set up your home directory to be noexec, you will not be allowed to execute containers from storage in your home directory. It is possible to work around this by manually specifying a container storage path that is not on a noexec mount. Simply copy the file /etc/containers/storage.conf to ~/.config/containers/ (creating the directory if necessary). Specify a graphroot directory which is not on a noexec mount point and to which you have read/write privileges. You will need to modify other fields to writable directories as well.</p>

<p>For example</p>

<pre>$ cat ~/.config/containers/storage.conf
[storage]
  driver = &quot;overlay&quot;
  runroot = &quot;/run/user/1000&quot;
  graphroot = &quot;/execdir/myuser/storage&quot;
  [storage.options]
    mount_program = &quot;/bin/fuse-overlayfs&quot;
</pre>
 <h3>8) Permission denied when running systemd within a Podman container</h3>
<p>When running systemd as PID 1 inside of a container on an SELinux separated machine, it needs to write to the cgroup file system.</p>
 <h3>Symptom</h3>
<p>Systemd gets permission denied when attempting to write to the cgroup file system, and AVC messages start to show up in the audit.log file or journal on the system.</p>
 <h3>Solution</h3>
<p>Newer versions of Podman (2.0 or greater) support running init based containers with a different SELinux labels, which allow the container process access to the cgroup file system. This feature requires container-selinux-2.132 or newer versions.</p>

<p>Prior to Podman 2.0, the SELinux boolean <b>container_manage_cgroup</b> allows container processes to write to the cgroup file system. Turn on this boolean, on SELinux separated systems, to allow systemd to run properly in the container. Only do this on systems running older versions of Podman.</p>

<pre># setsebool -P container_manage_cgroup true
</pre>
 <h3>9) Newuidmap missing when running rootless Podman commands</h3>
<p>Rootless Podman requires the newuidmap and newgidmap programs to be installed.</p>
 <h3>Symptom</h3>
<p>If you are running Podman or Buildah as a rootless user, you get an error complaining about a missing newuidmap executable.</p>

<pre>$ podman run -ti fedora sh
command required for rootless mode with multiple IDs: exec: &quot;newuidmap&quot;: executable file not found in $PATH
</pre>
 <h3>Solution</h3>
<p>Install a version of shadow-utils that includes these executables. Note that for RHEL and CentOS 7, at least the 7.7 release must be installed for support to be available.</p>
 <h3>10) rootless setup user: invalid argument</h3>
<p>Rootless Podman requires the user running it to have a range of UIDs listed in /etc/subuid and /etc/subgid.</p>
 <h3>Symptom</h3>
<p>A user, either via --user or through the default configured for the image, is not mapped inside the namespace.</p>

<pre>$ podman run --rm -ti --user 1000000 alpine echo hi
Error: container create failed: container_linux.go:344: starting container process caused &quot;setup user: invalid argument&quot;
</pre>
 <h3>Solution</h3>
<p>Update the /etc/subuid and /etc/subgid with fields for users that look like:</p>

<pre>$ cat /etc/subuid
johndoe:100000:65536
test:165536:65536
</pre>

<p>The format of this file is <b>USERNAME:UID:RANGE</b></p>
<ul> <li>username as listed in <b>/etc/passwd</b> or <b>getpwent</b>.</li> <li>The initial uid allocated for the user.</li> <li>The size of the range of UIDs allocated for the user.  </li>
</ul>
<p>This means johndoe is allocated UIDs 100000-165535 as well as his standard UID in the <b>/etc/passwd</b> file.</p>

<p>You should ensure that each user has a unique range of UIDs, because overlapping UIDs, would potentially allow one user to attack another user. In addition, make sure that the range of UIDs you allocate can cover all UIDs that the container requires. For example, if the container has a user with UID 10000, ensure you have at least 10000 subuids, and if the container needs to be run as a user with UID 1000000, ensure you have at least 1000000 subuids.</p>

<p>You could also use the <b>usermod</b> program to assign UIDs to a user.</p>

<p>If you update either the <b>/etc/subuid</b> or <b>/etc/subgid</b> file, you need to stop all running containers and kill the pause process. This is done automatically by the <b>system migrate</b> command, which can also be used to stop all the containers and kill the pause process.</p>

<pre># usermod --add-subuids 200000-201000 --add-subgids 200000-201000 johndoe
# grep johndoe /etc/subuid /etc/subgid
/etc/subuid:johndoe:200000:1001
/etc/subgid:johndoe:200000:1001
</pre>
 <h3>11) Changing the location of the Graphroot leads to permission denied</h3>
<p>When I change the graphroot storage location in storage.conf, the next time I run Podman, I get an error like:</p>

<pre># podman run -p 5000:5000 -it centos bash
bash: error while loading shared libraries: /lib64/libc.so.6: cannot apply additional memory protection after relocation: Permission denied
</pre>

<p>For example, the admin sets up a spare disk to be mounted at <b>/src/containers</b>, and points storage.conf at this directory.</p>
 <h3>Symptom</h3>
<p>SELinux blocks containers from using arbitrary locations for overlay storage. These directories need to be labeled with the same labels as if the content was under <b>/var/lib/containers/storage</b>.</p>
 <h3>Solution</h3>
<p>Tell SELinux about the new containers storage by setting up an equivalence record. This tells SELinux to label content under the new path, as if it was stored under <b>/var/lib/containers/storage</b>.</p>

<pre># semanage fcontext -a -e /var/lib/containers /srv/containers
# restorecon -R -v /srv/containers
</pre>

<p>The semanage command above tells SELinux to set up the default labeling of <b>/srv/containers</b> to match <b>/var/lib/containers</b>. The <b>restorecon</b> command tells SELinux to apply the labels to the actual content.</p>

<p>Now all new content created in these directories will automatically be created with the correct label.</p>
 <h3>12) Anonymous image pull fails with 'invalid username/password'</h3>
<p>Pulling an anonymous image that doesn't require authentication can result in an <b>invalid username/password</b> error.</p>
 <h3>Symptom</h3>
<p>If you pull an anonymous image, one that should not require credentials, you can receive an <b>invalid username/password</b> error if you have credentials established in the authentication file for the target container registry that are no longer valid.</p>

<pre>$ podman run -it --rm docker://docker.io/library/alpine:latest ls
Trying to pull docker://docker.io/library/alpine:latest...ERRO[0000] Error pulling image ref //alpine:latest: Error determining manifest MIME type for docker://alpine:latest: unable to retrieve auth token: invalid username/password
Failed
Error: unable to pull docker://docker.io/library/alpine:latest: unable to pull image: Error determining manifest MIME type for docker://alpine:latest: unable to retrieve auth token: invalid username/password
</pre>

<p>This can happen if the authentication file is modified 'by hand' or if the credentials are established locally and then the password is updated later in the container registry.</p>
 <h3>Solution</h3>
<p>Depending upon which container tool was used to establish the credentials, use <b>podman logout</b> or <b>docker logout</b> to remove the credentials from the authentication file.</p>
 <h3>13) Running Podman inside a container causes container crashes and inconsistent states</h3>
<p>Running Podman in a container and forwarding some, but not all, of the required host directories can cause inconsistent container behavior.</p>
 <h3>Symptom</h3>
<p>After creating a container with Podman's storage directories mounted in from the host and running Podman inside a container, all containers show their state as &quot;configured&quot; or &quot;created&quot;, even if they were running or stopped.</p>
 <h3>Solution</h3>
<p>When running Podman inside a container, it is recommended to mount at a minimum <b>/var/lib/containers/storage/</b> as a volume. Typically, you will not mount in the host version of the directory, but if you wish to share containers with the host, you can do so. If you do mount in the host's <b>/var/lib/containers/storage</b>, however, you must also mount in the host's <b>/run/libpod</b> and <b>/run/containers/storage</b> directories. Not doing this will cause Podman in the container to detect that temporary files have been cleared, leading it to assume a system restart has taken place. This can cause Podman to reset container states and lose track of running containers.</p>

<p>For running containers on the host from inside a container, we also recommend the Podman remote client ⟨docs/tutorials/remote_client.md⟩, which only requires a single socket to be mounted into the container.</p>
 <h3>14) Rootless 'podman build' fails EPERM on NFS:</h3>
<p>NFS enforces file creation on different UIDs on the server side and does not understand user namespace, which rootless Podman requires. When a container root process like YUM attempts to create a file owned by a different UID, NFS Server denies the creation. NFS is also a problem for the file locks when the storage is on it. Other distributed file systems (for example: Lustre, Spectrum Scale, the General Parallel File System (GPFS)) are also not supported when running in rootless mode as these file systems do not understand user namespace.</p>
 <h3>Symptom</h3>
<pre>$ podman build .
ERRO[0014] Error while applying layer: ApplyLayer exit status 1 stdout:  stderr: open /root/.bash_logout: permission denied
error creating build container: Error committing the finished image: error adding layer with blob &quot;sha256:a02a4930cb5d36f3290eb84f4bfa30668ef2e9fe3a1fb73ec015fc58b9958b17&quot;: ApplyLayer exit status 1 stdout:  stderr: open /root/.bash_logout: permission denied
</pre>
 <h3>Solution</h3>
<p>Choose one of the following: <br/> * Set up containers/storage in a different directory, not on an NFS share. <br/> * Create a directory on a local file system. <br/> * Edit <b>~/.config/containers/containers.conf</b> and point the <b>volume_path</b> option to that local directory. (Copy <b>/usr/share/containers/containers.conf</b> if <b>~/.config/containers/containers.conf</b> does not exist) <br/> * Otherwise just run Podman as root, via <b>sudo podman</b></p>
 <h3>15) Rootless 'podman build' fails when using OverlayFS:</h3>
<p>The Overlay file system (OverlayFS) requires the ability to call the <b>mknod</b> command when creating whiteout files when extracting an image. However, a rootless user does not have the privileges to use <b>mknod</b> in this capacity.</p>
 <h3>Symptom</h3>
<pre>$ podman build --storage-driver overlay .
STEP 1: FROM docker.io/ubuntu:xenial
Getting image source signatures
Copying blob edf72af6d627 done
Copying blob 3e4f86211d23 done
Copying blob 8d3eac894db4 done
Copying blob f7277927d38a done
Copying config 5e13f8dd4c done
Writing manifest to image destination
Storing signatures
Error: creating build container: Error committing the finished image: error adding layer with blob &quot;sha256:8d3eac894db4dc4154377ad28643dfe6625ff0e54bcfa63e0d04921f1a8ef7f8&quot;: Error processing tar file(exit status 1): operation not permitted
$ podman build .
ERRO[0014] Error while applying layer: ApplyLayer exit status 1 stdout:  stderr: open /root/.bash_logout: permission denied
error creating build container: Error committing the finished image: error adding layer with blob &quot;sha256:a02a4930cb5d36f3290eb84f4bfa30668ef2e9fe3a1fb73ec015fc58b9958b17&quot;: ApplyLayer exit status 1 stdout:  stderr: open /root/.bash_logout: permission denied
</pre>
 <h3>Solution</h3>
<p>Choose one of the following: <br/> * Complete the build operation as a privileged user. <br/> * Install and configure fuse-overlayfs. <br/> * Install the fuse-overlayfs package for your Linux Distribution. <br/> * Add <b>mount_program = &quot;/usr/bin/fuse-overlayfs&quot;</b> under <b>[storage.options]</b> in your <b>~/.config/containers/storage.conf</b> file.</p>
 <h3>16) RHEL 7 and CentOS 7 based <b>init</b> images don't work with cgroup v2</h3>
<p>The systemd version shipped in RHEL 7 and CentOS 7 doesn't have support for cgroup v2. Support for cgroup v2 requires version 230 of systemd or newer, which was never shipped or supported on RHEL 7 or CentOS 7.</p>
 <h3>Symptom</h3>
<pre># podman run --name test -d registry.access.redhat.com/rhel7-init:latest &amp;&amp; sleep 10 &amp;&amp; podman exec test systemctl status
c8567461948439bce72fad3076a91ececfb7b14d469bfa5fbc32c6403185beff
Failed to get D-Bus connection: Operation not permitted
Error: non zero exit code: 1: OCI runtime error
</pre>
 <h3>Solution</h3>
<p>You'll need to either:</p>
<ul> <li>configure the host to use cgroup v1. On Fedora you can do:  <pre># dnf install -y grubby
# grubby --update-kernel=ALL --args=”systemd.unified_cgroup_hierarchy=0&quot;
# reboot
    </pre>  </li> <li>update the image to use an updated version of systemd.  </li>
</ul> <h3>17) rootless containers exit once the user session exits</h3>
<p>You need to set lingering mode through loginctl to prevent user processes to be killed once the user session completed.</p>
 <h3>Symptom</h3>
<p>Once the user logs out all the containers exit.</p>
 <h3>Solution</h3>
<pre># loginctl enable-linger $UID
</pre>
 <h3>18) <b>podman</b> <b>run</b> fails with bpf create: permission denied error</h3>
<p>The Kernel Lockdown patches deny eBPF programs when Secure Boot is enabled in the BIOS. Matthew Garrett's post describes the relationship between Lockdown and Secure Boot and Jan-Philip Gehrcke's connects this with eBPF. RH bug 1768125 contains some additional details.</p>
 <h3>Symptom</h3>
<p>Attempts to run podman result in</p>

<pre>#### Solution
One workaround is to disable Secure Boot in your BIOS.
### 19) error creating libpod runtime: there might not be enough IDs available in the namespace
Unable to pull images
#### Symptom
```console
$ podman unshare cat /proc/self/uid_map
	 0       1000          1
</pre>
 <h3>Solution</h3>
<pre>$ podman system migrate
</pre>

<p>Original command now returns</p>

<pre>$ podman unshare cat /proc/self/uid_map
	 0       1000          1
	 1     100000      65536
</pre>

<p>Reference subuid and subgid man pages for more detail.</p>
 <h3>20) Passed-in devices or files can't be accessed in rootless container</h3>
<p>As a non-root user you have group access rights to a device or files that you want to pass into a rootless container with <b>--device=...</b> or <b>--volume=...</b></p>
 <h3>Symptom</h3>
<p>Any access inside the container is rejected with &quot;Permission denied&quot;.</p>
 <h3>Solution</h3>
<p>The runtime uses <b><a href="/docs/linux/man/2-setgroups/">setgroups</a>(2)</b> hence the process loses all additional groups the non-root user has. Use the <b>--group-add keep-groups</b> flag to pass the user's supplementary group access into the container. Currently only available with the <b>crun</b> OCI runtime.</p>
 <h3>21) A rootless container running in detached mode is closed at logout</h3>
<p>When running a container with a command like <b>podman run --detach httpd</b> as a rootless user, the container is closed upon logout and is not kept running.</p>
 <h3>Symptom</h3>
<p>When logging out of a rootless user session, all containers that were started in detached mode are stopped and are not kept running. As the root user, these same containers would survive the logout and continue running.</p>
 <h3>Solution</h3>
<p>When systemd notes that a session that started a Podman container has exited, it will also stop any containers that have been associated with it. To avoid this, use the following command before logging out: <b>loginctl enable-linger</b>. To later revert the linger functionality, use <b>loginctl disable-linger</b>.</p>

<p><a href="/docs/linux/man/1-loginctl/">LOGINCTL</a>(1), <a href="/docs/linux/man/1-systemd/">SYSTEMD</a>(1)</p>
 <h3>22) Containers default detach keys conflict with shell history navigation</h3>
<p>Podman defaults to <b>ctrl-p,ctrl-q</b> to detach from a running containers. The bash and zsh shells default to <b>ctrl-p</b> for the displaying of the previous command. This causes issues when running a shell inside of a container.</p>
 <h3>Symptom</h3>
<p>With the default detach key combo ctrl-p,ctrl-q, shell history navigation (tested in bash and zsh) using ctrl-p to access the previous command will not display this previous command, or anything else. Conmon is waiting for an additional character to see if the user wants to detach from the container. Adding additional characters to the command will cause it to be displayed along with the additional character. If the user types ctrl-p a second time the shell display the 2nd to last command.</p>
 <h3>Solution</h3>
<p>The solution to this is to change the default detach_keys. For example in order to change the defaults to <b>ctrl-q,ctrl-q</b> use the <b>--detach-keys</b> option.</p>

<pre>$ podman run -ti --detach-keys ctrl-q,ctrl-q fedora sh
</pre>

<p>To make this change the default for all containers, users can modify the containers.conf file. This can be done simply in your home directory, but adding the following lines to users containers.conf</p>

<pre>$ cat &gt;&gt; ~/.config/containers/containers.conf &lt;&lt; _eof
[engine]
detach_keys=&quot;ctrl-q,ctrl-q&quot;
_eof
</pre>

<p>In order to effect root running containers and all users, modify the system wide defaults in <b>/etc/containers/containers.conf</b>.</p>
 <h3>23) Container with exposed ports won't run in a pod</h3>
<p>A container with ports that have been published with the <b>--publish</b> or <b>-p</b> option can not be run within a pod.</p>
 <h3>Symptom</h3>
<pre>$ podman pod create --name srcview -p 127.0.0.1:3434:3434 -p 127.0.0.1:7080:7080 -p 127.0.0.1:3370:3370                        4b2f4611fa2cbd60b3899b936368c2b3f4f0f68bc8e6593416e0ab8ecb0a3f1d
$ podman run --pod srcview --name src-expose -p 3434:3434 -v &quot;${PWD}:/var/opt/localrepo&quot;:Z,ro sourcegraph/src-expose:latest serve /var/opt/localrepo
Error: cannot set port bindings on an existing container network namespace
</pre>
 <h3>Solution</h3>
<p>This is a known limitation. If a container will be run within a pod, it is not necessary to publish the port for the containers in the pod. The port must only be published by the pod itself. Pod network stacks act like the network stack on the host - you have a variety of containers in the pod, and programs in the container, all sharing a single interface and IP address, and associated ports. If one container binds to a port, no other container can use that port within the pod while it is in use. Containers in the pod can also communicate over localhost by having one container bind to localhost in the pod, and another connect to that port.</p>

<p>In the example from the symptom section, dropping the <b>-p 3434:3434</b> would allow the <b>podman run</b> command to complete, and the container as part of the pod would still have access to that port. For example:</p>

<pre>$ podman run --pod srcview --name src-expose -v &quot;${PWD}:/var/opt/localrepo&quot;:Z,ro sourcegraph/src-expose:latest serve /var/opt/localrepo
</pre>
 <h3>24) Podman container images fail with <b>fuse:</b> <b>device</b> <b>not</b> <b>found</b> when run</h3>
<p>Some container images require that the fuse kernel module is loaded in the kernel before they will run with the fuse filesystem in play.</p>
 <h3>Symptom</h3>
<p>When trying to run the container images found at quay.io/podman, quay.io/containers registry.access.redhat.com/ubi8 or other locations, an error will sometimes be returned:</p>

<pre>ERRO error unmounting /var/lib/containers/storage/overlay/30c058cdadc888177361dd14a7ed7edab441c58525b341df321f07bc11440e68/merged: invalid argument
error mounting container &quot;1ae176ca72b3da7c70af31db7434bcf6f94b07dbc0328bc7e4e8fc9579d0dc2e&quot;: error mounting build container &quot;1ae176ca72b3da7c70af31db7434bcf6f94b07dbc0328bc7e4e8fc9579d0dc2e&quot;: error creating overlay mount to /var/lib/containers/storage/overlay/30c058cdadc888177361dd14a7ed7edab441c58525b341df321f07bc11440e68/merged: using mount program /usr/bin/fuse-overlayfs: fuse: device not found, try 'modprobe fuse' first
fuse-overlayfs: cannot mount: No such device
: exit status 1
ERRO exit status 1
</pre>
 <h3>Solution</h3>
<p>If you encounter a <b>fuse: device not found</b> error when running the container image, it is likely that the fuse kernel module has not been loaded on your host system. Use the command <b>modprobe fuse</b> to load the module and then run the container image afterwards. To enable this automatically at boot time, you can add a configuration file to <b>/etc/modules.load.d</b>. See <b>man modules-load.d</b> for more details.</p>
 <h3>25) podman run --rootfs link/to//read/only/dir does not work</h3>
<p>An error such as &quot;OCI runtime error&quot; on a read-only filesystem or the error &quot;{image} is not an absolute path or is a symlink&quot; are often times indicators for this issue. For more details, review this issue ⟨https://github.com/containers/podman/issues/5895⟩.</p>
 <h3>Symptom</h3>
<p>Rootless Podman requires certain files to exist in a file system in order to run. Podman will create /etc/resolv.conf, /etc/hosts and other file descriptors on the rootfs in order to mount volumes on them.</p>
 <h3>Solution</h3>
<p>Run the container once in read/write mode, Podman will generate all of the FDs on the rootfs, and from that point forward you can run with a read-only rootfs.</p>

<pre>$ podman run --rm --rootfs /path/to/rootfs true
</pre>

<p>The command above will create all the missing directories needed to run the container.</p>

<p>After that, it can be used in read-only mode, by multiple containers at the same time:</p>

<pre>$ podman run --read-only --rootfs /path/to/rootfs ....
</pre>

<p>Another option is to use an Overlay Rootfs Mount:</p>

<pre>$ podman run --rootfs /path/to/rootfs:O ....
</pre>

<p>Modifications to the mount point are destroyed when the container finishes executing, similar to a tmpfs mount point being unmounted.</p>
 <h3>26) Running containers with resource limits fails with a permissions error</h3>
<p>On some systemd-based systems, non-root users do not have resource limit delegation permissions. This causes setting resource limits to fail.</p>
 <h3>Symptom</h3>
<p>Running a container with a resource limit options will fail with an error similar to the following:</p>

<p><b>--cpus</b>, <b>--cpu-period</b>, <b>--cpu-quota</b>, <b>--cpu-shares</b>:</p>

<pre>Error: OCI runtime error: crun: the requested cgroup controller `cpu` is not available
</pre>

<p><b>--cpuset-cpus</b>, <b>--cpuset-mems</b>:</p>

<pre>Error: OCI runtime error: crun: the requested cgroup controller `cpuset` is not available
</pre>

<p>This means that resource limit delegation is not enabled for the current user.</p>
 <h3>Solution</h3>
<p>You can verify whether resource limit delegation is enabled by running the following command:</p>

<pre>$ cat &quot;/sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers&quot;
</pre>

<p>Example output might be:</p>

<pre>memory pids
</pre>

<p>In the above example, <b>cpu</b> and <b>cpuset</b> are not listed, which means the current user does not have permission to set CPU or CPUSET limits.</p>

<p>If you want to enable CPU or CPUSET limit delegation for all users, you can create the file <b>/etc/systemd/system/user@.service.d/delegate.conf</b> with the contents:</p>

<pre>[Service]
Delegate=memory pids cpu cpuset
</pre>

<p>After logging out and logging back in, you should have permission to set CPU and CPUSET limits.</p>
 <h3>27) <b>exec</b> <b>container</b> <b>process</b> <b>'/bin/sh':</b> <b>Exec</b> <b>format</b> <b>error</b> (or another binary than <b>bin/sh</b>)</h3>
<p>This can happen when running a container from an image for another architecture than the one you are running on.</p>

<p>For example, if a remote repository only has, and thus send you, a <b>linux/arm64</b> <i>OS/ARCH</i> but you run on <b>linux/amd64</b> (as happened in https://github.com/openMF/community-app/issues/3323 due to https://github.com/timbru31/docker-ruby-node/issues/564).</p>
 <h3>28) <b>Error:</b> <b>failed</b> <b>to</b> <b>create</b> <b>sshClient:</b> <b>Connection</b> <b>to</b> <b>bastion</b> <b>host</b> <b>(ssh://user@host:22/run/user/.../podman/podman.sock)</b> <b>failed.:</b> <b>ssh:</b> <b>handshake</b> <b>failed:</b> <b>ssh:</b> <b>unable</b> <b>to</b> <b>authenticate,</b> <b>attempted</b> <b>methods</b> <b>[none</b> <b>publickey],</b> <b>no</b> <b>supported</b> <b>methods</b> <b>remain</b></h3>
<p>In some situations where the client is not on the same machine as where the podman daemon is running the client key could be using a cipher not supported by the host. This indicates an issue with one's SSH config. Until remedied using podman over ssh with a pre-shared key will be impossible.</p>
 <h3>Symptom</h3>
<p>The accepted ciphers per <b>/etc/crypto-policies/back-ends/openssh.config</b> are not one that was used to create the public/private key pair that was transferred over to the host for ssh authentication.</p>

<p>You can confirm this is the case by attempting to connect to the host via <b>podman-remote info</b> from the client and simultaneously on the host running <b>journalctl -f</b> and watching for the error <b>userauth_pubkey: key type ssh-rsa not in PubkeyAcceptedAlgorithms [preauth]</b>.</p>
 <h3>Solution</h3>
<p>Create a new key using a supported algorithm e.g. ecdsa:</p>

<pre>$ ssh-keygen -t ecdsa -f ~/.ssh/podman
</pre>

<p>Then copy the new id over:</p>

<pre>$ ssh-copy-id -i ~/.ssh/podman.pub user@host
</pre>

<p>And then re-add the connection (removing the old one if necessary):</p>

<pre>$ podman-remote system connection add myuser --identity ~/.ssh/podman ssh://user@host/run/user/1000/podman/podman.sock
</pre>

<p>And now this should work:</p>

<pre>$ podman-remote info
</pre>
 <h3>29) Rootless CNI networking fails in RHEL with Podman v2.2.1 to v3.0.1.</h3>
<p>A failure is encountered when trying to use networking on a rootless container in Podman v2.2.1 through v3.0.1 on RHEL. This error does not occur on other Linux distributions.</p>
 <h3>Symptom</h3>
<p>A rootless container is created using a CNI network, but the <b>podman run</b> command returns an error that an image must be built.</p>
 <h3>Solution</h3>
<p>In order to use a CNI network in a rootless container on RHEL, an Infra container image for CNI-in-slirp4netns must be created. The instructions for building the Infra container image can be found for v2.2.1 here, and for v3.0.1 here.</p>
 <h3>30) Container related firewall rules are lost after reloading firewalld</h3>
<p>Container network can't be reached after <b>firewall-cmd --reload</b> and <b>systemctl restart firewalld</b> Running <b>podman network reload</b> will fix it but it has to be done manually.</p>
 <h3>Symptom</h3>
<p>The firewall rules created by podman are lost when the firewall is reloaded.</p>
 <h3>Solution</h3>
<p>@ranjithrajaram has created a systemd-hook to fix this issue</p>

<p>1) For &quot;firewall-cmd --reload&quot;, create a systemd unit file with the following</p>

<pre>[Unit]
Description=firewalld reload hook - run a hook script on firewalld reload
Wants=dbus.service
After=dbus.service
[Service]
Type=simple
ExecStart=/bin/bash -c '/bin/busctl monitor --system --match &quot;interface=org.fedoraproject.FirewallD1,member=Reloaded&quot; --match &quot;interface=org.fedoraproject.FirewallD1,member=PropertiesChanged&quot; | while read -r line ; do podman network reload --all ; done'
[Install]
WantedBy=default.target
</pre>

<p>2) For &quot;systemctl restart firewalld&quot;, create a systemd unit file with the following</p>

<pre>[Unit]
Description=podman network reload
Wants=firewalld.service
After=firewalld.service
PartOf=firewalld.service
[Service]
Type=simple
RemainAfterExit=yes
ExecStart=/usr/bin/podman network reload --all
[Install]
WantedBy=default.target
</pre>

<p>However, If you use busctl monitor then you can't get machine-readable output on RHEL 8. Since it doesn't have <b>busctl -j</b> as mentioned here by @yrro.</p>

<p>For RHEL 8, you can use the following one-liner bash script.</p>

<pre>[Unit]
Description=Redo podman NAT rules after firewalld starts or reloads
Wants=dbus.service
After=dbus.service
Requires=firewalld.service
[Service]
Type=simple
ExecStart=/bin/bash -c &quot;dbus-monitor --profile --system 'type=signal,sender=org.freedesktop.DBus,path=/org/freedesktop/DBus,interface=org.freedesktop.DBus,member=NameAcquired,arg0=org.fedoraproject.FirewallD1' 'type=signal,path=/org/fedoraproject/FirewallD1,interface=org.fedoraproject.FirewallD1,member=Reloaded' | sed -u '/^#/d' | while read -r type timestamp serial sender destination path interface member _junk; do if [[ $type = '#'* ]]; then continue; elif [[ $interface = org.freedesktop.DBus &amp;&amp; $member = NameAcquired ]]; then echo 'firewalld started'; podman network reload --all; elif [[ $interface = org.fedoraproject.FirewallD1 &amp;&amp; $member = Reloaded ]]; then echo 'firewalld reloaded'; podman network reload --all; fi; done&quot;
Restart=Always
[Install]
WantedBy=default.target
</pre>

<p><b>busctl-monitor</b> is almost usable in RHEL 8, except that it always outputs two bogus events when it starts up, one of which is (in its only machine-readable format) indistinguishable from the <b>NameOwnerChanged</b> that you get when firewalld starts up. This means you would get an extra <b>podman network reload --all</b> when this unit starts.</p>

<p>Apart from this, you can use the following systemd service with the python3 code.</p>

<pre>[Unit]
Description=Redo podman NAT rules after firewalld starts or reloads
Wants=dbus.service
Requires=firewalld.service
After=dbus.service
[Service]
Type=simple
ExecStart=/usr/bin/python  /path/to/python/code/podman-redo-nat.py
Restart=always
[Install]
WantedBy=default.target
</pre>

<p>The code reloads podman network twice when you use <b>systemctl restart firewalld</b>.</p>

<pre>import dbus
from gi.repository import GLib
from dbus.mainloop.glib import DBusGMainLoop
import subprocess
import sys
# I'm a bit confused on the return values in the code
# Not sure if they are needed.
def reload_podman_network():
    try:
        subprocess.run([&quot;podman&quot;,&quot;network&quot;,&quot;reload&quot;,&quot;--all&quot;],timeout=90)
        # I'm not sure about this part
        sys.stdout.write(&quot;podman network reload done\n&quot;)
        sys.stdout.flush()
    except subprocess.TimeoutExpired as t:
        sys.stderr.write(f&quot;Podman reload failed due to Timeout {t}&quot;)
    except subprocess.CalledProcessError as e:
        sys.stderr.write(f&quot;Podman reload failed due to {e}&quot;)
    except Exception as e:
        sys.stderr.write(f&quot;Podman reload failed with an Unhandled Exception {e}&quot;)
    return False
def signal_handler(*args, **kwargs):
    if kwargs.get('member') == &quot;Reloaded&quot;:
        reload_podman_network()
    elif kwargs.get('member') == &quot;NameOwnerChanged&quot;:
        reload_podman_network()
    else:
        return None
    return None
def signal_listener():
    try:
        DBusGMainLoop(set_as_default=True)# Define the loop.
        loop = GLib.MainLoop()
        system_bus = dbus.SystemBus()
        # Listens to systemctl restart firewalld with a filter added, will cause podman network to be reloaded twice
        system_bus.add_signal_receiver(signal_handler,dbus_interface='org.freedesktop.DBus',arg0='org.fedoraproject.FirewallD1',member_keyword='member')
        # Listens to firewall-cmd --reload
        system_bus.add_signal_receiver(signal_handler,dbus_interface='org.fedoraproject.FirewallD1',signal_name='Reloaded',member_keyword='member')
        loop.run()
    except KeyboardInterrupt:
        loop.quit()
        sys.exit(0)
    except Exception as e:
        loop.quit()
        sys.stderr.write(f&quot;Error occurred {e}&quot;)
        sys.exit(1)
if __name__ == &quot;__main__&quot;:
    signal_listener()
</pre>
 <h3>31) Podman run fails with <b>ERRO[0000]</b> <b>XDG_RUNTIME_DIR</b> <b>directory</b> <b>/run/user/0</b> <b>is</b> <b>not</b> <b>owned</b> <b>by</b> <b>the</b> <b>current</b> <b>user</b> or <b>Error:</b> <b>creating</b> <b>tmpdir:</b> <b>mkdir</b> <b>/run/user/1000:</b> <b>permission</b> <b>denied</b>.</h3>
<p>A failure is encountered when performing <b>podman run</b> with a warning <b>XDG_RUNTIME_DIR is pointing to a path which is not writable. Most likely podman will fail.</b></p>
 <h3>Symptom</h3>
<p>A rootless container is being invoked with cgroup configuration as <b>cgroupv2</b> for user with missing or invalid <b>systemd session</b>.</p>

<p>Example cases</p>

<pre># su user1 -c 'podman images'
ERRO[0000] XDG_RUNTIME_DIR directory &quot;/run/user/0&quot; is not owned by the current user
</pre>

<pre># su - user1 -c 'podman images'
Error: creating tmpdir: mkdir /run/user/1000: permission denied
</pre>
 <h3>Solution</h3>
<p>Podman expects a valid login session for the <b>rootless+cgroupv2</b> use-case. Podman execution is expected to fail if the login session is not present. In most cases, podman will figure out a solution on its own but if <b>XDG_RUNTIME_DIR</b> is pointing to a path that is not writable execution will most likely fail. Typical scenarios of such cases are seen when users are trying to use Podman with <b>su - &lt;user&gt; -c '&lt;podman-command&gt;'</b>, or <b>sudo -l</b> and badly configured systemd session.</p>

<p>Alternatives:</p>
<ul> <li>Execute Podman via <b>systemd-run</b> that will first start a systemd login session:  <pre>  $ sudo systemd-run --machine=username@ --quiet --user --collect --pipe --wait podman run --rm docker.io/library/alpine echo hello
    </pre>  </li> <li>Start an interactive shell in a systemd login session with the command <b>machinectl shell &lt;username&gt;@</b> and then run Podman  <pre>  $ sudo -i
  # machinectl shell username@
  Connected to the local host. Press ^] three times within 1s to exit session.
  $ podman run --rm docker.io/library/alpine echo hello
    </pre>  </li> <li>Start a new systemd login session by logging in with <b>ssh</b> i.e. <b>ssh &lt;username&gt;@localhost</b> and then run Podman.</li> <li>Before invoking Podman command create a valid login session for your rootless user using <b>loginctl enable-linger &lt;username&gt;</b>  </li>
</ul> <h3>32) 127.0.0.1:7777 port already bound</h3>
<p>After deleting a VM on macOS, the initialization of subsequent VMs fails.</p>
 <h3>Symptom</h3>
<p>After deleting a client VM on macOS via <b>podman machine stop</b> &amp;&amp; <b>podman machine rm</b>, attempting to <b>podman machine init</b> a new client VM leads to an error with the 127.0.0.1:7777 port already bound.</p>
 <h3>Solution</h3>
<p>You will need to remove the hanging gv-proxy process bound to the port in question. For example, if the port mentioned in the error message is 127.0.0.1:7777, you can use the command <b>kill -9 $(lsof -i:7777)</b> in order to identify and remove the hanging process which prevents you from starting a new VM on that default port.</p>
 <h3>33) The sshd process fails to run inside of the container.</h3> <h3>Symptom</h3>
<p>The sshd process running inside the container fails with the error &quot;Error writing /proc/self/loginuid&quot;.</p>
 <h3>Solution</h3>
<p>If the <b>/proc/self/loginuid</b> file is already initialized then the <b>CAP_AUDIT_CONTROL</b> capability is required to override it.</p>

<p>This happens when running Podman from a user session since the <b>/proc/self/loginuid</b> file is already initialized. The solution is to run Podman from a system service, either using the Podman service, and then using podman -remote to start the container or simply by running something like <b>systemd-run podman run ...</b>. In this case the container will only need <b>CAP_AUDIT_WRITE</b>.</p>
 <h3>34) Container creates a file that is not owned by the user's regular UID</h3>
<p>After running a container with rootless Podman, the non-root user sees a numerical UID and GID instead of a username and groupname.</p>
 <h3>Symptom</h3>
<p>When listing file permissions with <b>ls -l</b> on the host in a directory that was passed as <b>--volume /some/dir</b> to <b>podman run</b>, the UID and GID are displayed rather than the corresponding username and groupname. The UID and GID numbers displayed are from the user's subordinate UID and GID ranges on the host system.</p>

<p>An example</p>

<pre>$ mkdir dir1
$ chmod 777 dir1
$ podman run --rm -v ./dir1:/dir1:Z   
             --user 2003:2003   
             docker.io/library/ubuntu bash -c &quot;touch /dir1/a; chmod 600 /dir1/a&quot;
$ ls -l dir1/a
-rw-------. 1 102002 102002 0 Jan 19 19:35 dir1/a
$ less dir1/a
less: dir1/a: Permission denied
</pre>
 <h3>Solution</h3>
<p>If you want to read, chown, or remove such a file, enter a user namespace. Instead of running commands such as <b>less dir1/a</b> or <b>rm dir1/a</b>, you need to prepend the command-line with <b>podman unshare</b>, i.e., <b>podman unshare less dir1/a</b> or <b>podman unshare rm dir1/a</b>. To change the ownership of the file <b>dir1/a</b> to your regular user's UID and GID, run <b>podman unshare chown 0:0 dir1/a</b>. A file having the ownership <b>0:0</b> in the user namespace is owned by the regular user on the host. To use Bash features, such as variable expansion and globbing, you need to wrap the command with <b>bash -c</b>, e.g. <b>podman unshare bash -c 'ls $HOME/dir1/a*'</b>.</p>

<p>Would it have been possible to run Podman in another way so that your regular user would have become the owner of the file? Yes, you can use the option <b>--userns keep-id:uid=$uid,gid=$gid</b> to change how UIDs and GIDs are mapped between the container and the host. Let's try it out.</p>

<p>In the example above <b>ls -l</b> shows the UID 102002 and GID 102002. Set shell variables</p>

<pre>$ uid_from_ls=102002
$ gid_from_ls=102002
</pre>

<p>Set shell variables to the lowest subordinate UID and GID</p>

<pre>$ lowest_subuid=$(podman info --format &quot;{{ (index .Host.IDMappings.UIDMap 1).HostID }}&quot;)
$ lowest_subgid=$(podman info --format &quot;{{ (index .Host.IDMappings.GIDMap 1).HostID }}&quot;)
</pre>

<p>Compute the UID and GID inside the container that map to the owner of the created file on the host.</p>

<pre>$ uid=$(( $uid_from_ls - $lowest_subuid + 1))
$ gid=$(( $gid_from_ls - $lowest_subgid + 1))
</pre>

<p>(In the computation it was assumed that there is only one subuid range and one subgid range)</p>

<pre>$ echo $uid
2003
$ echo $gid
2003
</pre>

<p>The computation shows that the UID is <b>2003</b> and the GID is <b>2003</b> inside the container. This comes as no surprise as this is what was specified before with <b>--user=2003:2003</b>, but the same computation could be used whenever a username is specified or the <b>--user</b> option is not used.</p>

<p>Run the container again but now with UIDs and GIDs mapped</p>

<pre>$ mkdir dir1
$ chmod 777 dir1
$ podman run --rm
  -v ./dir1:/dir1:Z   
  --user $uid:$gid   
  --userns keep-id:uid=$uid,gid=$gid   
     docker.io/library/ubuntu bash -c &quot;touch /dir1/a; chmod 600 /dir1/a&quot;
$ id -u
tester
$ id -g
tester
$ ls -l dir1/a
-rw-------. 1 tester tester 0 Jan 19 20:31 dir1/a
$
</pre>

<p>In this example the <b>--user</b> option specified a rootless user in the container. As the rootless user could also have been specified in the container image, e.g.</p>

<pre>$ podman image inspect --format &quot;user: {{.User}}&quot; IMAGE
user: hpc
</pre>

<p>the same problem could also occur even without specifying <b>--user</b>.</p>

<p>Another variant of the same problem could occur when using <b>--user=root:root</b> (the default), but where the root user creates non-root owned files in some way (e.g by creating them themselves, or switching the effective UID to a rootless user and then creates files).</p>

<p>See also the troubleshooting tip:</p>

<p>⟨#39-podman-run-fails-with-error-unrecognized-namespace-mode-keep-iduid1000gid1000-passed⟩</p>
 <h3>35) Passed-in devices or files can't be accessed in rootless container (UID/GID mapping problem)</h3>
<p>As a non-root user you have access rights to devices, files and directories that you want to pass into a rootless container with <b>--device=...</b>, <b>--volume=...</b> or <b>--mount=..</b>.</p>

<p>Podman by default maps a non-root user inside a container to one of the user's subordinate UIDs and subordinate GIDs on the host. When the container user tries to access a file, a &quot;Permission denied&quot; error could occur because the container user does not have the permissions of the regular user of the host.</p>
 <h3>Symptom</h3>
<dl> 
<dt>•</dt> 
<dd>Any access inside the container is rejected with &quot;Permission denied&quot; for files, directories or devices passed in to the container with <b>--device=..</b>,<b>--volume=..</b> or <b>--mount=..</b>, e.g.  <pre>$ mkdir dir1
$ chmod 700 dir1
$ podman run --rm -v ./dir1:/dir1:Z   
             --user 2003:2003   
             docker.io/library/ubuntu ls /dir1
ls: cannot open directory '/dir1': Permission denied
    </pre>  </dd>
</dl> <h3>Solution</h3>
<p>We follow essentially the same solution as in the previous troubleshooting tip:</p>

<p>⟨#34-container-creates-a-file-that-is-not-owned-by-the-users-regular-uid⟩</p>

<p>but for this problem the container UID and GID can't be as easily computed by mere addition and subtraction.</p>

<p>In other words, it might be more challenging to find out the UID and the GID inside the container that we want to map to the regular user on the host.</p>

<p>If the <b>--user</b> option is used together with a numerical UID and GID to specify a rootless user, we already know the answer.</p>

<p>If the <b>--user</b> option is used together with a username and groupname, we could look up the UID and GID in the file <b>/etc/passwd</b> of the container.</p>

<p>If the container user is not set via <b>--user</b> but instead from the container image, we could inspect the container image</p>

<pre>$ podman image inspect --format &quot;user: {{.User}}&quot; IMAGE
user: hpc
</pre>

<p>and then look it up in <b>/etc/passwd</b> of the container.</p>

<p>If the problem occurs in a container that is started to run as root but later switches to an effictive UID of a rootless user, it might be less straightforward to find out the UID and the GID. Reading the <b>Containerfile</b>, <b>Dockerfile</b> or the <b>/etc/passwd</b> could give a clue.</p>

<p>To run the container with the rootless container UID and GID mapped to the user's regular UID and GID on the host follow these steps:</p>

<p>Set the <b>uid</b> and <b>gid</b> shell variables in a Bash shell to the UID and GID of the user that will be running inside the container, e.g.</p>

<pre>$ uid=2003
$ gid=2003
</pre>

<p>and run</p>

<pre>$ mkdir dir1
$ echo hello &gt; dir1/file.txt
$ chmod 700 dir1/file.txt
$ podman run --rm   
  -v ./dir1:/dir1:Z   
  --user $uid:$gid   
  --userns keep-id:uid=$uid,gid=$gid   
  docker.io/library/alpine cat /dir1/file.txt
hello
</pre>

<p>See also the troubleshooting tip:</p>

<p>⟨#39-podman-run-fails-with-error-unrecognized-namespace-mode-keep-iduid1000gid1000-passed⟩</p>
 <h3>36) Images in the additional stores can be deleted even if there are containers using them</h3>
<p>When an image in an additional store is used, it is not locked thus it can be deleted even if there are containers using it.</p>
 <h3>Symptom</h3>
<p>WARN[0000] Can't stat lower layer &quot;/var/lib/containers/storage/overlay/l/7HS76F2P5N73FDUKUQAOJA3WI5&quot; because it does not exist. Going through storage to recreate the missing symlinks.</p>
 <h3>Solution</h3>
<p>It is the user responsibility to make sure images in an additional store are not deleted while being used by containers in another store.</p>
 <h3>37) Syncing bugfixes for podman-remote or setups using Podman API</h3>
<p>After upgrading Podman to a newer version an issue with the earlier version of Podman still presents itself while using podman-remote.</p>
 <h3>Symptom</h3>
<p>While running podman remote commands with the most updated Podman, issues that were fixed in a prior version of Podman can arise either on the Podman client side or the Podman server side.</p>
 <h3>Solution</h3>
<p>When upgrading Podman to a particular version for the required fixes, users often make the mistake of only upgrading the Podman client. However, suppose a setup uses <b>podman-remote</b> or uses a client that communicates with the Podman server on a remote machine via the REST API. In that case, it is required to upgrade both the Podman client and the Podman server running on the remote machine. Both the Podman client and server must be upgraded to the same version.</p>

<p>Example: If a particular bug was fixed in <b>v4.1.0</b> then the Podman client must have version <b>v4.1.0</b> as well the Podman server must have version <b>v4.1.0</b>.</p>
 <h3>38) Unexpected carriage returns are outputted on the terminal</h3>
<p>When using the <b>--tty</b> (<b>-t</b>) flag, unexpected carriage returns are outputted on the terminal.</p>
 <h3>Symptom</h3>
<p>The container program prints a newline (<b>\n</b>) but the terminal outputs a carriage return and a newline (<b>\r\n</b>).</p>

<pre>$ podman run --rm -t fedora echo abc | od -c
0000000   a   b   c  \r  \n
0000005
</pre>

<p>When run directly on the host, the result is as expected.</p>

<pre>$ echo abc | od -c
0000000   a   b   c  \n
0000004
</pre>

<p>Extra carriage returns can also shift the prompt to the right.</p>

<pre>$ podman run --rm -t fedora sh -c &quot;echo 1; echo 2; echo 3&quot; | cat -A
1^M$
    2^M$
        3^M$
            $
</pre>
 <h3>Solution</h3>
<p>Run Podman without the <b>--tty</b> (<b>-t</b>) flag.</p>

<pre>$ podman run --rm fedora echo abc | od -c
0000000   a   b   c  \n
0000004
</pre>

<p>The <b>--tty</b> (<b>-t</b>) flag should only be used when the program requires user interaction in the termainal, for instance expecting the user to type an answer to a question.</p>

<p>Where does the extra carriage return <b>\r</b> come from?</p>

<p>The extra <b>\r</b> is not outputted by Podman but by the terminal. In fact, a reconfiguration of the terminal can make the extra <b>\r</b> go away.</p>

<pre>$ podman run --rm -t fedora /bin/sh -c &quot;stty -onlcr &amp;&amp; echo abc&quot; | od -c
0000000   a   b   c  \n
0000004
</pre>
 <h3>39) Podman run fails with Error: unrecognized namespace mode keep-id:uid=1000,gid=1000 passed</h3>
<p>Podman 4.3.0 introduced the options <i>uid</i> and <i>gid</i> that can be given to <b>--userns keep-id</b> which are not recognized by older versions of Podman.</p>
 <h3>Symptom</h3>
<p>When using a Podman version older than 4.3.0, the options <i>uid</i> and <i>gid</i> are not recognized, and an &quot;unrecognized namespace mode&quot; error is raised.</p>

<pre>$ uid=1000
$ gid=1000
$ podman run --rm
  --user $uid:$gid   
  --userns keep-id:uid=$uid,gid=$gid   
     docker.io/library/ubuntu /bin/cat /proc/self/uid_map
Error: unrecognized namespace mode keep-id:uid=1000,gid=1000 passed
$
</pre>
 <h3>Solution</h3>
<p>Use <b>--uidmap</b> and <b>--gidmap</b> options to describe the same UID and GID mapping.</p>

<p>Run</p>

<pre>$ uid=1000
$ gid=1000
$ subuidSize=$(( $(podman info --format &quot;{{ range   
   .Host.IDMappings.UIDMap }}+{{.Size }}{{end }}&quot; ) - 1 ))
$ subgidSize=$(( $(podman info --format &quot;{{ range   
   .Host.IDMappings.GIDMap }}+{{.Size }}{{end }}&quot; ) - 1 ))
$ podman run --rm   
  --user $uid:$gid   
  --uidmap 0:1:$uid   
  --uidmap $uid:0:1   
  --uidmap $(($uid+1)):$(($uid+1)):$(($subuidSize-$uid))   
  --gidmap 0:1:$gid   
  --gidmap $gid:0:1   
  --gidmap $(($gid+1)):$(($gid+1)):$(($subgidSize-$gid))   
     docker.io/library/ubuntu /bin/cat /proc/self/uid_map
         0          1       1000
      1000          0          1
      1001       1001      64536
</pre>

<p>which uses the same UID and GID mapping as when specifying <b>--userns keep-id:uid=$uid,gid=$gid</b> with Podman 4.3.0 (or greater)</p>

<pre>$ uid=1000
$ gid=1000
$ podman run --rm   
  --user $uid:$gid   
  --userns keep-id:uid=$uid,gid=$gid   
     docker.io/library/ubuntu /bin/cat /proc/self/uid_map
         0          1       1000
      1000          0          1
      1001       1001      64536
</pre>

<p>Replace <b>/bin/cat /proc/self/uid_map</b> with <b>/bin/cat /proc/self/gid_map</b> to show the GID mapping.</p>
 <h3>40) Podman fails to find expected image with error locating pulled image , image not known</h3>
<p>When trying to do a Podman command that pulls an image from local storage or a remote repository, an error is raised saying &quot;image not known&quot; or &quot;error locating pulled image&quot;. Even though the image had been verified before the Podman command was invoked.</p>
 <h3>Symptom</h3>
<p>After verifying that an image is in place either locally or on a remote repository, a Podman command referencing that image will fail in a manner like:</p>

<pre># ls Containerfile
FROM registry.access.redhat.com/ubi8-minimal:latest
MAINTAINER Podman Community
USER root
# podman build .
STEP 1/2: FROM registry.access.redhat.com/ubi8-minimal
Trying to pull registry.access.redhat.com/ubi8-minimal:latest...
Getting image source signatures
Checking if image destination supports signatures
Copying blob a6577091999b done
Copying config abb1ba1bce done
Writing manifest to image destination
Storing signatures
Error: error creating build container: error locating pulled image &quot;registry.access.redhat.com/ubi8-minimal:latest&quot; name in containers storage: registry.access.redhat.com/ubi8-minimal:latest: image not known
</pre>
 <h3>Solution</h3>
<p>The general cause for this is a timing issue. To make Podman commands as efficient as possible, read and write locks are only established for critical sections within the code. When pulling an image from a repository, a copy of that image is first written to local storage using a write lock. This lock is released before the image is then acquired/read. If another process does a harmful command such as <b>podman system prune --all</b> or <b>podman system reset</b> or <b>podman rmi --all</b>, between the time the image is written and before the first process can acquire it, this type of <b>image not known</b> error can arise.</p>

<p>The maintainers of Podman have considered heavier-duty locks to close this timing window. However, the slowdown that all Podman commands would encounter was not considered worth the cost of completely closing this small timing window.</p>
 <h3>41) A podman build step with <b>--mount=type=secret</b> fails with operation not permitted</h3>
<p>Executing a step in a <b>Dockerfile</b>/<b>Containerfile</b> which mounts secrets using <b>--mount=type=secret</b> fails with &quot;operation not permitted&quot; when running on a host filesystem mounted with <b>nosuid</b> and when using the <b>runc</b> runtime.</p>
 <h3>Symptom</h3>
<p>A <b>RUN</b> line in the <b>Dockerfile</b>/<b>Containerfile</b> contains a secret mount such as <b>--mount=type=secret,id=MY_USER,target=/etc/dnf/vars/MY_USER</b>. When running <b>podman build</b> the process fails with an error message like:</p>

<pre>STEP 3/13: RUN --mount=type=secret,id=MY_USER,target=/etc/dnf/vars/MY_USER     --mount=type=secret,id=MY_USER,target=/etc/dnf/vars/MY_USER     ...: time=&quot;2023-06-13T18:04:59+02:00&quot; level=error msg=&quot;runc create failed: unable to start container process: error during container init: error mounting \&quot;/var/tmp/buildah2251989386/mnt/buildah-bind-target-11\&quot; to rootfs at \&quot;/etc/dnf/vars/MY_USER\&quot;: mount /var/tmp/buildah2251989386/mnt/buildah-bind-target-11:/etc/dnf/vars/MY_USER (via /proc/self/fd/7), flags: 0x1021: operation not permitted&quot;
: exit status 1
ERRO[0002] did not get container create message from subprocess: EOF
</pre>
 <h3>Solution</h3>
<ul> <li>Install <b>crun</b>, e.g. with <b>dnf install crun</b>.</li> <li>Use the <b>crun</b> runtime by passing <b>--runtime /usr/bin/crun</b> to <b>podman build</b>.  </li>
</ul>
<p>See also Buildah issue 4228 for a full discussion of the problem.</p>
 <h3>42) podman-in-podman builds that are file I/0 intensive are very slow</h3>
<p>When using the <b>overlay</b> storage driver to do a nested <b>podman build</b> inside a running container, file I/O operations such as <b>COPY</b> of a large amount of data is very slow or can hang completely.</p>
 <h3>Symptom</h3>
<p>Using the default <b>overlay</b> storage driver, a <b>COPY</b>, <b>ADD</b>, or an I/O intensive <b>RUN</b> line in a <b>Containerfile</b> that is run inside another container is very slow or hangs completely when running a <b>podman build</b> inside the running parent container.</p>
 <h3>Solution</h3>
<p>This could be caused by the child container using <b>fuse-overlayfs</b> for writing to <b>/var/lib/containers/storage</b>. Writes can be slow with <b>fuse-overlayfs</b>. The solution is to use the native <b>overlay</b> filesystem by using a local directory on the host system as a volume to <b>/var/lib/containers/storage</b> like so: <b>podman run --privileged --rm -it -v ./nested_storage:/var/lib/containers/storage parent:latest</b>. Ensure that the base image of <b>parent:latest</b> in this example has no contents in <b>/var/lib/containers/storage</b> in the image itself for this to work. Once using the native volume, the nested container should not fall back to <b>fuse-overlayfs</b> to write files and the nested build will complete much faster.</p>

<p>If you don't have access to the parent run process, such as in a CI environment, then the second option is to change the storage driver to <b>vfs</b> in the parent image by changing changing this line in your <b>storage.conf</b> file: <b>driver = &quot;vfs&quot;</b>. You may have to run <b>podman system reset</b> for this to take effect. You know it's changed when <b>podman info |grep graphDriverName</b> outputs <b>graphDriverName: vfs</b>. This method is slower performance than using the volume method above but is significantly faster than <b>fuse-overlayfs</b></p>
 <h3>43) <b>podman</b> <b>run</b> <b>--userns=auto</b> fails with Error: creating container storage: not enough unused IDs in user namespace</h3>
<p>Using <b>--userns=auto</b> when creating new containers does not work as long as any containers exist that were created with <b>--userns=keep-id</b> or <b>--userns=nomap</b></p>
 <h3>Symptom</h3>
<dl> 
<dt> 1.</dt> 
<dd>Run with <b>--userns=auto</b> <b></b> <b>$ podman run --rm -d --userns=auto alpine sleep 3600</b> <b></b> The command succeeds.</dd> 
<dt> 2.</dt> 
<dd>Run with <b>--userns=auto</b> <b></b> <b>$ podman run --rm -d --userns=auto alpine sleep 3600</b> <b></b> The command succeeds.</dd> 
<dt> 3.</dt> 
<dd>Run with <b>--userns=keep-id</b> <b></b> <b>$ podman run --rm -d --userns=keep-id alpine sleep 3600</b> <b></b> The command succeeds.</dd> 
<dt> 4.</dt> 
<dd>Run with <b>--userns=auto</b> <b></b> <b>$ podman run --rm -d --userns=auto alpine sleep 3600</b> <b></b> The command fails with the error message <b></b> <b>Error: creating container storage: not enough unused IDs in user namespace</b> <b></b>  </dd>
</dl> <h3>Solution</h3>
<p>Any existing containers that were created using <b>--userns=keep-id</b> or <b>--userns=nomap</b> must first be deleted before any new container can be created with <b>--userns=auto</b></p>
 <h3>44) <b>sudo</b> <b>podman</b> <b>run</b> <b>--userns=auto</b> fails with <b>Cannot</b> <b>find</b> <b>mappings</b> <b>for</b> <b>user</b> <b>containers</b> <b></b></h3>
<p>When rootful podman is invoked with <b>--userns=auto</b>, podman needs to pick subranges of subuids and subgids for the user namespace of the container. Rootful podman ensures that the subuid and subgid ranges for such containers do not overlap, but how can rootful podman prevent other tools from accidentally using these IDs?</p>

<p>It's not possible to block other tools that are running as root from using these IDs, but such tools would normally not use subuids and subgids that have already been assigned to a user in <i>/etc/subuid</i> and <i>/etc/subgid</i>.</p>

<p>The username <i>containers</i> on the host has a special function for rootful Podman. Rootful podman uses the subuids and subgids of the user <i>containers</i> when running <b>--userns=auto</b> containers. The user <i>containers</i> has no need for these subuids and subgids because no processes should be started as the user <i>containers</i>. In other words, the user <i>containers</i> is a special user that only exists on the system to reserve <i>subuids</i> and <i>subgids</i> for rootful podman.</p>

<p><i>containers</i> is the default username but it can be changed by setting the option <b>root-auto-userns-user</b> in the file <i>/etc/containers/storage.conf</i></p>
 <h3>Symptom</h3>
<p>Run rootful podman with <b>--userns=auto</b></p>

<pre>sudo podman run --rm --userns=auto alpine echo hello
</pre>

<p>The command fails with the error message:</p>

<pre>ERRO[0000] Cannot find mappings for user &quot;containers&quot;: no subuid ranges found for user &quot;containers&quot; in /etc/subuid
Error: creating container storage: not enough unused IDs in user namespace
</pre>

<p>The files <i>/etc/subuid</i> and <i>/etc/subgid</i> do not have any lines that start with <b>containers:</b></p>
 <h3>Solution</h3>
<p>Add subuid and subgid ranges for the user <i>containers</i> in <i>/etc/subuid</i> and <i>/etc/subgid</i> or provide such ranges with <i>/etc/nsswitch.conf</i>. For details, see subid(5).</p>

<p>The following steps create the user <i>containers</i> and assigns big subuid and subgid ranges to it:</p>
<dl> 
<dt> 1.</dt> 
<dd>Create the user <i>containers</i> <b></b> <b>sudo useradd --comment &quot;Helper user to reserve subuids and subgids for Podman&quot;</b> <br/> <b> --no-create-home</b> <br/> <b> --shell /usr/sbin/nologin</b> <br/> <b> containers</b> <b></b></dd> 
<dt> 2.</dt> 
<dd>Check the subuid and subgid ranges of the user <i>containers</i> <b></b> <b>$ grep ^containers: /etc/subuid</b> <b>containers:720896:65536</b> <b>$ grep ^containers: /etc/subgid</b> <b>containers:720896:65536</b> <b></b> By default <b>useradd</b> assigns 65536 subuids and 65536 subgids to a new user. Typically you would like the reserved pool to be bigger than that. The bigger the size, the more containers could be started with <b>sudo podman run --userns=auto ...</b></dd> 
<dt> 3.</dt> 
<dd>Edit the line for the user <i>containers</i> in the files <i>/etc/subuid</i> and <i>/etc/subgid</i> to make the ranges bigger. Ensure that the subuid range of the user <i>containers</i> do not overlap with any other subuid ranges in the files <i>/etc/subuid</i>. Ensure that the subgid range of the user <i>containers</i> do not overlap with any other subgid ranges in the files <i>/etc/subgid</i>.  </dd>
</dl>
<p>Test the echo command again</p>

<pre>sudo podman run --rm --userns=auto alpine echo hello
</pre>

<p>The command succeeds and prints <b>hello</b></p>
 <h3>45) Podman fails with <b>lsetxattr(label=system_u:object_r:container_file_t:s0)</b> <b>/dir:</b> <b>operation</b> <b>not</b> <b>permitted</b></h3>
<p>Strict file permissions prevent Podman from modifying SELinux context file labels in a bind-mounted directory. The error might also occur when using bind-mounted directories that reside on file systems that do not support XATTR (such as old versions of NFS).</p>
 <h3>Symptom</h3>
<dl> 
<dt> 1.</dt> 
<dd>Create a directory owned by root <b></b> <b>sudo mkdir /var/test</b> <b></b></dd> 
<dt> 2.</dt> 
<dd>Give everyone read access to the directory <b></b> <b>sudo chmod 755 /var/test</b> <b></b></dd> 
<dt> 3.</dt> 
<dd>Run <b>ls</b> directly on the host <b></b> <b>ls /var/test</b> <b></b> The command succeeds.</dd> 
<dt> 4.</dt> 
<dd>Run rootless podman with the directory bind-mounted. Set <b>z</b> as volume option. <b></b> <b>podman run --rm -v /var/test:/dir:z fedora ls /dir</b> <b></b> The command fails with the following error message: <b></b> <b>Error: lsetxattr(label=system_u:object_r:container_file_t:s0) /var/test: operation not permitted</b> <b></b> The error is expected because the unprivileged user does not have the privileges to modify the SELinux context of the directory <b>/var/test</b></dd> 
<dt> 5.</dt> 
<dd>Repeat the previous command but remove the volume option <b></b> <b>podman run --rm -v /var/test:/dir fedora ls /dir</b> <b></b> The command is blocked by SELinux and fails with the following error message: <b></b> <b>ls: cannot open directory '/dir': Permission denied</b> <b></b>  </dd>
</dl>
<p>Note, access to the bind-mounted directory depends on SELinux rules. For example, bind-mounting the directory <b>/usr/share</b> succeeds even though the user does not have write permissions to the directory. The following command succeeds:</p>

<pre>podman run --rm -v /usr/share:/dir fedora ls /dir
</pre>
 <h3>Solution</h3>
<p>Alternative 1</p>

<p>Use the <b>O</b> flag to mount the directory from the host as a temporary storage using the overlay file system.</p>

<pre>podman run --rm -v /var/test:/dir:O fedora ls /dir
</pre>

<p>Modifications to the mount point are destroyed when the container finishes executing, similar to a tmpfs mount point being unmounted.</p>

<p>The following command succeeds:</p>

<pre>podman run --rm -v /var/test:/dir:O fedora touch /dir/file
</pre>

<p>The command <b>touch</b> creates the file but the file is discarded when the container finishes.</p>

<p>Alternative 2</p>

<p>If the directory <b>/var/test</b> resides on a file system that supports XATTR, set a directory SELinux context that corresponds to the podman volume flag <b>:z</b></p>

<pre>sudo chcon -R system_u:object_r:container_file_t:s0 /var/test
</pre>

<p>The following command now succeeds</p>

<pre>podman run --rm -v /var/test:/dir ls /dir
</pre>

<p>Alternative 3</p>

<p>Modify the default SELinux context configuration for the directory <b>/var/test</b> with the command</p>

<pre>sudo semanage fcontext -a -s system_u -t container_file_t &quot;/var/test(/.*)?&quot;
</pre>

<p>Change the SElinux contexts recursively for files and directories under <b>/var/test</b> to match the new configuration</p>

<pre>sudo restorecon -R -F -v /var/test
</pre>

<p>Alternative 4</p>

<p>Add the option <b>--security-opt label=disable</b> to disable SELinux for the Podman command.</p>

<pre>podman run --rm --security-opt label=disable -v /var/test:/dir fedora ls /dir
</pre>

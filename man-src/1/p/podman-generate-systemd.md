---
title: "podman-generate-systemd(1)"
name: "podman-generate-systemd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-generate-systemd/"
description: "podman-generate-systemd – [DEPRECATED] Generate systemd unit file(s) for a container or pod"
---

<p>podman-generate-systemd – [DEPRECATED] Generate systemd unit file(s) for a container or pod</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman generate systemd [options] container|pod</code></pre><h2>DESCRIPTION</h2>
<p>DEPRECATED: Note: <b>podman generate systemd</b> is deprecated. We recommend using [Quadlet] files when running Podman containers or pods under systemd. There are no plans to remove the command. It will receive urgent bug fixes but no new features.</p>

<p><b>podman generate systemd</b> creates a systemd unit file that can be used to control a container or pod. By default, the command prints the content of the unit files to stdout.</p>

<p>Generating unit files for a pod requires the pod to be created with an infra container (see <b>--infra=true</b>). An infra container runs across the entire lifespan of a pod and is hence required for systemd to manage the life cycle of the pod's main unit.</p>
<ul> <li>Note: When using this command with the remote client, including Mac and Windows (excluding WSL2) machines, place the generated units on the remote system. Moreover, make sure that the <b>XDG_RUNTIME_DIR</b> environment variable is set. If unset, set it via <b>export XDG_RUNTIME_DIR=/run/user/$(id -u)</b>._</li> <li>Note: The generated <b>podman run</b> command contains an <b>--sdnotify</b> option with the value taken from the container. If the container does not have any explicitly set value or the value is set to <b>ignore</b>, the value <b>conmon</b> is used. The reason for overriding the default value <b>container</b> is that almost no container workloads send notify messages. Systemd waits for a ready message that never comes, if the value <b>container</b> is used for a container that does not send notify messages. The use of the default value might have been unintentional by the user, therefore the overridden default value._  </li>
</ul> <h3>Kubernetes Integration</h3>
<p>A Kubernetes YAML can be executed in systemd via the <b>podman-kube@.service</b> systemd template. The template's argument is the path to the YAML file. Given a <b>workload.yaml</b> file in the home directory, it can be executed as follows:</p>

<pre>$ escaped=$(systemd-escape ~/workload.yaml)
$ systemctl --user start podman-kube@$escaped.service
$ systemctl --user is-active podman-kube@$escaped.service
active
</pre>
 <h2>OPTIONS</h2> <h3><b>--after</b>=<i>dependency_name</i></h3>
<p>Add the systemd unit after (<b>After=</b>) option, that ordering dependencies between the list of dependencies and this service. This option may be specified more than once.</p>

<p>User-defined dependencies are appended to the generated unit file, but any existing options needed or defined by default (e.g., <b>online.target</b>) are <b>not</b> removed or overridden.</p>
 <h3><b>--container-prefix</b>=<i>prefix</i></h3>
<p>Set the systemd unit name prefix for containers. The default is <i>container</i>.</p>
 <h3><b>--env</b>, <b>-e</b>=<i>env</i></h3>
<p>Set environment variables to the systemd unit files.</p>

<p>If an environment variable is specified without a value, Podman checks the host environment for a value and sets the variable only if it is set on the host. As a special case, if an environment variable ending in <b>*</b> is specified without a value, Podman searches the host environment for variables starting with the prefix and adds those variables to the systemd unit files.</p>
 <h3><b>--files</b>, <b>-f</b></h3>
<p>Generate files instead of printing to stdout. The generated files are named {container,pod}-{ID,name}.service and are placed in the current working directory.</p>

<p>Note: On a system with SELinux enabled, the generated files inherits contexts from the current working directory. Depending on the SELinux setup, changes to the generated files using <b>restorecon</b>, <b>chcon</b>, or <b>semanage</b> may be required to allow systemd to access these files. Alternatively, use the <b>-Z</b> option when running <b>mv</b> or <b>cp</b>.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Print the created units in the specified format (json). If <b>--files</b> is specified, the paths to the created files are printed instead of the unit content.</p>
 <h3><b>--name</b>, <b>-n</b></h3>
<p>Use the name of the container for the start, stop, and description in the unit file</p>
 <h3><b>--new</b></h3>
<p>This option yields unit files that do not expect containers and pods to exist. Instead, new containers and pods are created based on their configuration files. The unit files are created best effort and may need further editing; please review the generated files carefully before using them in production.</p>

<p>Note that <b>--new</b> only works on containers and pods created directly via Podman (i.e., <b>podman [container] {create,run}</b> or <b>podman pod create</b>). It does not work on containers or pods created via the REST API or via <b>podman kube play</b>. For <b>podman kube play</b>, use the <b>podman-kube@.service</b> systemd template instead.</p>
 <h3><b>--no-header</b></h3>
<p>Do not generate the header including meta data such as the Podman version and the timestamp.</p>
 <h3><b>--pod-prefix</b>=<i>prefix</i></h3>
<p>Set the systemd unit name prefix for pods. The default is <i>pod</i>.</p>
 <h3><b>--requires</b>=<i>dependency_name</i></h3>
<p>Set the systemd unit requires (<b>Requires=</b>) option. Similar to wants, but declares a stronger requirement dependency.</p>
 <h3><b>--restart-policy</b>=<i>policy</i></h3>
<p>Set the systemd restart policy. The restart-policy must be one of: &quot;no&quot;, &quot;on-success&quot;, &quot;on-failure&quot;, &quot;on-abnormal&quot;, &quot;on-watchdog&quot;, &quot;on-abort&quot;, or &quot;always&quot;. The default policy is <i>on-failure</i> unless the container was created with a custom restart policy.</p>

<p>Note that generating a unit without <b>--new</b> on a container with a custom restart policy can lead to issues on shutdown; systemd attempts to stop the unit while Podman tries to restart it. Creating the container without <b>--restart</b> and using the <b>--restart-policy</b> option when generating the unit file is recommended.</p>
 <h3><b>--restart-sec</b>=<i>time</i></h3>
<p>Set the systemd service restartsec value. Configures the time to sleep before restarting a service (as configured with restart-policy). Takes a value in seconds.</p>
 <h3><b>--separator</b>=<i>separator</i></h3>
<p>Set the systemd unit name separator between the name/id of a container/pod and the prefix. The default is <i>-</i>.</p>
 <h3><b>--start-timeout</b>=<i>value</i></h3>
<p>Override the default start timeout for the container with the given value in seconds.</p>
 <h3><b>--stop-timeout</b>=<i>value</i></h3>
<p>Override the default stop timeout for the container with the given value in seconds.</p>
 <h3><b>--template</b></h3>
<p>Add template specifiers to run multiple services from the systemd unit file.</p>

<p>Note that if <b>--new</b> was not set to true, it is set to true by default. However, the command fails if <b>--new</b> is set to <b>false</b> explicitly.</p>
 <h3><b>--wants</b>=<i>dependency_name</i></h3>
<p>Add the systemd unit wants (<b>Wants=</b>) option, that this service is (weak) dependent on. This option may be specified more than once. This option does not influence the order in which services are started or stopped.</p>

<p>User-defined dependencies are appended to the generated unit file, but any existing options needed or defined by default (e.g., <b>online.target</b>) are <b>not</b> removed or overridden.</p>
 <h2>EXAMPLES</h2> <h3>Generate and print a systemd unit file for a container</h3>
<p>Generate a systemd unit file for a container running nginx with an <i>always</i> restart policy and 1-second timeout to stdout. Note that the <b>RequiresMountsFor</b> option in the <b>Unit</b> section ensures that the container storage for both the GraphRoot and the RunRoot are mounted prior to starting the service. For systems with container storage on disks like iSCSI or other remote block protocols, this ensures that Podman is not executed prior to any necessary storage operations coming online.</p>

<pre>$ podman create --name nginx nginx:latest
$ podman generate systemd --restart-policy=always -t 1 nginx
# container-de1e3223b1b888bc02d0962dd6cb5855eb00734061013ffdd3479d225abacdc6.service
# autogenerated by Podman 1.8.0
# Wed Mar 09 09:46:45 CEST 2020
[Unit]
Description=Podman container-de1e3223b1b888bc02d0962dd6cb5855eb00734061013ffdd3479d225abacdc6.service
Documentation=man:podman-generate-systemd(1)
Wants=network-online.target
After=network-online.target
RequiresMountsFor=/var/run/container/storage
[Service]
Restart=always
ExecStart=/usr/bin/podman start de1e3223b1b888bc02d0962dd6cb5855eb00734061013ffdd3479d225abacdc6
ExecStop=/usr/bin/podman stop   
        -t 1 de1e3223b1b888bc02d0962dd6cb5855eb00734061013ffdd3479d225abacdc6
KillMode=none
Type=forking
PIDFile=/run/user/1000/overlay-containers/de1e3223b1b888bc02d0962dd6cb5855eb00734061013ffdd3479d225abacdc6/userdata/conmon.pid
[Install]
WantedBy=default.target
</pre>
 <h3>Generate systemd unit file for a container with <b>--new</b> flag</h3>
<p>The <b>--new</b> flag generates systemd unit files that create and remove containers at service start and stop commands (see ExecStartPre and ExecStopPost service actions). Such unit files are not tied to a single machine and can easily be shared and used on other machines.</p>

<pre>$ sudo podman generate systemd --new --files --name bb310a0780ae
# container-busy_moser.service
# autogenerated by Podman 1.8.3
# Fri Apr  3 09:40:47 EDT 2020
[Unit]
Description=Podman container-busy_moser.service
Documentation=man:podman-generate-systemd(1)
Wants=network-online.target
After=network-online.target
RequiresMountsFor=/var/run/container/storage
[Service]
Environment=PODMAN_SYSTEMD_UNIT=%n
Restart=on-failure
ExecStartPre=/bin/rm -f %t/%n-pid %t/%n-cid
ExecStart=/usr/local/bin/podman run   
        --conmon-pidfile %t/%n-pid   
	--cidfile %t/%n-cid   
	--cgroups=no-conmon   
	-d   
	-dit alpine
ExecStop=/usr/local/bin/podman stop   
        --ignore   
        --cidfile %t/%n-cid -t 10
ExecStopPost=/usr/local/bin/podman rm   
        --ignore   
        -f   
	--cidfile %t/%n-cid
PIDFile=%t/%n-pid
KillMode=none
Type=forking
[Install]
WantedBy=default.target
</pre>
 <h3>Generate systemd unit files for a pod with two simple alpine containers</h3>
<p>Note <b>systemctl</b> must only be used on the pod unit and not used to start or stop containers individually. The containers are managed by the pod service along with the internal infra-container.</p>

<p>Use <b>systemctl status</b> or <b>journalctl</b> to examine container or pod unit files.</p>

<pre>$ podman pod create --name systemd-pod
$ podman create --pod systemd-pod alpine top
$ podman create --pod systemd-pod alpine top
$ podman generate systemd --files --name systemd-pod
/home/user/pod-systemd-pod.service
/home/user/container-amazing_chandrasekhar.service
/home/user/container-jolly_shtern.service
$ cat pod-systemd-pod.service
# pod-systemd-pod.service
# autogenerated by Podman 1.8.0
# Wed Mar 09 09:52:37 CEST 2020
[Unit]
Description=Podman pod-systemd-pod.service
Documentation=man:podman-generate-systemd(1)
Requires=container-amazing_chandrasekhar.service container-jolly_shtern.service
Before=container-amazing_chandrasekhar.service container-jolly_shtern.service
Wants=network-online.target
After=network-online.target
RequiresMountsFor=/var/run/container/storage
[Service]
Restart=on-failure
ExecStart=/usr/bin/podman start 77a818221650-infra
ExecStop=/usr/bin/podman stop   
        -t 10 77a818221650-infra
KillMode=none
Type=forking
PIDFile=/run/user/1000/overlay-containers/ccfd5c71a088768774ca7bd05888d55cc287698dde06f475c8b02f696a25adcd/userdata/conmon.pid
[Install]
WantedBy=default.target
</pre>
 <h3>Installation of generated systemd unit files.</h3>
<p>Podman-generated unit files include an <b>[Install]</b> section, which carries installation information for the unit. It is used by the enable and disable commands of <a href="/docs/linux/man/1-systemctl/">systemctl</a>(1) during installation.</p>

<p>Once the systemd unit file is generated, install it to <i>/etc/systemd/system</i> to be run by the root user or to <i>$HOME/.config/systemd/user</i> for installing it as a non-root user. Enable the copied unit file or files using <b>systemctl enable</b>.</p>

<p>Note: Copying unit files to <i>/etc/systemd/system</i> and enabling it marks the unit file to be automatically started at boot. And similarly, copying a unit file to <i>$HOME/.config/systemd/user</i> and enabling it marks the unit file to be automatically started on user login.</p>

<pre># Generated systemd files.
$ podman pod create --name systemd-pod
$ podman create --pod systemd-pod alpine top
$ podman generate systemd --files --name systemd-pod
# Copy all the generated files.
$ sudo cp pod-systemd-pod.service container-great_payne.service /etc/systemd/system
$ systemctl enable pod-systemd-pod.service
Created symlink /etc/systemd/system/multi-user.target.wants/pod-systemd-pod.service → /etc/systemd/system/pod-systemd-pod.service.
Created symlink /etc/systemd/system/default.target.wants/pod-systemd-pod.service → /etc/systemd/system/pod-systemd-pod.service.
$ systemctl is-enabled pod-systemd-pod.service
enabled
</pre>

<p>To run the user services placed in <b>$HOME/.config/systemd/user</b> on first login of that user, enable the service with --user flag.</p>

<pre>$ systemctl --user enable &lt;.service&gt;
</pre>

<p>The systemd user instance is killed after the last session for the user is closed. The systemd user instance can be started at boot and kept running even after the user logs out by enabling <b>lingering</b> using</p>

<pre>$ loginctl enable-linger &lt;username&gt;
</pre>
 <h3>Use <b>systemctl</b> to perform operations on generated installed unit files.</h3>
<p>Create and enable systemd unit files for a pod using the above examples as reference and use <b>systemctl</b> to perform operations.</p>

<p>Since systemctl defaults to using the root user, all the changes using the systemctl can be seen by appending sudo to the podman cli commands. To perform <b>systemctl</b> actions as a non-root user use the <b>--user</b> flag when interacting with <b>systemctl</b>.</p>

<p>Note: If the previously created containers or pods are using shared resources, such as ports, make sure to remove them before starting the generated systemd units.</p>

<pre>$ systemctl --user start pod-systemd-pod.service
$ podman pod ps
POD ID         NAME          STATUS    CREATED          # OF CONTAINERS   INFRA ID
0815c7b8e7f5   systemd-pod   Running   29 minutes ago   2                 6c5d116f4bbe
$ sudo podman ps # 0 Number of pods on root.
CONTAINER ID  IMAGE  COMMAND  CREATED  STATUS  PORTS  NAMES
$ systemctl stop pod-systemd-pod.service
$ podman pod ps
POD ID         NAME          STATUS   CREATED          # OF CONTAINERS   INFRA ID
272d2813c798   systemd-pod   Exited   29 minutes ago   2                 6c5d116f4bbe
</pre>

<p>Create a simple alpine container and generate the systemd unit file with <b>--new</b> flag. Enable the service and control operations using the systemctl commands.</p>

<p>Note: When starting the container using <b>systemctl start</b> rather than altering the already running container it spins up a &quot;new&quot; container with similar configuration.</p>

<pre># Enable the service.
$ sudo podman ps -a
CONTAINER ID  IMAGE                            COMMAND  CREATED        STATUS     PORTS  NAMES
bb310a0780ae  docker.io/library/alpine:latest  /bin/sh  2 minutes ago  Created           busy_moser
$ sudo systemctl start container-busy_moser.service
$ sudo podman ps -a
CONTAINER ID  IMAGE                            COMMAND  CREATED        STATUS        PORTS      NAMES
772df2f8cf3b  docker.io/library/alpine:latest  /bin/sh  1 second ago   Up 1 second              distracted_albattani
bb310a0780ae  docker.io/library/alpine:latest  /bin/sh  3 minutes ago  Created                  busy_moser
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b>, <b><a href="/docs/linux/man/1-systemctl/">systemctl</a>(1)</b>, <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a>(5)</b>, <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a>(5)</b>, <b>conmon(8)</b>, <b>podman-systemd.unit(5)</b></p>
 <h2>HISTORY</h2>
<p>April 2020, Updated details and added use case to use generated .service files as root and non-root, by Sujil Shah (sushah at redhat dot com)</p>

<p>August 2019, Updated with pod support by Valentin Rothberg (rothberg at redhat dot com)</p>

<p>April 2019, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>

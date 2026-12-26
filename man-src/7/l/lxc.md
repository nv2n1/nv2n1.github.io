---
title: "lxc(7)"
name: "lxc"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lxc/"
description: "lxc – linux containers"
---

<p>lxc – linux containers</p> <h2>OVERVIEW</h2>
<p>The container technology is actively being pushed into the mainstream Linux kernel. It provides resource management through control groups and resource isolation via namespaces.</p>
<p><b>lxc</b>, aims to use these new functionalities to provide a userspace container object which provides full resource isolation and resource control for an applications or a full system.</p>
<p><b>lxc</b> is small enough to easily manage a container with simple command lines and complete enough to be used for other purposes.</p> <h2>REQUIREMENTS</h2>
<p>The kernel version &gt;= 3.10 shipped with the distros, will work with <b>lxc</b>, this one will have less functionalities but enough to be interesting.</p>
<p><b>lxc</b> relies on a set of functionalities provided by the kernel. The helper script <b>lxc-checkconfig</b> will give you information about your kernel configuration, required, and missing features.</p> <h2>FUNCTIONAL SPECIFICATION</h2>
<p>A container is an object isolating some resources of the host, for the application or system running in it.</p>
<p>The application / system will be launched inside a container specified by a configuration that is either initially created or passed as a parameter of the commands.</p>
<p>How to run an application in a container</p>
<p>Before running an application, you should know what are the resources you want to isolate. The default configuration is to isolate PIDs, the sysv IPC and mount points. If you want to run a simple shell inside a container, a basic configuration is needed, especially if you want to share the rootfs. If you want to run an application like <b>sshd</b>, you should provide a new network stack and a new hostname. If you want to avoid conflicts with some files eg. <i>/var/run/httpd.pid</i>, you should remount <i>/var/run</i> with an empty directory. If you want to avoid the conflicts in all the cases, you can specify a rootfs for the container. The rootfs can be a directory tree, previously bind mounted with the initial rootfs, so you can still use your distro but with your own <i>/etc</i> and <i>/home</i></p>
<p>Here is an example of directory tree for <b>sshd</b>:</p>

<pre>	
[root@lxc sshd]$ tree -d rootfs
	
rootfs	
|-- bin	
|-- dev	
|   |-- pts
|   `-- shm
|       `-- network
|-- etc	
|   `-- ssh
|-- lib	
|-- proc
|-- root
|-- sbin
|-- sys	
|-- usr	
`-- var	
    |-- empty
    |   `-- sshd
    |-- lib
    |   `-- empty
    |       `-- sshd
    `-- run
        `-- sshd
      </pre>
<p>and the mount points file associated with it:</p>

<pre>	[root@lxc sshd]$ cat fstab
	/lib /home/root/sshd/rootfs/lib none ro,bind 0 0
	/bin /home/root/sshd/rootfs/bin none ro,bind 0 0
	/usr /home/root/sshd/rootfs/usr none ro,bind 0 0
	/sbin /home/root/sshd/rootfs/sbin none ro,bind 0 0
      </pre>
<p>How to run a system in a container</p>
<p>Running a system inside a container is paradoxically easier than running an application. Why? Because you don't have to care about the resources to be isolated, everything needs to be isolated, the other resources are specified as being isolated but without configuration because the container will set them up. eg. the ipv4 address will be setup by the system container init scripts. Here is an example of the mount points file:</p>

<pre>	[root@lxc debian]$ cat fstab
	/dev	/home/root/debian/rootfs/dev none bind 0 0
	/dev/pts /home/root/debian/rootfs/dev/pts  none bind 0 0
      </pre> <h3>CONTAINER LIFE CYCLE</h3>
<p>When the container is created, it contains the configuration information. When a process is launched, the container will be starting and running. When the last process running inside the container exits, the container is stopped.</p>
<p>In case of failure when the container is initialized, it will pass through the aborting state.</p>

<pre>   ---------
  | STOPPED |&lt;---------------
   ---------                 |
       |                     |
     start                   |
       |                     |
       V                     |
   ----------                |
  | STARTING |--error-       |
   ----------         |      |
       |              |      |
       V              V      |
   ---------    ----------   |
  | RUNNING |  | ABORTING |  |
   ---------    ----------   |
       |              |      |
  no process          |      |
       |              |      |
       V              |      |
   ----------         |      |
  | STOPPING |&lt;-------       |
   ----------                |
       |                     |
        ---------------------
      </pre> <h3>CONFIGURATION</h3>
<p>The container is configured through a configuration file, the format of the configuration file is described in <b></b><i><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></i>(5)</p> <h3>UNPRIVILEGED CONTAINERS</h3>
<p>Unprivileged LXC containers run without root host-level privileges in a user namespace, mapping container UID 0 to a non-root host ID, which strictly limits the accessible devices and filesystems of the container. In order to mount a rootfs in an unprivileged container, the mapped host user must have execute permissions for all directories along the path to and including the rootfs. Additionally, all files and directories under the rootfs must be owned by the correct user ID and group ID. The correct user ID and group ID are the host IDs mapped to the container root(UID 0) in lxc.idmap.</p> <h3>CREATING / DESTROYING CONTAINERS</h3>
<p>A persistent container object can be created via the <b>lxc-create</b> command. It takes a container name as parameter and optional configuration file and template. The name is used by the different commands to refer to this container. The <b>lxc-destroy</b> command will destroy the container object.</p>

<pre>	  lxc-create -n foo
	  lxc-destroy -n foo
	</pre> <h3>VOLATILE CONTAINER</h3>
<p>It is not mandatory to create a container object before starting it. The container can be directly started with a configuration file as parameter.</p> <h3>STARTING / STOPPING CONTAINER</h3>
<p>When the container has been created, it is ready to run an application / system. This is the purpose of the <b>lxc-execute</b> and <b>lxc-start</b> commands. If the container was not created before starting the application, the container will use the configuration file passed as parameter to the command, and if there is no such parameter either, then it will use a default isolation. If the application ended, the container will be stopped, but if needed the <b>lxc-stop</b> command can be used to stop the container.</p>
<p>Running an application inside a container is not exactly the same thing as running a system. For this reason, there are two different commands to run an application into a container:</p>

<pre>	  lxc-execute -n foo [-f config] /bin/bash
	  lxc-start -n foo [-f config] [/bin/bash]
	</pre>
<p>The <b>lxc-execute</b> command will run the specified command into a container via an intermediate process, <b>lxc-init</b>. This lxc-init after launching the specified command, will wait for its end and all other reparented processes. (to support daemons in the container). In other words, in the container, <b>lxc-init</b> has PID 1 and the first process of the application has PID 2.</p>
<p>The <b>lxc-start</b> command will directly run the specified command in the container. The PID of the first process is 1. If no command is specified <b>lxc-start</b> will run the command defined in lxc.init.cmd or if not set, <i>/sbin/init</i> .</p>
<p>To summarize, <b>lxc-execute</b> is for running an application and <b>lxc-start</b> is better suited for running a system.</p>
<p>If the application is no longer responding, is inaccessible or is not able to finish by itself, a wild <b>lxc-stop</b> command will kill all the processes in the container without pity.</p>

<pre>	  lxc-stop -n foo -k
	</pre> <h3>CONNECT TO AN AVAILABLE TTY</h3>
<p>If the container is configured with ttys, it is possible to access it through them. It is up to the container to provide a set of available ttys to be used by the following command. When the tty is lost, it is possible to reconnect to it without login again.</p>

<pre>	  lxc-console -n foo -t 3
	</pre> <h3>FREEZE / UNFREEZE CONTAINER</h3>
<p>Sometime, it is useful to stop all the processes belonging to a container, eg. for job scheduling. The commands:</p>

<pre>	  lxc-freeze -n foo
	</pre>
<p>will put all the processes in an uninteruptible state and</p>

<pre>	  lxc-unfreeze -n foo
	</pre>
<p>will resume them.</p>
<p>This feature is enabled if the freezer cgroup v1 controller is enabled in the kernel.</p> <h3>GETTING INFORMATION ABOUT CONTAINER</h3>
<p>When there are a lot of containers, it is hard to follow what has been created or destroyed, what is running or what are the PIDs running in a specific container. For this reason, the following commands may be useful:</p>

<pre>	  lxc-ls -f
	  lxc-info -n foo
	</pre>
<p><b>lxc-ls</b> lists containers.</p>
<p><b>lxc-info</b> gives information for a specific container.</p>
<p>Here is an example on how the combination of these commands allows one to list all the containers and retrieve their state.</p>

<pre>	  for i in $(lxc-ls -1); do
	    lxc-info -n $i
	  done
	</pre> <h3>MONITORING CONTAINER</h3>
<p>It is sometime useful to track the states of a container, for example to monitor it or just to wait for a specific state in a script.</p>
<p><b>lxc-monitor</b> command will monitor one or several containers. The parameter of this command accepts a regular expression for example:</p>

<pre>	  lxc-monitor -n &quot;foo|bar&quot;
	</pre>
<p>will monitor the states of containers named 'foo' and 'bar', and:</p>

<pre>	  lxc-monitor -n &quot;.*&quot;
	</pre>
<p>will monitor all the containers.</p>
<p>For a container 'foo' starting, doing some work and exiting, the output will be in the form:</p>

<pre>	  'foo' changed state to [STARTING]
	  'foo' changed state to [RUNNING]
	  'foo' changed state to [STOPPING]
	  'foo' changed state to [STOPPED]
	</pre>
<p><b>lxc-wait</b> command will wait for a specific state change and exit. This is useful for scripting to synchronize the launch of a container or the end. The parameter is an ORed combination of different states. The following example shows how to wait for a container if it successfully started as a daemon.</p>

<pre>	  # launch lxc-wait in background
	  lxc-wait -n foo -s STOPPED &amp;
	  LXC_WAIT_PID=$!
	  # this command goes in background
	  lxc-execute -n foo mydaemon &amp;
	  # block until the lxc-wait exits
	  # and lxc-wait exits when the container
	  # is STOPPED
	  wait $LXC_WAIT_PID
	  echo &quot;'foo' is finished&quot;
	</pre> <h3>CGROUP SETTINGS FOR CONTAINERS</h3>
<p>The container is tied with the control groups, when a container is started a control group is created and associated with it. The control group properties can be read and modified when the container is running by using the lxc-cgroup command.</p>
<p><b>lxc-cgroup</b> command is used to set or get a control group subsystem which is associated with a container. The subsystem name is handled by the user, the command won't do any syntax checking on the subsystem name, if the subsystem name does not exists, the command will fail.</p>

<pre>	  lxc-cgroup -n foo cpuset.cpus
	</pre>
<p>will display the content of this subsystem.</p>

<pre>	  lxc-cgroup -n foo cpu.shares 512
	</pre>
<p>will set the subsystem to the specified value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>

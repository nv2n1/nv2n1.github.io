---
title: "podman-container-list(1)"
name: "podman-container-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-list/"
description: "podman-ps – Print out information about containers"
---

<p>podman-ps – Print out information about containers</p>
 <h2>SYNOPSIS</h2>
<p>podman ps [options]</p><p>podman container ps [options]</p><p>podman container list [options]</p><p>podman container ls [options]</p><h2>DESCRIPTION</h2>
<p><b>podman ps</b> lists the running containers on the system. Use the <b>--all</b> flag to view all the containers information. By default it lists:</p>
<ul> <li>container id</li> <li>the name of the image the container is using</li> <li>the COMMAND the container is executing</li> <li>the time the container was created</li> <li>the status of the container</li> <li>port mappings the container is using</li> <li>alternative names for the container  </li>
</ul> <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Show all the containers, default is only running containers.</p>

<p>Note: Podman shares containers storage with other tools such as Buildah and CRI-O. In some cases these <b>external</b> containers might also exist in the same storage. Use the <b>--external</b> option to see these external containers. External containers show the 'storage' status.</p>
 <h3><b>--external</b></h3>
<p>Display external containers that are not controlled by Podman but are stored in containers storage. These external containers are generally created via other container technology such as Buildah or CRI-O and may depend on the same container images that Podman is also using. External containers are denoted with either a 'buildah' or 'storage' in the COMMAND and STATUS column of the ps output.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers ps. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Pretty-print containers to JSON or using a Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.AutoRemove</td> <td>If true, containers are removed on exit</td> </tr> <tr> <td>.CIDFile</td> <td>Container ID File</td> </tr> <tr> <td>.Command</td> <td>Quoted command used</td> </tr> <tr> <td>.Created ...</td> <td>Creation time for container, Y-M-D H:M:S</td> </tr> <tr> <td>.CreatedAt</td> <td>Creation time for container (same as above)</td> </tr> <tr> <td>.CreatedHuman</td> <td>Creation time, relative</td> </tr> <tr> <td>.ExitCode</td> <td>Container exit code</td> </tr> <tr> <td>.Exited</td> <td>&quot;true&quot; if container has exited</td> </tr> <tr> <td>.ExitedAt</td> <td>Time (epoch seconds) that container exited</td> </tr> <tr> <td>.ExposedPorts ...</td> <td>Map of exposed ports on this container</td> </tr> <tr> <td>.ID</td> <td>Container ID</td> </tr> <tr> <td>.Image</td> <td>Image Name/ID</td> </tr> <tr> <td>.ImageID</td> <td>Image ID</td> </tr> <tr> <td>.IsInfra</td> <td>&quot;true&quot; if infra container</td> </tr> <tr> <td>.Label <i>string</i></td> <td>Specified label of the container</td> </tr> <tr> <td>.Labels ...</td> <td>All the labels assigned to the container</td> </tr> <tr> <td>.Mounts</td> <td>Volumes mounted in the container</td> </tr> <tr> <td>.Names</td> <td>Name of container</td> </tr> <tr> <td>.Networks</td> <td>Show all networks connected to the container</td> </tr> <tr> <td>.Pid</td> <td>Process ID on host system</td> </tr> <tr> <td>.Pod</td> <td>Pod the container is associated with (SHA)</td> </tr> <tr> <td>.PodName</td> <td>PodName of the container</td> </tr> <tr> <td>.Ports</td> <td>Forwarded and exposed ports</td> </tr> <tr> <td>.Restarts</td> <td>Display the container restart count</td> </tr> <tr> <td>.RunningFor</td> <td>Time elapsed since container was started</td> </tr> <tr> <td>.Size</td> <td>Size of container</td> </tr> <tr> <td>.StartedAt</td> <td>Time (epoch seconds) the container started</td> </tr> <tr> <td>.State</td> <td>Human-friendly description of ctr state</td> </tr> <tr> <td>.Status</td> <td>Status of container</td> </tr>
</table>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--last</b>, <b>-n</b></h3>
<p>Print the n last created containers (all states)</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Show the latest container created (all states) (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--namespace</b>, <b>--ns</b></h3>
<p>Display namespace information</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--noheading</b></h3>
<p>Omit the table headings from the listing of containers.</p>
 <h3><b>--pod</b>, <b>-p</b></h3>
<p>Display the pods the containers are associated with</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Print the numeric IDs of the containers only</p>
 <h3><b>--size</b>, <b>-s</b></h3>
<p>Display the total file size</p>
 <h3><b>--sort</b>=<i>created</i></h3>
<p>Sort by command, created, id, image, names, runningfor, size, or status&quot;, Note: Choosing size sorts by size of rootFs, not alphabetically like the rest of the options</p>
 <h3><b>--sync</b></h3>
<p>Force a sync of container state with the OCI runtime. In some cases, a container's state in the runtime can become out of sync with Podman's state. This updates Podman's state based on what the OCI runtime reports. Forcibly syncing is much slower, but can resolve inconsistent state issues.</p>
 <h3><b>--watch</b>, <b>-w</b></h3>
<p>Refresh the output with current containers on an interval in seconds.</p>
 <h2>EXAMPLES</h2>
<p>List running containers.</p>

<pre>$ podman ps
CONTAINER ID  IMAGE                            COMMAND    CREATED        STATUS        PORTS                                                   NAMES
4089df24d4f3  docker.io/library/centos:latest  /bin/bash  2 minutes ago  Up 2 minutes  0.0.0.0:80-&gt;8080/tcp, 0.0.0.0:2000-2006-&gt;2000-2006/tcp  manyports
92f58933c28c  docker.io/library/centos:latest  /bin/bash  3 minutes ago  Up 3 minutes  192.168.99.100:1000-1006-&gt;1000-1006/tcp                 zen_sanderson
</pre>

<p>List all containers.</p>

<pre>$ podman ps -a
CONTAINER ID   IMAGE         COMMAND         CREATED       STATUS                    PORTS     NAMES
02f65160e14ca  redis:alpine  &quot;redis-server&quot;  19 hours ago  Exited (-1) 19 hours ago  6379/tcp  k8s_podsandbox1-redis_podsandbox1_redhat.test.crio_redhat-test-crio_0
69ed779d8ef9f  redis:alpine  &quot;redis-server&quot;  25 hours ago  Created                   6379/tcp  k8s_container1_podsandbox1_redhat.test.crio_redhat-test-crio_1
</pre>

<p>List all containers including their size. Note: this can take longer since Podman needs to calculate the size from the file system.</p>

<pre>$ podman ps -a -s
CONTAINER ID   IMAGE         COMMAND         CREATED       STATUS                    PORTS     NAMES                                                                  SIZE
02f65160e14ca  redis:alpine  &quot;redis-server&quot;  20 hours ago  Exited (-1) 20 hours ago  6379/tcp  k8s_podsandbox1-redis_podsandbox1_redhat.test.crio_redhat-test-crio_0  27.49 MB
69ed779d8ef9f  redis:alpine  &quot;redis-server&quot;  25 hours ago  Created                   6379/tcp  k8s_container1_podsandbox1_redhat.test.crio_redhat-test-crio_1         27.49 MB
</pre>

<p>List all containers, running or not, using a custom Go format.</p>

<pre>$ podman ps -a --format &quot;{{.ID}}  {{.Image}}  {{.Labels}}  {{.Mounts}}&quot;
02f65160e14ca  redis:alpine  tier=backend  proc,tmpfs,devpts,shm,mqueue,sysfs,cgroup,/var/run/,/var/run/
69ed779d8ef9f  redis:alpine  batch=no,type=small  proc,tmpfs,devpts,shm,mqueue,sysfs,cgroup,/var/run/,/var/run/
</pre>

<p>List all containers and display their namespaces.</p>

<pre>$ podman ps --ns -a
CONTAINER ID    NAMES                                                                   PID     CGROUP       IPC          MNT          NET          PIDNS        USER         UTS
3557d882a82e3   k8s_container2_podsandbox1_redhat.test.crio_redhat-test-crio_1          29910   4026531835   4026532585   4026532593   4026532508   4026532595   4026531837   4026532594
09564cdae0bec   k8s_container1_podsandbox1_redhat.test.crio_redhat-test-crio_1          29851   4026531835   4026532585   4026532590   4026532508   4026532592   4026531837   4026532591
a31ebbee9cee7   k8s_podsandbox1-redis_podsandbox1_redhat.test.crio_redhat-test-crio_0   29717   4026531835   4026532585   4026532587   4026532508   4026532589   4026531837   4026532588
</pre>

<p>List all containers including size sorted by names.</p>

<pre>$ podman ps -a --size --sort names
CONTAINER ID   IMAGE         COMMAND         CREATED       STATUS                    PORTS     NAMES
69ed779d8ef9f  redis:alpine  &quot;redis-server&quot;  25 hours ago  Created                   6379/tcp  k8s_container1_podsandbox1_redhat.test.crio_redhat-test-crio_1
02f65160e14ca  redis:alpine  &quot;redis-server&quot;  19 hours ago  Exited (-1) 19 hours ago  6379/tcp  k8s_podsandbox1-redis_podsandbox1_redhat.test.crio_redhat-test-crio_0
</pre>

<p>List all external containers created by tools other than Podman.</p>

<pre>$ podman ps --external -a
CONTAINER ID  IMAGE                             COMMAND  CREATED      STATUS  PORTS  NAMES
69ed779d8ef9f  redis:alpine  &quot;redis-server&quot;  25 hours ago  Created                   6379/tcp  k8s_container1_podsandbox1_redhat.test.crio_redhat-test-crio_1
38a8a78596f9  docker.io/library/busybox:latest  buildah  2 hours ago  storage        busybox-working-container
fd7b786b5c32  docker.io/library/alpine:latest   buildah  2 hours ago  storage        alpine-working-container
f78620804e00  scratch                           buildah  2 hours ago  storage        working-container
</pre>

<p>List containers with their associated pods.</p>

<pre>$ podman ps --pod
CONTAINER ID  IMAGE                            COMMAND    CREATED        STATUS        PORTS     NAMES               POD ID        PODNAME
4089df24d4f3  docker.io/library/nginx:latest  nginx      2 minutes ago  Up 2 minutes  80/tcp    webserver           1234567890ab  web-pod
92f58933c28c  docker.io/library/redis:latest  redis      3 minutes ago  Up 3 minutes  6379/tcp  cache               1234567890ab  web-pod
a1b2c3d4e5f6  docker.io/library/centos:latest /bin/bash  1 minute ago   Up 1 minute             standalone-container
</pre>

<p>List all containers with pod information, including those not in pods.</p>

<pre>$ podman ps -a --pod
CONTAINER ID  IMAGE                            COMMAND    CREATED        STATUS                    PORTS     NAMES                POD ID        PODNAME
4089df24d4f3  docker.io/library/nginx:latest  nginx      2 minutes ago  Up 2 minutes              80/tcp    webserver            1234567890ab  web-pod
92f58933c28c  docker.io/library/redis:latest  redis      3 minutes ago  Up 3 minutes              6379/tcp  cache                1234567890ab  web-pod
69ed779d8ef9f redis:alpine                     redis      25 hours ago   Exited (0) 25 hours ago   6379/tcp  old-cache            5678901234cd  old-pod
a1b2c3d4e5f6  docker.io/library/centos:latest /bin/bash  1 minute ago   Up 1 minute                         standalone-container
</pre>

<p>Filter containers by pod name.</p>

<pre>$ podman ps --filter pod=web-pod
CONTAINER ID  IMAGE                            COMMAND    CREATED        STATUS        PORTS     NAMES
4089df24d4f3  docker.io/library/nginx:latest  nginx      2 minutes ago  Up 2 minutes  80/tcp    webserver
92f58933c28c  docker.io/library/redis:latest  redis      3 minutes ago  Up 3 minutes  6379/tcp  cache
</pre>

<p>Filter containers by Status.</p>

<pre>$ podman ps --filter status=running
CONTAINER ID  IMAGE                             COMMAND               CREATED         STATUS                  PORTS                           NAMES
ff660efda598  docker.io/library/nginx:latest    nginx -g daemon o...  3 minutes ago   Up 3 minutes            0.0.0.0:8080-&gt;80/tcp            webserver
5693e934f4c6  docker.io/library/redis:latest    redis-server          3 minutes ago   Up 3 minutes            6379/tcp                        cache
2b271d67dbb6                                                          3 minutes ago   Up 3 minutes            0.0.0.0:9090-&gt;80/tcp            463241862e7e-infra
23f99674da1c  docker.io/library/nginx:latest    nginx -g daemon o...  3 minutes ago   Up 3 minutes            0.0.0.0:9090-&gt;80/tcp            pod-nginx
62180adfbd42  docker.io/library/redis:latest    redis-server          3 minutes ago   Up 3 minutes            0.0.0.0:9090-&gt;80/tcp, 6379/tcp  pod-redis
5e3694604817  quay.io/centos/centos:latest      sleep 300             3 minutes ago   Up 3 minutes                                            centos-test
af3d8b3f5471  docker.io/library/busybox:latest  sleep 1000            3 minutes ago   Up 3 minutes                                            test-dev
b6ee47492b64  docker.io/library/nginx:latest    nginx -g daemon o...  3 minutes ago   Up 3 minutes (healthy)  80/tcp                          healthy-nginx
db75e6c397db  docker.io/library/busybox:latest  sleep 300             23 seconds ago  Up 23 seconds                                         test-volume-container
</pre>

<pre>$ podman ps -a --filter status=exited
CONTAINER ID  IMAGE                            COMMAND     CREATED        STATUS                    PORTS                NAMES
94f211cc6e36  docker.io/library/alpine:latest  sleep 1     4 minutes ago  Exited (0) 4 minutes ago                       old-alpine
75a800cb848a  docker.io/library/mysql:latest   mysqld      3 minutes ago  Exited (1) 3 minutes ago  3306/tcp, 33060/tcp  db-container
2d9b3a94e31e  docker.io/library/nginx:latest   nginx       3 minutes ago  Exited (0) 3 minutes ago  80/tcp               nginx-cmd
</pre>

<p>Filter containers by name.</p>

<pre>$ podman ps --filter name=webserver
CONTAINER ID  IMAGE                           COMMAND               CREATED        STATUS        PORTS                 NAMES
ff660efda598  docker.io/library/nginx:latest  nginx -g daemon o...  3 minutes ago  Up 3 minutes  0.0.0.0:8080-&gt;80/tcp  webserver
</pre>

<p>Filter containers by label.</p>

<pre>$ podman ps --filter label=app=frontend
CONTAINER ID  IMAGE                           COMMAND               CREATED        STATUS        PORTS                 NAMES
ff660efda598  docker.io/library/nginx:latest  nginx -g daemon o...  3 minutes ago  Up 3 minutes  0.0.0.0:8080-&gt;80/tcp  webserver
</pre>

<p>Filter containers by volume.</p>

<pre>$ podman ps --filter volume=mydata
CONTAINER ID  IMAGE                             COMMAND     CREATED         STATUS         PORTS       NAMES
db75e6c397db  docker.io/library/busybox:latest  sleep 300   42 seconds ago  Up 42 seconds              test-volume-container
</pre>

<p>Filter containers by network.</p>

<pre>$ podman ps --filter network=web-net
CONTAINER ID  IMAGE                         COMMAND     CREATED        STATUS        PORTS       NAMES
5e3694604817  quay.io/centos/centos:latest  sleep 300   3 minutes ago  Up 3 minutes              centos-test
</pre>

<p>Filter containers that need to be restarted after system reboot.</p>

<pre>$ podman ps -a --filter should-start-on-boot=true
CONTAINER ID  IMAGE                           COMMAND               CREATED        STATUS                    PORTS                 NAMES
ff660efda598  docker.io/library/nginx:latest  nginx -g daemon o...  3 minutes ago  Up 3 minutes              0.0.0.0:8080-&gt;80/tcp  webserver
5693e934f4c6  docker.io/library/redis:latest  redis-server          3 minutes ago  Exited (0) 3 minutes ago  6379/tcp              cache
</pre>

<p>Use custom format to show container and pod information.</p>

<pre>$ podman ps --format &quot;{{.Names}} is in pod {{.PodName}} ({{.Pod}})&quot;
webserver is in pod web-pod (1234567890ab)
cache is in pod web-pod (1234567890ab)
standalone-container is in pod  ()
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>buildah(1)</b>, <b>crio(8)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>

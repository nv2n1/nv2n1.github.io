---
title: "podman-generate-kube(1)"
name: "podman-generate-kube"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-generate-kube/"
description: "podman-kube-generate – Generate Kubernetes YAML based on containers, pods or volumes"
---

<p>podman-kube-generate – Generate Kubernetes YAML based on containers, pods or volumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman kube generate [options] container... | pod... | volume...</code></pre><h2>DESCRIPTION</h2>
<p><b>podman kube generate</b> generates Kubernetes YAML (v1 specification) from Podman containers, pods or volumes. Regardless of whether the input is for containers or pods, Podman generates the specification as a Pod by default. The input may be in the form of one or more containers, pods or volumes names or IDs.</p>

<p><b>Podman Containers or Pods</b></p>

<p>Volumes appear in the generated YAML according to two different volume types. Bind-mounted volumes become <i>hostPath</i> volume types and named volumes become <i>persistentVolumeClaim</i> volume types. Generated <i>hostPath</i> volume types are one of three subtypes depending on the state of the host path: <i>DirectoryOrCreate</i> when no file or directory exists at the host, <i>Directory</i> when host path is a directory, or <i>File</i> when host path is a file. The value for <i>claimName</i> for a <i>persistentVolumeClaim</i> is the name of the named volume registered in Podman.</p>

<p>Potential name conflicts between volumes are avoided by using a standard naming scheme for each volume type. The <i>hostPath</i> volume types are named according to the path on the host machine, replacing forward slashes with hyphens less any leading and trailing forward slashes. The special case of the filesystem root, <b>/</b>, translates to the name <b>root</b>. Additionally, the name is suffixed with <b>-host</b> to avoid naming conflicts with <i>persistentVolumeClaim</i> volumes. Each <i>persistentVolumeClaim</i> volume type uses the name of its associated named volume suffixed with <b>-pvc</b>.</p>

<p>Note that if an init container is created with type <b>once</b> and the pod has been started, it does not show up in the generated kube YAML as <b>once</b> type init containers are deleted after they are run. If the pod has only been created and not started, it is in the generated kube YAML. Init containers created with type <b>always</b> are always generated in the kube YAML as they are never deleted, even after running to completion.</p>

<p><i>Note</i>: When using volumes and generating a Kubernetes YAML for an unprivileged and rootless podman container on an <b>SELinux enabled system</b>, one of the following options must be completed: <br/> * Add the &quot;privileged: true&quot; option to the pod spec <br/> * Add <b>type: spc_t</b> under the <b>securityContext</b> <b>seLinuxOptions</b> in the pod spec <br/> * Relabel the volume via the CLI command <b>chcon -t container_file_t -R &lt;directory&gt;</b></p>

<p>Once completed, the correct permissions are in place to access the volume when the pod/container is created in a Kubernetes cluster.</p>

<p>Note that the generated Kubernetes YAML file can be used to re-run the deployment via podman-play-kube(1).</p>

<p>Note that if the pod being generated was created with the <b>--infra-name</b> flag set, then the generated kube yaml will have the <b>io.podman.annotations.infra.name</b> set where the value is the name of the infra container set by the user.</p>

<p>Note that both Deployment and DaemonSet can only have <b>restartPolicy</b> set to <b>Always</b>.</p>

<p>Note that Job can only have <b>restartPolicy</b> set to <b>OnFailure</b> or <b>Never</b>. By default, podman sets it to <b>Never</b> when generating a kube yaml using <b>kube generate</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--filename</b>, <b>-f</b>=<i>filename</i></h3>
<p>Output to the given file instead of STDOUT. If the file already exists, <b>kube generate</b> refuses to replace it and returns an error.</p>
 <h3><b>--podman-only</b></h3>
<p>Add podman-only reserved annotations in generated YAML file (Cannot be used by Kubernetes)</p>
 <h3><b>--replicas</b>, <b>-r</b>=<i>replica</i> <i>count</i></h3>
<p>The value to set <b>replicas</b> to when generating a <b>Deployment</b> kind. Note: this can only be set with the option <b>--type=deployment</b>.</p>
 <h3><b>--service</b>, <b>-s</b></h3>
<p>Generate a Kubernetes service object in addition to the Pods. Used to generate a Service specification for the corresponding Pod output. In particular, if the object has portmap bindings, the service specification includes a NodePort declaration to expose the service. A random port is assigned by Podman in the specification.</p>
 <h3><b>--type</b>, <b>-t</b>=<i>pod</i> | <i>deployment</i> | <i>daemonset</i> | <i>job</i></h3>
<p>The Kubernetes kind to generate in the YAML file. Currently, the only supported Kubernetes specifications are <b>Pod</b>, <b>Deployment</b>, <b>Job</b>, and <b>DaemonSet</b>. By default, the <b>Pod</b> specification is generated.</p>
 <h2>EXAMPLES</h2>
<p>Create Kubernetes Pod YAML for the specified container.</p>

<pre>$ podman kube generate some-mariadb
# Save the output of this file and use kubectl create -f to import
# it into Kubernetes.
#
# Created with podman-4.8.2
# NOTE: If you generated this yaml from an unprivileged and rootless podman container on an SELinux
# enabled system, check the podman generate kube man page for steps to follow to ensure that your pod/container
# has the right permissions to access the volumes added.
---
apiVersion: v1
kind: Pod
metadata:
  creationTimestamp: &quot;2024-01-09T02:24:55Z&quot;
  labels:
    app: some-mariadb-pod
  name: some-mariadb-pod
spec:
  containers:
  - args:
    - mariadbd
    env:
    - name: MARIADB_ROOT_PASSWORD
      value: x
    image: docker.io/library/mariadb:10.11
    name: some-mariadb
    ports:
    - containerPort: 3306
      hostPort: 34891
    volumeMounts:
    - mountPath: /var/lib/mysql
      name: mariadb_data-pvc
  volumes:
  - name: mariadb_data-pvc
    persistentVolumeClaim:
      claimName: mariadb_data
</pre>

<p>Create Kubernetes Deployment YAML with 3 replicas for the specified container.</p>

<pre>$ podman kube generate --type deployment --replicas 3 dep-ct
r
# Save the output of this file and use kubectl create -f to import
# it into Kubernetes.
#
# Created with podman-4.5.0-dev
apiVersion: apps/v1
kind: Deployment
metadata:
  creationTimestamp: &quot;2023-03-27T20:45:08Z&quot;
  labels:
    app: dep-ctr-pod
  name: dep-ctr-pod-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: dep-ctr-pod
  template:
    metadata:
      annotations:
        io.podman.annotations.ulimit: nofile=524288:524288,nproc=127332:127332
      creationTimestamp: &quot;2023-03-27T20:45:08Z&quot;
      labels:
        app: dep-ctr-pod
      name: dep-ctr-pod
    spec:
      containers:
      - command:
        - top
        image: docker.io/library/alpine:latest
        name: dep-ctr
</pre>

<p>Create Kubernetes Pod YAML for the specified container with the host directory <b>/home/user/my-data</b> bind-mounted onto the container path <b>/volume</b>.</p>

<pre>$ podman kube generate my-container-with-bind-mounted-data
# Save the output of this file and use kubectl create -f to import
# it into Kubernetes.
#
# Created with podman-3.1.0-dev
apiVersion: v1
kind: Pod
metadata:
  creationTimestamp: &quot;2021-03-18T16:26:08Z&quot;
  labels:
    app: my-container-with-bind-mounted-data
  name: my-container-with-bind-mounted-data
spec:
  containers:
  - command:
    - /bin/sh
    image: docker.io/library/alpine:latest
    name: test-bind-mount
    volumeMounts:
    - mountPath: /volume
      name: home-user-my-data-host
  restartPolicy: Never
  volumes:
  - hostPath:
      path: /home/user/my-data
      type: Directory
    name: home-user-my-data-host
</pre>

<p>Create Kubernetes Pod YAML for the specified container with named volume <b>priceless-data</b> mounted onto the container path <b>/volume</b>.</p>

<pre>$ podman kube generate my-container-using-priceless-data
# Save the output of this file and use kubectl create -f to import
# it into Kubernetes.
#
# Created with podman-3.1.0-dev
apiVersion: v1
kind: Pod
metadata:
  creationTimestamp: &quot;2021-03-18T16:26:08Z&quot;
  labels:
    app: my-container-using-priceless-data
  name: my-container-using-priceless-data
spec:
  containers:
  - command:
    - /bin/sh
    image: docker.io/library/alpine:latest
    name: test-bind-mount
    volumeMounts:
    - mountPath: /volume
      name: priceless-data-pvc
  restartPolicy: Never
  volumes:
  - name: priceless-data-pvc
    persistentVolumeClaim:
      claimName: priceless-data
</pre>

<p>Create Kubernetes Pod YAML for the specified pod and include a service.</p>

<pre>$ sudo podman kube generate -s demoweb
# Save the output of this file and use kubectl create -f to import
# it into Kubernetes.
#
# Created with podman-0.12.2-dev
apiVersion: v1
kind: Pod
metadata:
  creationTimestamp: 2018-12-18T15:16:06Z
  labels:
    app: demoweb
  name: demoweb-libpod
spec:
  containers:
  - command:
    - python3
    - /root/code/graph.py
    image: quay.io/baude/demoweb:latest
    name: practicalarchimedes
    tty: true
    workingDir: /root/code
---
apiVersion: v1
kind: Service
metadata:
  creationTimestamp: 2018-12-18T15:16:06Z
  labels:
    app: demoweb
  name: demoweb-libpod
spec:
  ports:
  - name: &quot;8050&quot;
    nodePort: 31269
    port: 8050
    targetPort: 0
  selector:
    app: demoweb
  type: NodePort
status:
  loadBalancer: {}
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b>, <b>podman-pod(1)</b>, <b>podman-kube-play(1)</b>, <b>podman-kube-down(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>

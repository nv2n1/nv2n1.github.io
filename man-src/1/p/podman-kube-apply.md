---
title: "podman-kube-apply(1)"
name: "podman-kube-apply"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-kube-apply/"
description: "podman-kube-apply – Apply Kubernetes YAML based on containers, pods, or volumes to a Kubernetes cluster"
---

<p>podman-kube-apply – Apply Kubernetes YAML based on containers, pods, or volumes to a Kubernetes cluster</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman kube apply [options] [container... | pod... | volume...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman kube apply</b> deploys a podman container, pod, or volume to a Kubernetes cluster. Use the <b>--file</b> option to deploy a Kubernetes YAML (v1 specification) to a Kubernetes cluster as well.</p>

<p>Note that the Kubernetes YAML file can be used to run the deployment in Podman via podman-play-kube(1).</p>
 <h2>OPTIONS</h2> <h3><b>--ca-cert-file</b>=<i>ca</i> <i>cert</i> <i>file</i> <i>path</i> <i>|</i> <i>insecure</i> <i></i></h3>
<p>The path to the CA cert file for the Kubernetes cluster. Usually the kubeconfig has the CA cert file data and <b>generate kube</b> automatically picks that up if it is available in the kubeconfig. If no CA cert file data is available, set this to <b>insecure</b> to bypass the certificate verification.</p>
 <h3><b>--file</b>, <b>-f</b>=<i>kube</i> <i>yaml</i> <i>filepath</i></h3>
<p>Path to the kubernetes yaml file to deploy onto the kubernetes cluster. This file can be generated using the <b>podman kube generate</b> command. The input may be in the form of a yaml file, or stdin. For stdin, use <b>--file=-</b>.</p>
 <h3><b>--kubeconfig</b>, <b>-k</b>=<i>kubeconfig</i> <i>filepath</i></h3>
<p>Path to the kubeconfig file to be used when deploying the generated kube yaml to the Kubernetes cluster. The environment variable <b>KUBECONFIG</b> can be used to set the path for the kubeconfig file as well. Note: A kubeconfig can have multiple cluster configurations, but <b>kube generate</b> always picks the first cluster configuration in the given kubeconfig.</p>
 <h3><b>--ns</b>=<i>namespace</i></h3>
<p>The namespace or project to deploy the workloads of the generated kube yaml to in the Kubernetes cluster.</p>
 <h3><b>--service</b>, <b>-s</b></h3>
<p>Used to create a service for the corresponding container or pod being deployed to the cluster. In particular, if the container or pod has portmap bindings, the service specification includes a NodePort declaration to expose the service. A random port is assigned by Podman in the service specification that is deployed to the cluster.</p>
 <h2>EXAMPLES</h2>
<p>Apply a podman volume and container to the &quot;default&quot; namespace in a Kubernetes cluster.</p>

<pre>$ podman kube apply --kubeconfig /tmp/kubeconfig myvol vol-test-1
Deploying to cluster...
Successfully deployed workloads to cluster!
$ kubectl get pods
NAME             READY   STATUS    RESTARTS   AGE
vol-test-1-pod   1/1     Running   0          9m
</pre>

<p>Apply a Kubernetes YAML file to the &quot;default&quot; namespace in a Kubernetes cluster.</p>

<pre>$ podman kube apply --kubeconfig /tmp/kubeconfig -f vol.yaml
Deploying to cluster...
Successfully deployed workloads to cluster!
$ kubectl get pods
NAME             READY   STATUS    RESTARTS   AGE
vol-test-2-pod   1/1     Running   0          9m
</pre>

<p>Apply a Kubernetes YAML file to the &quot;test1&quot; namespace in a Kubernetes cluster.</p>

<pre>$ podman kube apply --kubeconfig /tmp/kubeconfig --ns test1 vol-test-3
Deploying to cluster...
Successfully deployed workloads to cluster!
$ kubectl get pods --namespace test1
NAME             READY   STATUS    RESTARTS   AGE
vol-test-3-pod   1/1     Running   0          9m
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b>, <b>podman-pod(1)</b>, <b>podman-kube-play(1)</b>, <b>podman-kube-generate(1)</b></p>
 <h2>HISTORY</h2>
<p>September 2022, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)</p>

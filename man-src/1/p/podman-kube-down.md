---
title: "podman-kube-down(1)"
name: "podman-kube-down"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-kube-down/"
description: "podman-kube-down – Remove containers and pods based on Kubernetes YAML"
---

<p>podman-kube-down – Remove containers and pods based on Kubernetes YAML</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman kube down [options] file.yml|-|https://website.io/file.yml [file2.yml|https://website.io/file2.yml ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman kube down</b> reads one or more specified Kubernetes YAML files, tearing down pods that were created by the <b>podman kube play</b> command via the same Kubernetes YAML files. Any volumes that were created by the previous <b>podman kube play</b> command remain intact unless the <b>--force</b> options is used. If the YAML file is specified as <b>-</b>, <b>podman kube down</b> reads the YAML from stdin. The inputs can also be URLs that point to YAML files such as https://podman.io/demo.yml. <b>podman kube down</b> tears down the pods and containers created by <b>podman kube play</b> via the same Kubernetes YAML from the URLs. However, <b>podman kube down</b> does not work with a URL if the YAML file the URL points to has been changed or altered since the creation of the pods and containers using <b>podman kube play</b>.</p>

<p>When multiple YAML files are specified (local files, URLs, or a combination), they are processed sequentially and combined with YAML document separators (<b>---</b>), just like with <b>podman kube play</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b></h3>
<p>Tear down the volumes linked to the PersistentVolumeClaims as part --down</p>
 <h2>EXAMPLES</h2>
<p>Example YAML file <b>demo.yml</b>:</p>

<pre>apiVersion: v1
kind: Pod
metadata:
...
spec:
  containers:
  - command:
    - top
    - name: container
      value: podman
    image: foobar
...
</pre>

<p>Remove the pod and containers as described in the <b>demo.yml</b> file</p>

<pre>$ podman kube down demo.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Remove the pod and containers as described in the <b>demo.yml</b> file YAML sent to stdin</p>

<pre>$ cat demo.yml | podman kube play -
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Remove the pods and containers as described in the <b>demo.yml</b> file YAML read from a URL</p>

<pre>$ podman kube down https://podman.io/demo.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p><b>podman kube down</b> does not work with a URL if the YAML file the URL points to has been changed or altered since it was used to create the pods and containers.</p>

<p>Remove the pods and containers that were created from multiple YAML files</p>

<pre>$ podman kube down pod.yml service.yml configmap.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Remove the pods and containers that were created from multiple URLs</p>

<pre>$ podman kube down https://example.com/pod.yml https://example.com/service.yml https://example.com/configmap.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>

<p>Remove the pods and containers that were created from a combination of local files and URLs</p>

<pre>$ podman kube down local-pod.yml https://example.com/service.yml local-configmap.yml
Pods stopped:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
Pods removed:
52182811df2b1e73f36476003a66ec872101ea59034ac0d4d3a7b40903b955a6
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-kube(1)</b>, <b>podman-kube-play(1)</b>, <b>podman-kube-generate(1)</b>, <b>containers-certs.d(5)</b></p>

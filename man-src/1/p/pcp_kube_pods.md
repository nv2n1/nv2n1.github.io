---
title: "PCP_KUBE_PODS(1)"
name: "pcp_kube_pods"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_kube_pods/"
description: "pcp-kube-pods – list Kubernetes pods to scan for running PCP services"
---

<p><b>pcp-kube-pods</b> - list Kubernetes pods to scan for running PCP services</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/discover/pcp-kube-pods</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-kube-pods</b> uses <b>kubectl</b>(1) to provide a list of IP addresses for PODs running in a local Kubernetes cluster, that may be running PCP services like <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1).</p>
<p>It is used by the <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1) command and the <b><a href="/docs/linux/man/3-pmdiscoverservices/">pmDiscoverServices</a></b>(3) API as a ``shell'' command.</p>
<p>The script invokes the <b>kubectl get pod</b> command line (see <b>kubectl-get</b>(1)) to discover IP addresses for pods. The <b>.status.podIP</b> output field is extracted from the Kubernetes pod object(s). Additional options can be specified via configuration file, such as <i>-l service=database</i> to restrict the results using Kubernetes pod labels. The default configuration file is <b>$PCP_SYSCONF_DIR/discover/pcp-kube-pods.conf</b>.</p>
<p>If no local <b>kubectl</b> command is found, nothing is reported and an exit code indicating success is returned.</p> <h2>DIAGNOSTICS</h2>
<p>All diagnostics produced are provided by the <b>kubectl</b> command.</p>
<p>The <b>kubectl</b> exit status is propagated unchanged.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_BINADM_DIR/discover</i></dt> 
<dd>default path to address discovery commands like <b>pcp-kube-pods</b></dd> 
<dt><i>$PCP_SYSCONF_DIR/discover/pcp-kube-pods.conf</i></dt> 
<dd>configuration file containing command line options passed to <b>kubectl-get</b></dd> 
<dt><i>$PCP_SYSCONF_DIR/discover/pcp-kube-pods.disabled</i></dt> 
<dd>existence of this file causes the script to report nothing</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b>kubectl-get</b>(1), <b>kubectl</b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmfind/">pmfind</a></b>(1), <b><a href="/docs/linux/man/3-pmdiscoverservices/">pmDiscoverServices</a></b>(3) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>

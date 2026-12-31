---
title: "corosync-qdevice-net-certutil(8)"
name: "corosync-qdevice-net-certutil"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qdevice-net-certutil/"
description: "corosync-qdevice-net-certutil – tool to generate qdevice model net TLS certificates"
---

<p>corosync-qdevice-net-certutil – tool to generate qdevice model net TLS certificates</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qdevice-net-certutil [-i|-m|-M|-r|-s|-Q] [-c certificate] [-S ssh_command] [-C scp_command] [-n cluster_name]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qdevice-net-certutil</b> is a frontend for NSS certutil used for generating client certificate for the net model of qdevice.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Initialize the QDevice Net NSS certificate database. The default directory for the database is /etc/corosync/qdevice/net/. This directory has to be writable by the current user. It needs the QNetd CA certificate passed as the <b>-c</b> parameter. This certificate can be found on the server running QNetd in the file /etc/corosync/qnetd/nssdb/qnetd-cacert.crt.</dd> 
<dt><b>-m</b></dt> 
<dd>Import the cluster certificate and key from a pk12 file.</dd> 
<dt><b>-r</b></dt> 
<dd>Generate a certificate request. The certificate request is exported into /etc/corosync/qdevice/net/qdevice-net-node.crq. It is necessary to pass the cluster name using the <b>-n</b> parameter. The cluster name has to match the one defined in /etc/corosync/corosync.conf.</dd> 
<dt><b>-M</b></dt> 
<dd>Import a signed certificate and export a certificate with private key into pk12 file.</dd> 
<dt><b>-Q</b></dt> 
<dd>Use ssh/scp to properly set both <b>corosync-qnetd</b> and <b>corosync-qdevice</b> certificates on all nodes. It's highly recommended that you use an ssh agent, or ssh/scp will keep asking for a password - roughly 8 times the number of nodes.</dd> 
<dt><b>-c</b></dt> 
<dd>File with certificate to load.</dd> 
<dt><b>-S</b></dt> 
<dd>Alternative remote shell command to be use in place of ssh. If not specified, ssh is used.</dd> 
<dt><b>-C</b></dt> 
<dd>Alternative remote copy command to be use in place of scp. If not specified, scp is used.</dd> 
<dt><b>-n</b></dt> 
<dd>Name of the cluster.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>

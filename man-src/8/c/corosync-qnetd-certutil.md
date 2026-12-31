---
title: "corosync-qnetd-certutil(8)"
name: "corosync-qnetd-certutil"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qnetd-certutil/"
description: "corosync-qnetd-certutil – tool to generate qnetd TLS certificates"
---

<p>corosync-qnetd-certutil – tool to generate qnetd TLS certificates</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qnetd-certutil [-i|-s] [-c certificate] [-n cluster_name]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qnetd-certutil</b> is a frontend for the NSS certutil, it is used for generating the QNetd CA (Certificate Authority), server certificate and signing cluster certificate used by <b>corosync-qdevice</b> when using the model 'net'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Initialize the QNetd NSS certificate database and generate the QNetd CA and server certificates. The default directory for the database is /etc/corosync/qnetd. This directory must be writeable by the current user. The QNetd CA certificate is also exported into the file /etc/corosync/qnetd/nssdb/qnetd-cacert.crt.</dd> 
<dt><b>-s</b></dt> 
<dd>Sign the cluster certificate. It is necessary to pass the cluster name (as configured in corosync.conf) and the certificate request file - see options below. The signed certificate will be written to the file /etc/corosync/qnetd/nssdb/cluster-$ClusterName.crt</dd> 
<dt><b>-c</b></dt> 
<dd>Certificate request file to sign.</dd> 
<dt><b>-G</b></dt> 
<dd>Do not set group write bit for new files. This option has effect only when used together with <b>-i</b> option. It is useful when extended security is needed and it's viable to prohibit daemon to change its configuration. Expected usage is to first set owner of the /etc/corosync/qnetd directory to root:$COROQNETD with permissions 0750 and then create database (as a root):  <pre># corosync-qnetd-certutil -i -G</pre>  </dd> 
<dt><b>-n</b></dt> 
<dd>Name of the cluster.</dd>
</dl> <h2>NOTES</h2>
<p>If qnetd is executed by a non root user, /etc/corosync/qnetd and its subdirectories must be owned by (or have group access for) the given user. If <b>corosync-qnetd-certutil</b> is executed as root it tries to copy the owner and group of /etc/corosync/qnetd to all of the created files.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>

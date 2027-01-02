---
title: "masterha_conf_host(1)"
name: "masterha_conf_host"
section: "1"
letter: "m"
url: "/docs/linux/man/1-masterha_conf_host/"
description: "masterha_conf_host – Adding new host entry to, or removing existing host entry from a config file"
---

<p>masterha_conf_host – Adding new host entry to, or removing existing host entry from a config file</p> <h2>SYNOPSIS</h2>
<p>masterha_conf_host --command=add --conf=/etc/conf/masterha/app1.cnf --hostname=db101</p><pre><code> The following lines will be added to the conf file.
 [server_db101]
 hostname=db101</code></pre><p>masterha_conf_host --command=add --conf=/etc/conf/masterha/app1.cnf --hostname=db101 --block=100 --params="no_master=1;ignore_fail=1"</p><pre><code> The following lines will be added to the conf file.
 [server_100]
 hostname=db101
 no_master=1
 ignore_fail=1</code></pre><p>masterha_conf_host --command=delete --conf=/etc/conf/masterha/app1.cnf --block=server100</p><pre><code> Then entire block [server100] will be removed.</code></pre><p>See online reference (http://code.google.com/p/mysql-master-ha/wiki/masterha_conf_host) for details.</p><h2>DESCRIPTION</h2>
<p>See online reference (http://code.google.com/p/mysql-master-ha/wiki/masterha_conf_host) for details.</p>

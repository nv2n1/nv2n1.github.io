---
title: "masterha_master_switch(1)"
name: "masterha_master_switch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-masterha_master_switch/"
description: "masterha_master_switch – Switching MySQL master server to one of other slave servers"
---

<p>masterha_master_switch – Switching MySQL master server to one of other slave servers</p> <h2>SYNOPSIS</h2>
<p># For master failover</p><p>masterha_master_switch --master_state=dead --global_conf=/etc/masterha_default.cnf --conf=/usr/local/masterha/conf/app1.cnf --dead_master_host=host1</p><p># For online master switch</p><p>masterha_master_switch --master_state=alive --global_conf=/etc/masterha_default.cnf --conf=/usr/local/masterha/conf/app1.cnf</p><p>See online reference (http://code.google.com/p/mysql-master-ha/wiki/masterha_master_switch) for details.</p><h2>DESCRIPTION</h2>
<p>See online reference (http://code.google.com/p/mysql-master-ha/wiki/masterha_master_switch) for details.</p>

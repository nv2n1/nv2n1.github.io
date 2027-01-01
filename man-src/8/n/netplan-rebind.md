---
title: "netplan-rebind(8)"
name: "netplan-rebind"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-rebind/"
description: "netplan-rebind – rebind SR-IOV virtual functions to their driver"
---

<p>netplan-rebind – rebind SR-IOV virtual functions to their driver</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] rebind -h|--help</p><p>netplan [--debug] rebind [interfaces]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan rebind [interfaces]</b><b></b> rebinds SR-IOV virtual functions of given physical functions to their driver.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>interfaces</dt> 
<dd>Space-separated list of physical-function interface names.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-set</b><b></b>(8), <b></b><b>netplan-apply</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Danilo Egea Gondolfo (danilo.egea.gondolfo@canonical.com).</p>

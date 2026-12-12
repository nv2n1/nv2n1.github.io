---
title: "oscap-chroot(8)"
name: "oscap-chroot"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oscap-chroot/"
description: "oscap-chroot - Tool for offline SCAP evaluation of filesystems mounted at arbitrary paths."
---

oscap-chroot - Tool for offline SCAP evaluation of filesystems mounted at arbitrary paths.

<h2>Description</h2>

oscap-chroot runs oscap tool on it in a filesystem mounted at given path. Usage of the tool mimics usage and options of <a HREF="/docs/linux/man/8-oscap/">oscap</a>(8) tool. 

<h2>Usage</h2>

<h3>Evaluation of XCCDF content</h3>

$ oscap-chroot CHROOT_PATH xccdf eval [options] INPUT_CONTENT 

 supported oscap xccdf eval options are: 
&nbsp;&nbsp;--profile 
&nbsp;&nbsp;--tailoring-file 
&nbsp;&nbsp;--tailoring-id 
&nbsp;&nbsp;--cpe&nbsp;(external OVAL dependencies are not supported yet!) 
&nbsp;&nbsp;--oval-results 
&nbsp;&nbsp;--sce-results 
&nbsp;&nbsp;--check-engine-results 
&nbsp;&nbsp;--results 
&nbsp;&nbsp;--results-arf 
&nbsp;&nbsp;--report 
&nbsp;&nbsp;--skip-valid 
&nbsp;&nbsp;--fetch-remote-resources 
&nbsp;&nbsp;--progress 
&nbsp;&nbsp;--datastream-id 
&nbsp;&nbsp;--xccdf-id 
&nbsp;&nbsp;--benchmark-id

<h3>Evaluation of OVAL content</h3>

$ oscap-chroot image CHROOT_PATH oval eval [options] INPUT_CONTENT 

 supported oscap oval eval options are: 
&nbsp;&nbsp;--id 
&nbsp;&nbsp;--variables 
&nbsp;&nbsp;--directives 
&nbsp;&nbsp;--results 
&nbsp;&nbsp;--report 
&nbsp;&nbsp;--skip-valid 
&nbsp;&nbsp;--datastream-id 
&nbsp;&nbsp;--oval-id 
&nbsp;&nbsp;--probe-root

<h3>Collection of OVAL System Characteristic</h3>

$ oscap-chroot CHROOT_PATH oval collect [options] INPUT_CONTENT 

 supported oscap oval collect options are: 
&nbsp;&nbsp;--id 
&nbsp;&nbsp;--syschar 
&nbsp;&nbsp;--variables 
&nbsp;&nbsp;--skip-valid

<h2>Reporting Bugs</h2>

<pre>Please report bugs using <a rel="nofollow" HREF="https://github.com/OpenSCAP/openscap/issues">https://github.com/OpenSCAP/openscap/issues</a></pre>

<h2>Authors</h2>

<pre>Martin Preisler &lt;mpreisle [at] redhat.com&gt;</pre>

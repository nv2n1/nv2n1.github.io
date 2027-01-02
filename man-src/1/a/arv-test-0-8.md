---
title: "arv-test-0.8(1)"
name: "arv-test-0-8"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arv-test-0-8/"
description: "arv-test-0.8 – manual page for arv-test-0.8 0.8.23"
---

<p>arv-test-0.8 – manual page for arv-test-0.8 0.8.23</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>arv-test-0.8 [OPTION?]</dd>
</dl>
<p>Automated test utillity.</p> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>-n</b>, <b>--name=</b>&lt;pattern&gt;</dt> 
<dd>Device selection</dd> 
<dt><b>-t</b>, <b>--test=</b>&lt;pattern&gt;</dt> 
<dd>Test selection</dd> 
<dt><b>-c</b>, <b>--configuration=</b>&lt;path&gt;</dt> 
<dd>Alternative configuration</dd> 
<dt><b>-i</b>, <b>--iterations=</b>&lt;n_iter&gt;</dt> 
<dd>Number of test repetitions</dd> 
<dt><b>-s</b>, <b>--usb-mode=</b>{sync|async}</dt> 
<dd>USB device I/O mode</dd> 
<dt><b>-a</b>, <b>--cache-check</b></dt> 
<dd>Register cache check</dd> 
<dt><b>--packet-socket</b></dt> 
<dd>Enable use of packet socket</dd>
</dl>
<p><b>-d</b>, <b>--debug=</b>{&lt;category&gt;[:&lt;level&gt;][,...]|help}</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version</dd>
</dl>
<p>arv-test is an automated test utility that tries to exercise most of the Aravis functionalities. By default it runs all the tests on all the detected devices, but devices and tests can be selected using a glob pattern.</p>
<p>A default configuration file is bundled in the executable. An alternative one with entries specific to the camera you want to test can be specified.</p>

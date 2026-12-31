---
title: "eurephia_init(7)"
name: "eurephia_init"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephia_init/"
description: "eurephia_init – Initialisation utility for the eurephia OpenVPN plug-in."
---

<p>eurephia_init – Initialisation utility for the eurephia OpenVPN plug-in.</p> <h2>SYNOPSIS</h2>
<pre><code>eurephia_init [-V|--version] [-h|--help] [-l|--log &lt;filename&gt;] [-L|--log-level &lt;log level&gt;] [-N|--hash-threshold-min &lt;ms&gt;] [-M|--hash-threshold-max &lt;ms&gt;] [-D|--database-driver &lt;path&gt;] [-d|--database-args &lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This utility is only supposed to be used when installing eurephia. The purpose is to initialise the database eurephia will use, by setting up some standard configuration values and create an administrator account</p> <h2>OPTIONS</h2>
<p>Arguments used by eurephia_init:</p>
<dl> 
<dt><b>-V</b> | <b>--version</b></dt> 
<dd>Show version information</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>This help screen</dd> 
<dt><b>-l</b> | <b>--log</b> &lt;filename&gt;</dt> 
<dd>Log file for debugging</dd> 
<dt><b>-L</b> | <b>--log-level</b> &lt;log level&gt;</dt> 
<dd>Sets the log level</dd>
</dl>
<p><b>-N</b> | <b>--hash-threshold-min</b> &lt;ms&gt; : Benchmarking parameter, see below. Default 95ms</p>
<p><b>-M</b> | <b>--hash-threshold-max</b> &lt;ms&gt; : Benchmarking parameter, see below. Default 200ms</p>
<dl> 
<dt><b>-D</b> | <b>--database-driver</b> &lt;full path&gt;</dt> 
<dd>Full path to the database driver (Required)</dd> 
<dt><b>-d</b> | <b>--database-args</b> &lt;arguments&gt;</dt> 
<dd>Required database arguments for the driver (Required)</dd>
</dl> <h2>BENCHMARKING</h2>
<dl> 
<dt>During the initialisation this utility will benchmark the CPU power by doing multiple SHA512 hash calculations. This is to determinate the optimal rounds the password hashes should use on the current computer. To make it more difficult to brute force passwords, eurephia implements dynamic password hash rounds, based on a random number within in a given range. This benchmark will suggest an optimal range. To do this, two limits are defined, the shortest time and the longest time to be used for calculating a hash. The default values are 95ms and 200ms.</dt> 
 
<dt>If you want to modify those thresholds, you can do so with the <b>--hash-threshold-min</b> and <b>--hash-threshold-max</b> options. By increasing these numbers, you will allow the number of rounds to be increased.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>

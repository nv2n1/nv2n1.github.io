---
title: "rt-app(1)"
name: "rt-app"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rt-app/"
description: "rt-app – Test application for simulating a real-time periodic load"
---

<p>rt-app – Test application for simulating a real-time periodic load</p> <h2>SYNOPSIS</h2>
<pre><code>rt-app &lt;config-file&gt;</code></pre><h2>INTRODUCTION</h2>
<p><b>rt-app</b> is a test application that starts multiple periodic threads in order to simulate a real-time periodic load.</p>
<p>The code is currently maintained on GitHub: <i>https://github.com/scheduler-tools/rt-app</i> <br/>
</p> <h2>REQUIREMENTS</h2>
<p><b>rt-app</b> runs on GNU/Linux. It needs json-c to run, and a 3.14 or later linux kernel supporting the SCHED_DEADLINE policy (unless built without the optional libdl).</p> <h2>USAGE</h2>
<p><b>rt-app</b> <i>&lt;config_file&gt;</i> where config file is a full/relative path to a JSON file or &quot;-&quot; (without quotes) to read JSON data from stdin.</p>
<p>See <i>/usr/share/doc/rt-app/tutorial.txt</i> for details of the JSON config file format</p> <h2>SEE ALSO</h2>
<p><b>workgen</b> <i>&lt;config_file&gt;</i> can be used instead of rt-app directly. It allows more freedom in writing the JSON workload files, by having a less strict grammar which is useful for defining multiple similar events. It will parse, check and update the JSON workload file before passing it to rt-app. See <b>workgen</b>(7)</p>
<p>The python merge script ( <i>/usr/share/doc/rt-app/examples/merge.py</i> ) can be used to combine JSON snippets into the config file. e.g: <br/> <b>./merge.py</b> -o <i>combined.json global.json resources.json thread0.json thread1.json thread2.json thread3.json</i></p> <h2>FILES</h2>
<pre>Numerous example workloads and building blocks can be found in
<i>/usr/share/doc/rt-app/examples/*.json</i></pre>

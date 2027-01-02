---
title: "workgen(1)"
name: "workgen"
section: "1"
letter: "w"
url: "/docs/linux/man/1-workgen/"
description: "workgen – rt-app wrapper for simulating a real-time periodic load"
---

<p>workgen – rt-app wrapper for simulating a real-time periodic load</p> <h2>SYNOPSIS</h2>
<pre><code>workgen &lt;config-file&gt;</code></pre><h2>INTRODUCTION</h2>
<p><b>workgen</b> is a test application that starts multiple periodic threads in order to simulate a real-time periodic load. It is a wrapper for the rt-app program, which sanitises and preprocesses the JSON files describing the workload, before running rt-app.</p>

<pre>The code is currently maintained on GitHub:
<i>https://github.com/scheduler-tools/rt-app</i></pre> <h2>REQUIREMENTS</h2>
<p><b>workgen</b> runs on GNU/Linux. It needs python and json-c to run, and a 3.14 or later linux kernel supporting the SCHED_DEADLINE policy (unless built without the optional libdl).</p> <h2>USAGE</h2>
<p><b>workgen</b> <i>&lt;config_file&gt;</i> where config file is a full/relative path to a JSON file or &quot;-&quot; (without quotes) to read JSON data from stdin.</p>
<p><b>workgen</b> will parse, check and update the JSON-like file in order to strictly match the JSON grammar before calling rt-app to execute the sequence described in it.</p>
<p>workgen enables some freedom compared to stricter json grammar rules. For example,</p>
<p>- You don't have to ensure uniqueness of key in json object, workgen will check the file and ensure that each key is unique by appending an index if necessary. The feature is quite useful when you describe a sequence made of similar events e.g. a sequence of multiple sleep and run events.
<br/>
- Some values can be omitted and workgen will add them when it parses the file before starting the use case.</p>
<p>See <i>/usr/share/doc/rt-app/tutorial.txt</i> for details of the JSON config file format</p> <h2>SEE ALSO</h2>
<p><b>rt-app</b> <i>&lt;config_file&gt;</i> can be used directly.</p>
<p>The python merge script ( <i>/usr/share/doc/rt-app/examples/merge.py</i> ) can be used to combine JSON snippets into the config file. e.g: <br/> <b>./merge.py</b> -o <i>combined.json global.json resources.json thread0.json thread1.json thread2.json thread3.json</i></p> <h2>FILES</h2>
<pre>Numerous example workloads and building blocks can be found in
<i>/usr/share/doc/rt-app/examples/*.json</i></pre>

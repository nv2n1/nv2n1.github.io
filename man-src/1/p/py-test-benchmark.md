---
title: "py.test-benchmark(1)"
name: "py-test-benchmark"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py-test-benchmark/"
description: "pytest-benchmark – Tool for inspecting data from pytest benchmark fixture"
---

<p>pytest-benchmark – Tool for inspecting data from pytest benchmark fixture</p> <h2>DESCRIPTION</h2>
<p><b>pytest-benchmark</b> [-h [COMMAND]] [--storage URI] [--netrc [NETRC]] [--verbose] {help, list or compare}</p> <h3>commands:</h3>
<dl> 
<dt>help</dt> 

<dd>Display help and exit.</dd></dl>
<dl> 
<dt>list</dt> 

<dd>List saved runs.</dd></dl>
<dl> 
<dt>compare</dt> 

<dd>Compare saved runs. <p>The compare command takes almost all the --benchmark options from the pytest benchmark fixture, minus the prefix. A complete list can be found in the documentation.</p> </dd></dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>--verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>--netrc</b></dt> 
 
<dt><b>--storage</b></dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pytest-benchmark compare ‘Linux-CPython-3.5-64bit/*‘</dt> 

<dd>Loads all benchmarks ran with that interpreter. Note the special quoting that disables your shell’s glob expansion.</dd></dl>
<dl> 
<dt>pytest-benchmark compare 0001</dt> 

<dd>Loads first run from all the interpreters.</dd></dl>
<dl> 
<dt>pytest-benchmark compare /foo/bar/0001_abc.json /lorem/ipsum/0001_sir_dolor.json</dt> 

<dd>Loads runs from exactly those files.</dd></dl> <h2>COPYRIGHT</h2>
<p>This manual page is Copyright © 2018 Hugo Lefeuvre &lt;hle@debian.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p>

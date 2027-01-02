---
title: "spython_recipe(1)"
name: "spython_recipe"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spython_recipe/"
description: "spython_recipe – Singularity Python, Singularity Client"
---

<p>spython_recipe – Singularity Python, Singularity Client</p> <h2>DESCRIPTION</h2>
<p>usage: spython recipe [-h] [--entrypoint ENTRYPOINT] [--json] [--force]</p>
<dl> 
<dt>[--parser {auto,docker,singularity}]</dt> 
<dd>[--writer {auto,docker,singularity}] [files ...]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>the recipe input file and [optional] output file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--entrypoint</b> ENTRYPOINT</dt> 
<dd>define custom entry point and prevent discovery</dd> 
<dt><b>--json</b></dt> 
<dd>dump the (base) recipe content as json to the terminal</dd> 
<dt><b>--force</b></dt> 
<dd>if the output file exists, overwrite.</dd> 
<dt><b>--parser</b> {auto,docker,singularity}</dt> 
<dd>Is the input a Dockerfile or Singularity recipe?</dd> 
<dt><b>--writer</b> {auto,docker,singularity}</dt> 
<dd>Should we write to Dockerfile or Singularity recipe?</dd>
</dl>

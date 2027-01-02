---
title: "pyzor-migrate(1)"
name: "pyzor-migrate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyzor-migrate/"
description: "pyzor-migrate: – spam-catcher using a collaborative filtering network"
---

<p>pyzor-migrate: – spam-catcher using a collaborative filtering network</p> <h2>SYNOPSIS</h2>
<pre><code>pyzor-migrate [options]</code></pre><h2>DESCRIPTION</h2>
<p>This scripts allows migrating pyzor records between different engine types. It's arguments are pyzor's DSN, which differ according to the engine type. See pyzor documentation for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--se</b>=<i>SOURCE_ENGINE</i>, <b>--source-engine</b>=<i>SOURCE_ENGINE</i></dt> 
<dd>select source database backend</dd> 
<dt><b>--sd</b>=<i>SOURCE_DSN</i>, <b>--source-dsn</b>=<i>SOURCE_DSN</i></dt> 
<dd>data source DSN</dd> 
<dt><b>--de</b>=<i>DESTINATION_ENGINE</i>, <b>--destination-engine</b>=<i>DESTINATION_ENGINE</i></dt> 
<dd>select destination database backend</dd> 
<dt><b>--dd</b>=<i>DESTINATION_DSN</i>, <b>--destination-dsn</b>=<i>DESTINATION_DSN</i></dt> 
<dd>destination DSN</dd> 
<dt><b>--delete</b></dt> 
<dd>delete old records</dd>
</dl>

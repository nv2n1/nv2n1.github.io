---
title: "pwiz(1)"
name: "pwiz"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwiz/"
description: "pwiz – peewee model generator"
---

<p>pwiz – peewee model generator</p> <h2>SYNOPSIS</h2>
<pre><code>pwiz [options] database_name</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl>
<p><b>-H</b> HOST, <b>--host</b>=<i>HOST</i></p>
<p><b>-p</b> PORT, <b>--port</b>=<i>PORT</i></p>
<p><b>-u</b> USER, <b>--user</b>=<i>USER</i></p>
<p><b>-P</b>, <b>--password</b></p>
<dl> 
<dt><b>-e</b> ENGINE, <b>--engine</b>=<i>ENGINE</i></dt> 
<dd>Database type, e.g. sqlite, mysql, postgresql or cockroachdb. Default is &quot;postgresql&quot;.</dd>
</dl>
<p><b>-s</b> SCHEMA, <b>--schema</b>=<i>SCHEMA</i></p>
<dl> 
<dt><b>-t</b> TABLES, <b>--tables</b>=<i>TABLES</i></dt> 
<dd>Only generate the specified tables. Multiple table names should be separated by commas.</dd> 
<dt><b>-v</b>, <b>--views</b></dt> 
<dd>Generate model classes for VIEWs in addition to tables.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Add database information and other metadata to top of the generated file.</dd> 
<dt><b>-o</b>, <b>--preserve-order</b></dt> 
<dd>Model definition column ordering matches source table.</dd> 
<dt><b>-I</b>, <b>--ignore-unknown</b></dt> 
<dd>Ignore fields whose type cannot be determined.</dd> 
<dt><b>-L</b>, <b>--legacy-naming</b></dt> 
<dd>Use legacy table- and column-name generation.</dd>
</dl>

---
title: "rt-validator(8)"
name: "rt-validator"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-validator/"
description: "rt-validator – check and correct validity of records in RT's database"
---

<p>rt-validator – check and correct validity of records in RT's database</p> <h2>SYNOPSIS</h2>
<pre><code>    rt-validator --check
    rt-validator --check --verbose
    rt-validator --check --verbose --resolve
    rt-validator --check --verbose --resolve --force</code></pre><h2>DESCRIPTION</h2>
<p>This script checks integrity of records in RT's DB. May delete some invalid records or resurrect accidentally deleted.</p> <h2>OPTIONS</h2>
<dl> 
<dt>check</dt> 
<dd> <pre>    mandatory.
    it's equal to -c
    </pre> </dd> 
<dt>verbose</dt> 
<dd> <pre>    print additional info to STDOUT
    it's equal to -v
    </pre> </dd> 
<dt>resolve</dt> 
<dd> <pre>    enable resolver that can delete or create some records
    </pre> </dd> 
<dt>force</dt> 
<dd> <pre>    resolve without asking questions
    </pre> </dd> 
<dt>links-only</dt> 
<dd> <pre>    only run the Link validation routines, useful if you changed your Organization
    </pre> </dd> 
<dt>cgm-only</dt> 
<dd> <pre>    only run the CachedGroupMembers validation routines
    </pre> </dd>
</dl>

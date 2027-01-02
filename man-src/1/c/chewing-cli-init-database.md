---
title: "chewing-cli-init-database(1)"
name: "chewing-cli-init-database"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chewing-cli-init-database/"
description: "chewing-cli-init-database – Create a new dictionary file"
---

<p>chewing-cli-init-database – Create a new dictionary file</p> <h2>SYNOPSIS</h2>
<pre><code>chewing-cli init-database [-t|--db-type] [-n|--name] [-c|--copyright] [-l|--license] [-r|--version] [-u|--usage] [-s|--skip-invalid] [--fix] [--csv] [-h|--help] &lt;TSI_SRC&gt; &lt;OUTPUT&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Create a new dictionary file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--db-type</b> <i>&lt;DB_TYPE&gt;</i> [default: trie]</dt> 
<dd>Choose the underlying database implementation <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>trie</li> <li>sqlite</li>
</ul> <dl> 
<dt><b>-n</b>, <b>--name</b> <i>&lt;NAME&gt;</i> [default: 我的詞庫]</dt> 
<dd>Name of the phrase dictionary</dd> 
<dt><b>-c</b>, <b>--copyright</b> <i>&lt;COPYRIGHT&gt;</i> [default: Unknown]</dt> 
<dd>Copyright information of the dictionary</dd> 
<dt><b>-l</b>, <b>--license</b> <i>&lt;LICENSE&gt;</i> [default: Unknown]</dt> 
<dd>License information of the dictionary</dd> 
<dt><b>-r</b>, <b>--version</b> <i>&lt;VERSION&gt;</i> [default: 1.0.0]</dt> 
<dd>Version of the dictionary</dd> 
<dt><b>-u</b>, <b>--usage</b> <i>&lt;USAGE&gt;</i> [default: unknown]</dt> 
<dd>The usage type of the dictionary</dd> 
<dt><b>-s</b>, <b>--skip-invalid</b></dt> 
<dd>Skip invalid lines</dd> 
<dt><b>--fix</b></dt> 
<dd>Attempt to fix simple spelling errors</dd> 
<dt><b>--csv</b></dt> 
<dd>Read the dictionary source as CSV with header</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>&lt;<i>TSI_SRC</i>&gt;</dt> 
<dd>Path to the dictionary source file</dd> 
<dt>&lt;<i>OUTPUT</i>&gt;</dt> 
<dd>Path to the output file</dd>
</dl>

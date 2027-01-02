---
title: "ftvalid(1)"
name: "ftvalid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ftvalid/"
description: "ftvalid – font layout table validator"
---

<p>ftvalid – font layout table validator</p> <h2>SYNOPSIS</h2>
<pre><code>ftvalid [options] fontfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ftvalid</b> is an OpenType layout table validator.</p>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> index</i></dt> 
<dd>Select font index (default: 0).</dd> 
<dt><b>-t</b><i> validator</i></dt> 
<dd>Select validator. Available validators are <b>ot</b>, <b>gx</b>, and <b>ckern</b>.</dd>
<dd>Note that the availability of validators depends on compile-time options of FreeType (this is, whether the modules `otvalid' and `gxvalid' are compiled into the library).</dd></dl>
<dl> 
<dt><b>-T</b><i> tbls</i></dt> 
<dd>[ot, gx] Select sfnt table name tags to be validated. Use `:' to separate tags.</dd>
<dd>Supported tables in ot validator are <b>BASE</b>, <b>GDEF</b>, <b>GPOS</b>, <b>GSUB</b>, <b>JSTF</b>, and <b>MATH</b>.</dd> 
 
<dd>Supported tables in gx validator are <b>feat</b>, <b>mort</b>, <b>morx</b>, <b>bsln</b>, <b>just</b>, <b>kern</b>, <b>opbd</b>, <b>trak</b>, <b>prop</b>, and <b>lcar</b>.</dd> 
 
<dd>Example: <b>-T &quot;feat:morx&quot;</b></dd></dl>
<dl> 
<dt><b>-T</b><i> dialect</i></dt> 
<dd>[ckern] Select classic kern dialect for validation. Use `:' to separate dialect names. If more than one dialect is specified, all dialects are accepted when validating.</dd>
<dd>Supported dialects in ckern validator are <b>ms</b> and <b>apple</b>.</dd></dl>
<dl> 
<dt><b>-l</b></dt> 
<dd>List the layout-related SFNT tables available in the font file. The selected validator (with option <b>-t</b>) affects the list.</dd>
<dd>ckern is applicable to `kern' table only. Option <b>-L</b> lists dialects supported in ckern validator only if `kern' table is available in the font file.</dd></dl>
<dl> 
<dt><b>-V</b><i> level</i></dt> 
<dd>Validation level. Possible values are <b>0</b> (default), <b>1</b> (tight), and <b>2</b> (paranoid).</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>FT2_DEBUG</b></dt> 
<dd>You can specify `<i>component</i>:<i>level</i>' pairs for tracing. <i>level</i> must be in the range [1,7].</dd>
<dd>Available components for ot validator are <b>otvmodule</b>, <b>otvcommon</b>, <b>otvbase</b>, <b>otvgdef</b>, <b>otvgpos</b>, <b>otvgsub</b>, and <b>otvjstf</b>.</dd> 
 
<dd>Available components for gx validator are <b>gxvmodule</b>, <b>gxvcommon</b>, <b>gxvfeat</b>, <b>gxvmort</b>, <b>gxvmorx</b>, <b>gxvbsln</b>, <b>gxvjust</b>, <b>gxvkern</b>, <b>gxvopbd</b>, <b>gxvtrak</b>, <b>gxvprop</b>, and <b>gxvlcar</b>.</dd> 
 
<dd>Available component for ckern validator is <b>gxvkern</b> only.</dd> 
 
<dd>Example: <b>FT2_DEBUG=&quot;otvcommon:5 gxvkern:7&quot;</b></dd> 
 
<dd><b>FT2_DEBUG</b> only works if tracing support is compiled into FreeType.</dd></dl>

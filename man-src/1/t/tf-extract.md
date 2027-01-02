---
title: "tf-extract(1)"
name: "tf-extract"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tf-extract/"
description: "transfuse – Transfuse"
---

<p>transfuse – Transfuse</p> <h2>DESCRIPTION</h2>
<p>transfuse [options] [input-file] [output-file]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>shows this help</dd> 
<dt>-?</dt> 
<dd>shows this help</dd> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd>input file format: text, html, html-fragment, odt, odp, docx, pptx; defaults to auto</dd> 
<dt><b>-s</b>, <b>--stream</b></dt> 
<dd>stream format: apertium, visl; defaults to apertium</dd> 
<dt><b>-m</b>, <b>--mode</b></dt> 
<dd>operating mode: extract, inject, clean; default depends on executable used</dd> 
<dt><b>-d</b>, <b>--dir</b></dt> 
<dd>folder to store state in (implies <b>-k</b>); defaults to creating temporary</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>don't delete temporary folder after injection</dd> 
<dt><b>-K</b>, <b>--no-keep</b></dt> 
<dd>recreate state folder before extraction and delete it after injection</dd> 
<dt><b>-i</b>, <b>--input</b></dt> 
<dd>input file, if not passed as arg; default and - is stdin</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>output file, if not passed as arg; default and - is stdout</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information</dd>
</dl>

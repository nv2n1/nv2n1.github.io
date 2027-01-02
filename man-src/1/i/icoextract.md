---
title: "icoextract(1)"
name: "icoextract"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icoextract/"
description: "icoextract – extract icons from Windows PE files"
---

<p>icoextract – extract icons from Windows PE files</p> <h2>DESCRIPTION</h2>
<p>usage: icoextract [-h] [-V] [-n NUM] [-i ID] [-v] input output</p>
<p>Windows PE EXE icon extractor.</p> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>input filename (.exe/.dll/.mun)</dd> 
<dt>output</dt> 
<dd>output filename (.ico)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-n</b>, <b>--num</b> NUM</dt> 
<dd>index of icon to extract</dd> 
<dt><b>-i</b>, <b>--id</b> ID</dt> 
<dd>resource ID of icon to extract</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>enables debug logging</dd>
</dl> <h2>AUTHORS</h2><p> .B icoextract <br/> was primarily written by James Lu.</p>

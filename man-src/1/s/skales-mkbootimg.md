---
title: "skales-mkbootimg(1)"
name: "skales-mkbootimg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skales-mkbootimg/"
description: "skales-mkbootimg – Creates a boot.img for fastboot"
---

<p>skales-mkbootimg – Creates a boot.img for fastboot</p> <h2>SYNOPSIS</h2>
<pre><code>skales-mkbootimg [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--kernel</b>=<i>FILE</i></dt> 
<dd>Input kernel image</dd> 
<dt><b>--ramdisk</b>=<i>FILE</i></dt> 
<dd>Input ramdisk image</dd> 
<dt><b>--base</b>=<i>BASE</i></dt> 
<dd>Start address of kernel image</dd> 
<dt><b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to FILE</dd> 
<dt><b>--cmdline</b>=<i>CMDLINE</i></dt> 
<dd>Kernel command line</dd> 
<dt><b>--pagesize</b>=<i>PAGESIZE</i></dt> 
<dd>NAND pagesize [default: 2048]</dd> 
<dt><b>--board</b>=<i>BOARD</i></dt> 
<dd>Board identifier</dd> 
<dt><b>--ramdisk_base</b>=<i>RAMDISK_BASE</i></dt> 
<dd>Start address of ramdisk image</dd> 
<dt><b>--dt</b>=<i>FILE</i></dt> 
<dd>Input device tree image</dd>
</dl>

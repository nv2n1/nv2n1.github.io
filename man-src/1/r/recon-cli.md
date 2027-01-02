---
title: "recon-cli(1)"
name: "recon-cli"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recon-cli/"
description: "recon-cli – Allow the use of recon-ng from the command line"
---

<p>recon-cli – Allow the use of recon-ng from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>recon-cli [-h] [-v] [-w workspace] [-C command] [-c command] [-G] [-g name=value] [-M] [-m module] [-O] [-o name=value] [-x] [--no-version] [--no-analytics] [--no-marketplace] [--stealth] [--version] [--analytics]</code></pre><h2>DESCRIPTION</h2>
<p>If external shell scripting is preferred, recon-cli makes all of the functionality of the Recon-ng framework accessible from the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-w workspace</b></dt> 
<dd>load/create a workspace</dd> 
<dt><b>-C command</b></dt> 
<dd>runs a command at the global context</dd> 
<dt><b>-c command</b></dt> 
<dd>runs a command at the module context (pre-run)</dd> 
<dt><b>-G</b></dt> 
<dd>show available global options</dd> 
<dt><b>-g name=value</b></dt> 
<dd>set a global option (can be used more than once)</dd> 
<dt><b>-M</b></dt> 
<dd>show modules</dd> 
<dt><b>-m module</b></dt> 
<dd>specify the module</dd> 
<dt><b>-O</b></dt> 
<dd>show available module options</dd> 
<dt><b>-o name=value</b></dt> 
<dd>set a module option (can be used more than once)</dd> 
<dt><b>-x</b></dt> 
<dd>run the module</dd> 
<dt><b>--no-version</b></dt> 
<dd>disable version check (by default in Debian)</dd> 
<dt><b>--no-analytics</b></dt> 
<dd>disable analytics reporting (by default in Debian)</dd> 
<dt><b>--no-marketplace</b></dt> 
<dd>disable remote module management</dd> 
<dt><b>--stealth</b></dt> 
<dd>disable all passive requests (--no-*)</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--analytics</b></dt> 
<dd>enable Google analytics reporting  </dd>
</dl> <h2>AUTHORS</h2>
<p>Tim Tomes (@LaNMaSteR53) tjt1980[at]gmail.com</p>

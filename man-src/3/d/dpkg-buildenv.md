---
title: "Dpkg::BuildEnv(3)"
name: "dpkg-buildenv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildenv/"
description: "Dpkg::BuildEnv – track build environment"
---

<p>Dpkg::BuildEnv – track build environment</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildEnv module is used by dpkg-buildflags to track the build environment variables being used and modified.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>set($varname, $value)</dt> 
<dd>Update the build environment variable $varname with value $value. Record it as being accessed and modified.</dd> 
<dt>get($varname)</dt> 
<dd>Get the build environment variable $varname value. Record it as being accessed.</dd> 
<dt>has($varname)</dt> 
<dd>Return a boolean indicating whether the environment variable exists. Record it as being accessed.</dd> 
<dt>@list = <b>list_accessed()</b></dt> 
<dd>Returns a list of all environment variables that have been accessed.</dd> 
<dt>@list = <b>list_modified()</b></dt> 
<dd>Returns a list of all environment variables that have been modified.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>

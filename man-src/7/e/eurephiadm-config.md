---
title: "eurephiadm-config(7)"
name: "eurephiadm-config"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-config/"
description: "eurephiadm-config – Show and modify eurephia configuration settings"
---

<p>eurephiadm-config – Show and modify eurephia configuration settings</p> <h2>DESCRIPTION</h2>
<p>The config command let you add, change or delete configuration parameters in the eurephia database in an easy way. To be allowed to do so, you must have been granted 'config' access.</p> <h2>OPTIONS</h2>
<p>The following arguments are accepted:</p>
<dl> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all parameters set in the database</dd> 
<dt><b>-s</b> | <b>--set</b> &lt;key&gt; &lt;value&gt;</dt> 
<dd>Add or change a parameter.</dd> 
<dt><b>-D</b> | <b>--delete</b> &lt;key&gt;</dt> 
<dd>Remove the parameter.</dd> 
<dt>If no arguments is given, you can give a key name, and the associated value will be printed.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>

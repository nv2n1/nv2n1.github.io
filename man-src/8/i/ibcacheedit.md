---
title: "ibcacheedit(8)"
name: "ibcacheedit"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibcacheedit/"
description: "ibcacheedit – edit an ibnetdiscover cache"
---

<p>ibcacheedit - edit an ibnetdiscover cache</p> <h2>SYNOPSIS</h2>
<pre><code>ibcacheedit [options] &lt;orig.cache&gt; &lt;new.cache&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ibcacheedit allows users to edit an ibnetdiscover cache created through the <b>--cache</b> option in <b><a href="/docs/linux/man/8-ibnetdiscover/">ibnetdiscover</a>(8)</b> .</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--switchguid BEFOREGUID:AFTERGUID</b></b></dt> 
<dd>Specify a switchguid that should be changed. The before and after guid should be separated by a colon. On switches, port guids are identical to the switch guid, so port guids will be adjusted as well on switches.</dd> 
<dt><b><b>--caguid BEFOREGUID:AFTERGUID</b></b></dt> 
<dd>Specify a caguid that should be changed. The before and after guid should be separated by a colon.</dd> 
<dt><b><b>--sysimgguid BEFOREGUID:AFTERGUID</b></b></dt> 
<dd>Specify a sysimgguid that should be changed. The before and after guid should be spearated by a colon.</dd> 
<dt><b><b>--portguid NODEGUID:BEFOREGUID:AFTERGUID</b></b></dt> 
<dd>Specify a portguid that should be changed. The nodeguid of the port (e.g. switchguid or caguid) should be specified first, followed by a colon, the before port guid, another colon, then the after port guid. On switches, port guids are identical to the switch guid, so the switch guid will be adjusted as well on switches.</dd>
</dl><h3>Debugging flags</h3>
<p><b>-h, --help</b> show the usage message</p>
<p><b>-V, --version</b> show the version info.</p> <h2>AUTHORS</h2> <dl> 
<dt><b>Albert Chu</b></dt> 
<dd>&lt; &lt;chu11@llnl.gov&gt; &gt;</dd>
</dl>

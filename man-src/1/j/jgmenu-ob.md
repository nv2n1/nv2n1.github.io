---
title: "jgmenu-ob(1)"
name: "jgmenu-ob"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu-ob/"
description: "jgmenu-ob – convert openbox menu data to jgmenu flavoured CSV"
---

<p>jgmenu-ob – convert openbox menu data to jgmenu flavoured CSV</p> <h2>SYNOPSIS</h2>
<pre><code>jgmenu_run ob [--tag=&lt;tag&gt;] [--cmd=&lt;cmd&gt; | &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>jgmenu_run ob<i> converts openbox XML menu data to jgmenu</i> <i>flavoured CSV.</i> <i>If no &lt;file&gt;</i> or --cmd=&lt;cmd&gt;<i> is specified,</i> <i>~/.config/openbox/menu.xml</i> or /etc/xdg/openbox/menu.xml<i> will be used if they exist, giving</i> <i>higher precedence to the former.</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;file&gt;<i></i></b></dt> 
<dd>Specify openbox XML file.</dd>
</dl>

<dl> 
<dt><b>--cmd=&lt;cmd&gt;<i></i></b></dt> 
<dd>Specify command to produce openbox XML menu data.</dd>
</dl>

<dl> 
<dt><b>--tag=&lt;tag&gt;<i></i></b></dt> 
<dd>Specify value of root ^tag()<i>.</i> <i>This can be useful for pipemenus to avoid clashing tag-names</i></dd>
</dl>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>JGMENU_I18N<i></i></b></dt> 
<dd>See csv_i18n<i> in jgmenu(1) and jgmenu-i18n(1)</i></dd>
</dl>
 <h2>AUTHORS</h2>
<p>Johan Malm.</p>

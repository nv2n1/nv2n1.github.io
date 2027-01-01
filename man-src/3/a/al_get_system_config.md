---
title: "al_get_system_config(3)"
name: "al_get_system_config"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_system_config/"
description: "al_get_system_config – Allegro 5 API"
---

<p>al_get_system_config – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_CONFIG *al_get_system_config(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the system configuration structure. The returned configuration should not be destroyed with al_destroy_config(3alleg5). This is mainly used for configuring Allegro and its addons. You may populate this configuration before Allegro is installed to control things like the logging levels and other features.</p>
<p>Allegro will try to populate this configuration by loading a configuration file from a few different locations, in this order:</p>
<dl> 
<dt>•</dt> 
<dd><i>Unix only:</i> /etc/allegro5rc</dd> 
<dt>•</dt> 
<dd><i>Unix only:</i> $HOME/allegro5rc</dd> 
<dt>•</dt> 
<dd><i>Unix only:</i> $HOME/.allegro5rc</dd> 
<dt>•</dt> 
<dd>allegro5.cfg next to the executable</dd>
</dl>
<p>If multiple copies are found, then they are merged using al_merge_config_into(3alleg5).</p>
<p>The contents of this file are documented inside a prototypical allegro5.cfg that you can find in the root directory of the source distributions of Allegro. They are also reproduced below.</p>
<p>Note that Allegro will not look into that file unless you make a copy of it and place it next to your executable!</p>
<dl> 
 
<dd> <pre>__ALLEGRO_5_CFG
    </pre> </dd>
</dl>

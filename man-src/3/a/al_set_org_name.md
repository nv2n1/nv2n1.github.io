---
title: "al_set_org_name(3)"
name: "al_set_org_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_org_name/"
description: "al_set_org_name – Allegro 5 API"
---

<p>al_set_org_name – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_org_name(const char *org_name)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the global organization name.</p>
<p>The organization name is used by al_get_standard_path(3alleg5) to build the full path to an application’s files.</p>
<p>This function may be called before al_init(3alleg5) or al_install_system(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_org_name(3alleg5), al_set_app_name(3alleg5)</p>

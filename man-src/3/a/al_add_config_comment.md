---
title: "al_add_config_comment(3)"
name: "al_add_config_comment"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_add_config_comment/"
description: "al_add_config_comment – Allegro 5 API"
---

<p>al_add_config_comment – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_add_config_comment(ALLEGRO_CONFIG *config,
   const char *section, const char *comment)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Add a comment in a section of a configuration. If the section doesn’t yet exist, it will be created. The section can be NULL or “” for the global section.</p>
<p>The comment may or may not begin with a hash character. Any newlines in the comment string will be replaced by space characters.</p> <h2>SEE ALSO</h2>
<p>al_add_config_section(3alleg5)</p>

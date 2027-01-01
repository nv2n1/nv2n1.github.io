---
title: "al_register_assert_handler(3)"
name: "al_register_assert_handler"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_register_assert_handler/"
description: "al_register_assert_handler – Allegro 5 API"
---

<p>al_register_assert_handler – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_register_assert_handler(void (*handler)(char const *expr,
   char const *file, int line, char const *func))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a function to be called when an internal Allegro assertion fails. Pass NULL to reset to the default behaviour, which is to do whatever the standard assert() macro does.</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p>

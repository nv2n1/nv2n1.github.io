---
title: "al_make_path_canonical(3)"
name: "al_make_path_canonical"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_make_path_canonical/"
description: "al_make_path_canonical – Allegro 5 API"
---

<p>al_make_path_canonical – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_make_path_canonical(ALLEGRO_PATH *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Removes any leading `..' directory components in absolute paths. Removes all `.' directory components.</p>
<p>Note that this does <i>not</i> collapse “x/../y” sections into “y”. This is by design. If “/foo” on your system is a symlink to “/bar/baz”, then “/foo/../quux” is actually “/bar/quux”, not “/quux” as a naive removal of “..” components would give you.</p>

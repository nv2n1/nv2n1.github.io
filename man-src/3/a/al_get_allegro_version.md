---
title: "al_get_allegro_version(3)"
name: "al_get_allegro_version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_allegro_version/"
description: "al_get_allegro_version – Allegro 5 API"
---

<p>al_get_allegro_version – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
uint32_t al_get_allegro_version(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the (compiled) version of the Allegro library, packed into a single integer as groups of 8 bits in the form (major &lt;&lt; 24) | (minor &lt;&lt; 16) | (revision &lt;&lt; 8) | release.</p>
<p>You can use code like this to extract them:</p>
<dl> 
 
<dd> <pre>uint32_t version = al_get_allegro_version();
int major = version &gt;&gt; 24;
int minor = (version &gt;&gt; 16) &amp; 255;
int revision = (version &gt;&gt; 8) &amp; 255;
int release = version &amp; 255;
    </pre> </dd>
</dl>
<p>The release number is 0 for an unofficial version and 1 or greater for an official release. For example “5.0.2[1]” would be the (first) official 5.0.2 release while “5.0.2[0]” would be a compile of a version from the “5.0.2” branch before the official release.</p>

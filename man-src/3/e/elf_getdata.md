---
title: "elf_getdata(3)"
name: "elf_getdata"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getdata/"
description: "elf_getdata – Get washed data of section"
---

<p>elf_getdata – Get washed data of section</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Data * elf_getdata (Elf_Scn *scn, Elf_Data *data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getdata</b>() function allows the user to retrieve the data buffers of the section <i>scn</i> <br/> . There can be more than one buffer if the user explicitly added them. When a file is read the libelf library creates exactly one data buffer.</p>
<p>The first buffer in the list can be obtained by passing a null pointer in the parameter data. To get the next data buffer the previously returned value must be passed in the data parameter. If there are no more buffer left in the list a null pointer is returned.</p>
<p>If the data parameter is not a null pointer it must be a descriptor for a buffer associated with the section scn . If this is not the case a null pointer is returned. To facilitate error handling elf_getdata also returns a null pointer if the scn parameter is a null pointer.</p>

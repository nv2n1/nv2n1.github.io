---
title: "hal_malloc(3)"
name: "hal_malloc"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_malloc/"
description: "hal_malloc – Allocate space in the HAL shared memory area"
---

<p>hal_malloc – Allocate space in the HAL shared memory area</p>
 <h2>SYNTAX</h2>
<p> <br/> void *hal_malloc(long int <i>size</i>)</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>size</i></dt> 
<dd>Gives the size, in bytes, of the block.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_malloc</b> allocates a block of memory from the main HAL shared memory area. It should be used by all components to allocate memory for HAL pins and parameters. It allocates `size' bytes, and returns a pointer to the allocated space, or NULL (0) on error. The returned pointer will be properly aligned for any type HAL supports. A component should allocate during initialization all the memory it needs.</p>
<p>The allocator is very simple, and there is no `free'. The entire HAL shared memory area is freed when the last component calls <b>hal_exit</b>. This means that if you continuously install and remove one component while other components are present, you eventually will fill up the shared memory and an install will fail. Removing all components completely clears memory and you start fresh.</p>
 <h2>RETURN VALUE</h2>
<p>A pointer to the allocated space, which is properly aligned for any variable HAL supports. Returns NULL on error.</p>

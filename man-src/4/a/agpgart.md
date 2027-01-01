---
title: "agpgart(4)"
name: "agpgart"
section: "4"
letter: "a"
url: "/docs/linux/man/4-agpgart/"
description: "agp – generic interface to the Accelerated Graphics Port (AGP)"
---

<p><code>agp</code> – generic interface to the Accelerated Graphics Port (AGP)</p> <h2>SYNOPSIS</h2>
<pre><code>device agp</code></pre><h2>DESCRIPTION</h2>
<p>The <code>agp</code> driver provides uniform, abstract methods for controlling the following devices:</p>

<dl> 
<dt>Ali:</dt> 
<dd>M1541, M1621 and M1671 host to AGP bridges</dd> 
<dt>AMD:</dt> 
<dd>751, 761 and 762 host to AGP bridges</dd> 
<dt>ATI:</dt> 
<dd>RS100, RS200, RS250 and RS300 AGP bridges</dd> 
<dt>Intel:</dt> 
<dd>i820, i840, i845, i850, and i860 host to AGP bridges</dd> 
<dt>Intel:</dt> 
<dd>i810, i810-DC100, i810E, i815, 830M, 845G, 845M, 852GM, 852GME, 855GM, 855GME, 865G, 915G and 915GM SVGA controllers</dd> 
<dt>Intel:</dt> 
<dd>82443BX, 82443GX, 82443LX, 82815, 82820, 82830, 82840, 82845, 82845G, 82850, 82855, 82855GM, 82860, 82865, 82875P, E7205 and E7505 host to AGP bridges</dd> 
<dt>NVIDIA:</dt> 
<dd>nForce and nForce2 AGP controllers</dd> 
<dt>SiS:</dt> 
<dd>530, 540, 550, 620, 630, 645, 645DX, 648, 650, 651, 655, 661, 730, 735, 740, 741, 745, 746, 760 and 5591 host to AGP bridges</dd> 
<dt>VIA:</dt> 
<dd>3296, 82C597, 82C598, 82C691, 82C694X, 82C8363, 8235, 8237, 8361, 8367, 8371, 8377, 8501, 8601, 862x, 8633, 8653, 8703, 8753, 8754, 8763, 8783, KT880, PM800, PM880, PN800, PN880, PT880, XM266 and XN266 host to PCI bridges</dd>
</dl>
<p>The most common application of <code>agp</code> is for running <a href="/docs/linux/man/7-x/">X</a>(7) on the Intel i81x controllers.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) operations can be performed on /dev/agpgart, which are defined in <code>&lt;sys/agpio.h&gt;</code>:</p>
<dl> 
<dt><code>AGPIOC_INFO</code></dt> 
<dd>Returns state of the <code>agp</code> system. The result is a pointer to the following structure: <pre>typedef struct _agp_info {
	agp_version version;  /* version of the driver        */
	uint32_t bridge_id;   /* bridge vendor/device         */
	uint32_t agp_mode;    /* mode info of bridge          */
	off_t aper_base;      /* base of aperture             */
	size_t aper_size;     /* size of aperture             */
	size_t pg_total;      /* max pages (swap + system)    */
	size_t pg_system;     /* max pages (system)           */
	size_t pg_used;       /* current pages used           */
} agp_info;</pre> </dd> 
<dt><code>AGPIOC_ACQUIRE</code></dt> 
<dd>Acquire control of the AGP chipset for use by this client. Returns <code>EBUSY</code> if the AGP chipset is already acquired by another client.</dd> 
<dt><code>AGPIOC_RELEASE</code></dt> 
<dd>Release control of the AGP chipset. This does not unbind or free any allocated memory, which is the responsibility of the client to handle if necessary.</dd> 
<dt><code>AGPIOC_SETUP</code></dt> 
<dd>Enable the AGP hardware with the relevant mode. This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes the following structure: <pre>typedef struct _agp_setup {
	uint32_t agp_mode;    /* mode info of bridge */
} agp_setup;</pre> <p>The mode bits are defined in <code>&lt;sys/agpio.h&gt;</code>.</p> </dd> 
<dt><code>AGPIOC_ALLOCATE</code></dt> 
<dd>Allocate physical memory suitable for mapping into the AGP aperture. This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes the following structure: <pre>typedef struct _agp_allocate {
	int key;              /* tag of allocation            */
	size_t pg_count;      /* number of pages              */
	uint32_t type;        /* 0 == normal, other devspec   */
	uint32_t physical;    /* device specific (some devices
			       * need a phys address of the
			       * actual page behind the gatt
			       * table)                       */
} agp_allocate;</pre> <p>Returns a handle to the allocated memory.</p> </dd> 
<dt><code>AGPIOC_DEALLOCATE</code></dt> 
<dd>Free the previously allocated memory associated with the handle passed.</dd> 
<dt><code>AGPIOC_BIND</code></dt> 
<dd>Bind the allocated memory at given offset with the AGP aperture. Returns <code>EINVAL</code> if the memory is already bound or the offset is not at AGP page boundary. This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes the following structure: <pre>typedef struct _agp_bind {
	int key;         /* tag of allocation            */
	off_t pg_start;  /* starting page to populate    */
} agp_bind;</pre> <p>The tag of allocation is the handle returned by <code>AGPIOC_ALLOCATE</code>.</p> </dd> 
<dt><code>AGPIOC_UNBIND</code></dt> 
<dd>Unbind memory from the AGP aperture. Returns <code>EINVAL</code> if the memory is not bound. This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes the following structure: <pre>typedef struct _agp_unbind {
	int key;                /* tag of allocation         */
	uint32_t priority;      /* priority for paging out   */
} agp_unbind;</pre> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/agpgart</dt> 
<dd>AGP device node.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7) (ports/x11/xorg)</p> <h2>HISTORY</h2>
<p>The <code>agp</code> driver first appeared in FreeBSD 4.1.</p>

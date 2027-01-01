---
title: "mk48txx(4)"
name: "mk48txx"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mk48txx/"
description: "mk48txx – Mostek time-of-day clock driver"
---

<p><code>mk48txx</code> – Mostek time-of-day clock driver</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/eventhandler.h&gt;
#include &lt;sys/lock.h&gt;
#include &lt;sys/mutex.h&gt;
#include &lt;dev/mk48txx/mk48txxvar.h&gt;</code></pre><p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device mk48txx</p><h2>DESCRIPTION</h2>
<p>The <code>mk48txx</code> driver is a back-end for several models of Mostek time-of-day clock chips. It provides access methods to retrieve and set date and time for use with the “<code>clock</code>” KOBJ interface.</p>
<p>To tie an instance of this device to the system, use the <code>mk48txx_attach</code>() function and the mk48txx_softc structure defined as follows:</p>
<p><var>int</var> <code>mk48txx_attach</code>(<var>device_t dev</var>)</p> <pre>typedef uint8_t (*mk48txx_nvrd_t)(device_t dev, int off);
typedef void (*mk48txx_nvwr_t)(device_t dev, int off, uint8_t v);</pre> <pre>struct mk48txx_softc {
	struct resource	sc_res;
	struct mtx	sc_mtx;
	eventhandler_tag	sc_wet;
	const char	*sc_model;
	bus_size_t	sc_nvramsz;
	bus_size_t	sc_clkoffset;
	u_int		sc_year0;
	u_int		sc_flag;
	mk48txx_nvrd_t	sc_nvrd;
	mk48txx_nvwr_t	sc_nvwr;
};</pre> <dl> 
<dt><var>sc_res</var></dt> 
<dd>The bus resource used for accessing the chip's non-volatile memory (including the clock registers), which must be supplied by the front-end when using the default access methods (see below). Otherwise this member is optional.</dd> 
<dt><var>sc_mtx</var></dt> 
<dd>The hardware mutex used when accessing the chip's non-volatile memory (including the clock registers), which must be initialized with <code>MTX_DEF</code> by the front-end.</dd> 
<dt><var>sc_wet</var></dt> 
<dd>The event handler tag for the watchdog functionality, which is registered by the <code>mk48txx_attach</code>() function if supported by the chip and specified as part of the machine-dependent features (see below).</dd> 
<dt><var>sc_model</var></dt> 
<dd>The chip model which this instance should serve. This member must be set to one of “mk48t02”, “mk48t08”, “mk48t18”, or “mk48t59” by the front-end.</dd> 
<dt><var>sc_nvramsz</var></dt> 
<dd>The size of the non-volatile RAM in the Mostek chip, which is set by the <code>mk48txx_attach</code>() function.</dd> 
<dt><var>sc_clkoffset</var></dt> 
<dd>The offset into the control registers of the Mostek chip, which is set by the <code>mk48txx_attach</code>() function.</dd> 
<dt><var>sc_year0</var></dt> 
<dd>The year offset to be used with the ‘year’ counter of the clock, which must be set by the front-end. This value is generally dependent on the system configuration in which the clock device is mounted. For instance, on Sun Microsystems machines the convention is to have clock's two-digit year represent the year since 1968.</dd> 
<dt><var>sc_flag</var></dt> 
<dd>This flag is used to specify machine-dependent features. The following flags are supported: <dl> 
<dt><code>MK48TXX_NO_CENT_ADJUST</code></dt> 
<dd>If the resulting date retrieved with the “<code>clock_gettime() method</code>” would be earlier than January 1, 1970, the driver will assume that the chip's year counter actually represents a year in the 21st century. This behavior can be overridden by setting this flag, which causes the <code>mk48txx</code> driver to respect the clock's century bit instead.</dd> 
<dt><code>MK48TXX_WDOG_REGISTER</code></dt> 
<dd>When this flag is set, the <code>mk48txx</code> driver will register as a watchdog via the interface defined in watchdog(9) if supported by the specific chip model.</dd> 
<dt><code>MK48TXX_WDOG_ENABLE_WDS</code></dt> 
<dd>When this flag is set, the <code>mk48txx</code> driver will set the watchdog steering (WDS) bit when enabling the watchdog functionality of the chip. enabled (see the chip documentation for further information regarding the WDS bit).</dd> </dl> </dd> 
<dt><var>sc_nvread</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>sc_nvwrite</var></dt> 
<dd>These members specify the access methods for reading respectively writing clock device registers. The default, when <code>NULL</code> is passed as an access method, is to access the chip memory (and clock registers) as if they were direct-mapped using the specified bus resource. <p>Otherwise, the driver will call the respective function supplied by the front-end to perform the access, passing it the offset <var>off</var> of the chip memory (or clock register) location to be read from or written to, respectively.</p> </dd>
</dl> <h2>HARDWARE</h2>
<p>The following models are supported:</p>
 <dl> 
<dt>Mostek MK48T02</dt> <dd style="width: auto;"> </dd> 
<dt>Mostek MK48T08</dt> <dd style="width: auto;"> </dd> 
<dt>Mostek MK48T18</dt> <dd style="width: auto;"> </dd> 
<dt>Mostek MK48T59</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>mk48txx</code> driver appeared in NetBSD 1.5. The first FreeBSD version to include it was FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>mk48txx</code> driver was written for NetBSD by Paul Kranenburg &lt;<a href="mailto:pk@NetBSD.org">pk@NetBSD.org</a>&gt;. It was ported to FreeBSD by Thomas Moestl &lt;<a href="mailto:tmm@FreeBSD.org">tmm@FreeBSD.org</a>&gt; and later on improved by Marius Strobl &lt;<a href="mailto:marius@FreeBSD.org">marius@FreeBSD.org</a>&gt;.</p>

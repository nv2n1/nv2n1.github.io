---
title: "acpi_hpet(4)"
name: "acpi_hpet"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_hpet/"
description: "hpet – High Precision Event Timer driver"
---

<p><code>hpet</code> – High Precision Event Timer driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device acpi</p><p>The following tunables are settable from the loader(8):</p><dl> 
<dt><var>hint.hpet.</var><var>X</var><var>.allowed_irqs</var></dt> 
<dd>is a 32bit mask. Each set bit allows driver to use respective IRQ, if BIOS also set respective capability bit in comparator's configuration register. Default value is 0xffff0000, except some known broken hardware.</dd> 
<dt><var>hint.hpet.</var><var>X</var><var>.clock</var></dt> 
<dd>controls event timers functionality support. Setting to 0, disables it. Default value is 1.</dd> 
<dt><var>hint.hpet.</var><var>X</var><var>.legacy_route</var></dt> 
<dd>controls &quot;LegacyReplacement Route&quot; mode. If enabled, HPET will steal IRQ0 of i8254 timer and IRQ8 of RTC. Before using it, make sure that respective drivers are not using interrupts, by setting also: <pre>hint.attimer.0.clock=0
hint.atrtc.0.clock=0</pre> Default value is 0.</dd> 
<dt><var>hint.hpet.</var><var>X</var><var>.per_cpu</var></dt> 
<dd>controls how much per-CPU event timers should driver attempt to register. This functionality requires every comparator in a group to have own unshared IRQ, so it depends on hardware capabilities and interrupts configuration. Default value is 1.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This driver uses High Precision Event Timer hardware (part of the chipset, usually enumerated via ACPI) to supply kernel with one time counter and several (usually from 3 to 8) event timers. This hardware includes single main counter with known increment frequency (10MHz or more), and several programmable comparators (optionally with automatic reload feature). When value of the main counter matches current value of any comparator, interrupt can be generated. Depending on hardware capabilities and configuration, interrupt can be delivered as regular I/O APIC interrupt (ISA or PCI) in range from 0 to 31, or as Front Side Bus interrupt, alike to PCI MSI interrupts, or in so called &quot;LegacyReplacement Route&quot; HPET can steal IRQ0 of i8254 and IRQ8 of the RTC. Interrupt can be either edge- or level-triggered. In last case they could be safely shared with PCI IRQs. Driver prefers to use FSB interrupts, if supported, to avoid sharing. If it is not possible, it uses single sharable IRQ from PCI range. Other modes (LegacyReplacement and ISA IRQs) require special care to setup, but could be configured manually via device hints.</p>
<p>Event timers provided by the driver support both one-shot an periodic modes and irrelevant to CPU power states.</p>
<p>Depending on hardware capabilities and configuration, driver can expose each comparator as separate event timer or group them into one or several per-CPU event timers. In last case interrupt of every of those comparators within group is bound to specific CPU core. This is possible only when each of these comparators has own unsharable IRQ.</p> <h2>SEE ALSO</h2>
<p>acpi(4), apic(4), atrtc(4), attimer(4), eventtimers(4), timecounters(4)</p> <h2>HISTORY</h2>
<p>The <code>hpet</code> driver first appeared in FreeBSD 6.3. Support for event timers was added in FreeBSD 9.0.</p>

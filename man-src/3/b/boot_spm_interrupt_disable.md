---
title: "boot_spm_interrupt_disable(3)"
name: "boot_spm_interrupt_disable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boot_spm_interrupt_disable/"
description: "avr_boot – <avr/boot.h>: Bootloader Support Utilities"
---

<p>avr_boot – &lt;avr/boot.h&gt;: Bootloader Support Utilities</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BOOTLOADER_SECTION __attribute__ ((__section__('.bootloader')))
#define boot_spm_interrupt_enable()
#define boot_spm_interrupt_disable()
#define boot_is_spm_interrupt()
#define boot_rww_busy()
#define boot_spm_busy()
#define boot_spm_busy_wait()
#define GET_LOW_FUSE_BITS (0x0000)
#define GET_LOCK_BITS (0x0001)
#define GET_EXTENDED_FUSE_BITS (0x0002)
#define GET_HIGH_FUSE_BITS (0x0003)
#define boot_lock_fuse_bits_get(address)
#define boot_signature_byte_get(addr)
#define boot_page_fill(address, data)
#define boot_page_erase(address)
#define boot_page_write(address)
#define boot_rww_enable()
#define boot_lock_bits_set(lock_bits)
#define boot_page_fill_safe(address, data)
#define boot_page_erase_safe(address)
#define boot_page_write_safe(address)
#define boot_rww_enable_safe()
#define boot_lock_bits_set_safe(lock_bits)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/io.h&gt;
#include &lt;avr/boot.h&gt;
</pre>
<p>The macros in this module provide a C language interface to the bootloader support functionality of certain AVR processors. These macros are designed to work with all sizes of flash memory.</p>

<p>Global interrupts are not automatically disabled for these macros. It is left up to the programmer to do this. See the code example below. Also see the processor datasheet for caveats on having global interrupts enabled during writing of the Flash.</p>

<p><b>Note</b></p>
<p>Not all AVR processors provide bootloader support. See your processor datasheet to see if it provides bootloader support.</p>
<p><b>API Usage Example</b></p>
<p>The following code shows typical usage of the boot API.</p>

<pre>#include &lt;stdint.h&gt;
#include &lt;avr/interrupt.h&gt;
#include &lt;avr/pgmspace.h&gt;
void boot_program_page (uint32_t page, uint8_t *buf)
{
    // Disable interrupts.
    uint8_t sreg = SREG;
    cli();
    eeprom_busy_wait ();
    boot_page_erase (page);
    boot_spm_busy_wait ();      // Wait until the memory is erased.
    for (uint16_t i = 0; i &lt; SPM_PAGESIZE; i += 2)
    {
        // Set up little-endian word.
        uint16_t w = *buf++;
        w += (*buf++) &lt;&lt; 8;
        boot_page_fill (page + i, w);
    }
    boot_page_write (page);     // Store buffer in flash page.
    boot_spm_busy_wait();       // Wait until the memory is written.
    // Reenable RWW-section again. We need this if we want to jump back
    // to the application after bootloading.
    boot_rww_enable ();
    // Re-enable interrupts (if they were ever enabled).
    SREG = sreg;
}</pre> <h2>Macro Definition Documentation</h2> <h3>#define boot_is_spm_interrupt()</h3>
<p><b>Value:</b></p>
<pre>(__SPM_REG &amp; (uint8_t)_BV(SPMIE))</pre>

<p>Check if the SPM interrupt is enabled.</p> <h3>#define boot_lock_bits_set( lock_bits)</h3>
<p><b>Value:</b></p>
<pre>__boot_lock_bits_set(lock_bits)</pre>

<p>Set the bootloader lock bits.</p>

<p><b>Parameters</b></p>
<p><i>lock_bits</i> A mask of which Boot Loader Lock Bits to set.</p>
<p><b>Note</b></p>
<p>In this context, a 'set bit' will be written to a zero value. Note also that only BLBxx bits can be programmed by this command.</p>
<p>For example, to disallow the SPM instruction from writing to the Boot Loader memory section of flash, you would use this macro as such:</p>

<pre>boot_lock_bits_set (_BV (BLB11));</pre>
<p><b>Note</b></p>
<p>Like any lock bits, the Boot Loader Lock Bits, once set, cannot be cleared again except by a chip erase which will in turn also erase the boot loader itself.</p> <h3>#define boot_lock_bits_set_safe( lock_bits)</h3>
<p><b>Value:</b></p>
<pre>do { \
    boot_spm_busy_wait();                       \
    eeprom_busy_wait();                         \
    boot_lock_bits_set (lock_bits);             \
} while (0)</pre>

<p>Same as <b>boot_lock_bits_set()</b> except waits for eeprom and spm operations to complete before setting the lock bits.</p> <h3>#define boot_lock_fuse_bits_get( address)</h3>
<p><b>Value:</b></p>
<pre>(({                                           \
    uint8_t __result;                                      \
    __asm__ __volatile__                                   \
    (                                                      \
        &quot;sts %1, %2\n\t&quot;                                   \
        &quot;lpm %0, Z\n\t&quot;                                    \
        : &quot;=r&quot; (__result)                                  \
        : &quot;i&quot; (_SFR_MEM_ADDR(__SPM_REG)),                  \
          &quot;r&quot; ((uint8_t)(__BOOT_LOCK_BITS_SET)),           \
          &quot;z&quot; ((uint16_t)(address))                        \
    );                                                     \
    __result;                                              \
}))</pre>

<p>Read the lock or fuse bits at address.</p>

<p>Parameter address can be any of GET_LOW_FUSE_BITS, GET_LOCK_BITS, GET_EXTENDED_FUSE_BITS, or GET_HIGH_FUSE_BITS.</p>

<p><b>Note</b></p>
<p>The lock and fuse bits returned are the physical values, i.e. a bit returned as 0 means the corresponding fuse or lock bit is programmed.</p> <h3>#define boot_page_erase( address)</h3>
<p><b>Value:</b></p>
<pre>__boot_page_erase_normal(address)</pre>

<p>Erase the flash page that contains address.</p>

<p><b>Note</b></p>
<p>address is a byte address in flash, not a word address.</p> <h3>#define boot_page_erase_safe( address)</h3>
<p><b>Value:</b></p>
<pre>do { \
    boot_spm_busy_wait();                       \
    eeprom_busy_wait();                         \
    boot_page_erase (address);                  \
} while (0)</pre>

<p>Same as <b>boot_page_erase()</b> except it waits for eeprom and spm operations to complete before erasing the page.</p> <h3>#define boot_page_fill( address, data)</h3>
<p><b>Value:</b></p>
<pre>__boot_page_fill_normal(address, data)</pre>

<p>Fill the bootloader temporary page buffer for flash address with data word.</p>

<p><b>Note</b></p>
<p>The address is a byte address. The data is a word. The AVR writes data to the buffer a word at a time, but addresses the buffer per byte! So, increment your address by 2 between calls, and send 2 data bytes in a word format! The LSB of the data is written to the lower address; the MSB of the data is written to the higher address.</p> <h3>#define boot_page_fill_safe( address, data)</h3>
<p><b>Value:</b></p>
<pre>do { \
    boot_spm_busy_wait();                       \
    eeprom_busy_wait();                         \
    boot_page_fill(address, data);              \
} while (0)</pre>

<p>Same as <b>boot_page_fill()</b> except it waits for eeprom and spm operations to complete before filling the page.</p> <h3>#define boot_page_write( address)</h3>
<p><b>Value:</b></p>
<pre>__boot_page_write_normal(address)</pre>

<p>Write the bootloader temporary page buffer to flash page that contains address.</p>

<p><b>Note</b></p>
<p>address is a byte address in flash, not a word address.</p> <h3>#define boot_page_write_safe( address)</h3>
<p><b>Value:</b></p>
<pre>do { \
    boot_spm_busy_wait();                       \
    eeprom_busy_wait();                         \
    boot_page_write (address);                  \
} while (0)</pre>

<p>Same as <b>boot_page_write()</b> except it waits for eeprom and spm operations to complete before writing the page.</p> <h3>#define boot_rww_busy()</h3>
<p><b>Value:</b></p>
<pre>(__SPM_REG &amp; (uint8_t)_BV(__COMMON_ASB))</pre>

<p>Check if the RWW section is busy.</p> <h3>#define boot_rww_enable()</h3>
<p><b>Value:</b></p>
<pre>__boot_rww_enable()</pre>

<p>Enable the Read-While-Write memory section.</p> <h3>#define boot_rww_enable_safe()</h3>
<p><b>Value:</b></p>
<pre>do { \
    boot_spm_busy_wait();                       \
    eeprom_busy_wait();                         \
    boot_rww_enable();                          \
} while (0)</pre>

<p>Same as <b>boot_rww_enable()</b> except waits for eeprom and spm operations to complete before enabling the RWW mameory.</p> <h3>#define boot_signature_byte_get( addr)</h3>
<p><b>Value:</b></p>
<pre>  (({                              \
      uint8_t __result;                         \
      __asm__ __volatile__                      \
      (                                         \
        &quot;sts %1, %2&quot;   &quot;\n\t&quot;                   \
        &quot;lpm %0, Z&quot;                             \
        : &quot;=r&quot; (__result)                       \
        : &quot;i&quot; (_SFR_MEM_ADDR(__SPM_REG)),       \
          &quot;r&quot; ((uint8_t)(__BOOT_SIGROW_READ)),  \
          &quot;z&quot; ((uint16_t)(addr))                \
      );                                        \
      __result;                                 \
}))</pre>

<p>Read the Signature Row byte at address. For some MCU types, this function can also retrieve the factory-stored oscillator calibration bytes.</p>

<p>Parameter address can be 0-0x1f as documented by the datasheet.</p>
<p><b>Note</b></p>
<p>The values are MCU type dependent.</p> <h3>#define boot_spm_busy()</h3>
<p><b>Value:</b></p>
<pre>(__SPM_REG &amp; (uint8_t)_BV(__SPM_ENABLE))</pre>

<p>Check if the SPM instruction is busy.</p> <h3>#define boot_spm_busy_wait()</h3>
<p><b>Value:</b></p>
<pre>do{}while(boot_spm_busy())</pre>

<p>Wait while the SPM instruction is busy.</p> <h3>#define boot_spm_interrupt_disable()</h3>
<p><b>Value:</b></p>
<pre>(__SPM_REG &amp;= (uint8_t)~_BV(SPMIE))</pre>

<p>Disable the SPM interrupt.</p> <h3>#define boot_spm_interrupt_enable()</h3>
<p><b>Value:</b></p>
<pre>(__SPM_REG |= (uint8_t)_BV(SPMIE))</pre>

<p>Enable the SPM interrupt.</p> <h3>#define BOOTLOADER_SECTION __attribute__ ((__section__('.bootloader')))</h3>
<p>Used to declare a function or variable to be placed into a new section called .bootloader. This section and its contents can then be relocated to any address (such as the bootloader NRWW area) at link-time.</p> <h3>#define GET_EXTENDED_FUSE_BITS (0x0002)</h3>
<p>address to read the extended fuse bits, using boot_lock_fuse_bits_get</p> <h3>#define GET_HIGH_FUSE_BITS (0x0003)</h3>
<p>address to read the high fuse bits, using boot_lock_fuse_bits_get</p> <h3>#define GET_LOCK_BITS (0x0001)</h3>
<p>address to read the lock bits, using boot_lock_fuse_bits_get</p> <h3>#define GET_LOW_FUSE_BITS (0x0000)</h3>
<p>address to read the low fuse bits, using boot_lock_fuse_bits_get</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>

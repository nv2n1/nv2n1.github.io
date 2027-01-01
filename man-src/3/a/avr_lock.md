---
title: "avr_lock(3)"
name: "avr_lock"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avr_lock/"
description: "avr_lock – <avr/lock.h>: Lockbit Support"
---

<p>avr_lock – &lt;avr/lock.h&gt;: Lockbit Support</p>  <h2>Detailed Description</h2>
<p><b>Introduction</b></p>  <p>The Lockbit API allows a user to specify the lockbit settings for the specific AVR device they are compiling for. These lockbit settings will be placed in a special section in the ELF output file, after linking.</p>

<p>Programming tools can take advantage of the lockbit information embedded in the ELF file, by extracting this information and determining if the lockbits need to be programmed after programming the Flash and EEPROM memories. This also allows a single ELF file to contain all the information needed to program an AVR.</p>

<p>To use the Lockbit API, include the &lt;<b>avr/io.h</b>&gt; header file, which in turn automatically includes the individual I/O header file and the &lt;<b>avr/lock.h</b>&gt; file. These other two files provides everything necessary to set the AVR lockbits.</p>

<p><b>Lockbit API</b></p>  <p>Each I/O header file may define up to 3 macros that controls what kinds of lockbits are available to the user.</p>

<p>If __LOCK_BITS_EXIST is defined, then two lock bits are available to the user and 3 mode settings are defined for these two bits.</p>

<p>If __BOOT_LOCK_BITS_0_EXIST is defined, then the two BLB0 lock bits are available to the user and 4 mode settings are defined for these two bits.</p>

<p>If __BOOT_LOCK_BITS_1_EXIST is defined, then the two BLB1 lock bits are available to the user and 4 mode settings are defined for these two bits.</p>

<p>If __BOOT_LOCK_APPLICATION_TABLE_BITS_EXIST is defined then two lock bits are available to set the locking mode for the Application Table Section (which is used in the XMEGA family).</p>

<p>If __BOOT_LOCK_APPLICATION_BITS_EXIST is defined then two lock bits are available to set the locking mode for the Application Section (which is used in the XMEGA family).</p>

<p>If __BOOT_LOCK_BOOT_BITS_EXIST is defined then two lock bits are available to set the locking mode for the Boot Loader Section (which is used in the XMEGA family).</p>

<p>The AVR lockbit modes have inverted values, logical 1 for an unprogrammed (disabled) bit and logical 0 for a programmed (enabled) bit. The defined macros for each individual lock bit represent this in their definition by a bit-wise inversion of a mask. For example, the LB_MODE_3 macro is defined as:</p>

<pre>    #define LB_MODE_3  (0xFC)
`   
</pre>
<p>To combine the lockbit mode macros together to represent a whole byte, use the bitwise AND operator, like so:</p>

<pre>(LB_MODE_3 &amp; BLB0_MODE_2)
</pre>
<p>&lt;<b>avr/lock.h</b>&gt; also defines a macro that provides a default lockbit value: LOCKBITS_DEFAULT which is defined to be 0xFF.</p>

<p>See the AVR device specific datasheet for more details about these lock bits and the available mode settings.</p>

<p>A convenience macro, LOCKMEM, is defined as a GCC attribute for a custom-named section of &quot;.lock&quot;.</p>

<p>A convenience macro, LOCKBITS, is defined that declares a variable, __lock, of type unsigned char with the attribute defined by LOCKMEM. This variable allows the end user to easily set the lockbit data.</p>

<p><b>Note</b></p>
<p>If a device-specific I/O header file has previously defined LOCKMEM, then LOCKMEM is not redefined. If a device-specific I/O header file has previously defined LOCKBITS, then LOCKBITS is not redefined. LOCKBITS is currently known to be defined in the I/O header files for the XMEGA devices.</p>
<p><b>API Usage Example</b></p>  <p>Putting all of this together is easy:</p>

<pre>#include &lt;avr/io.h&gt;
LOCKBITS = (LB_MODE_1 &amp; BLB0_MODE_3 &amp; BLB1_MODE_4);
int main(void)
{
    return 0;
}</pre>
<p>Or:</p>

<pre>#include &lt;avr/io.h&gt;
unsigned char __lock __attribute__((section (&quot;.lock&quot;))) = 
    (LB_MODE_1 &amp; BLB0_MODE_3 &amp; BLB1_MODE_4);
int main(void)
{
    return 0;
}</pre>
<p>However there are a number of caveats that you need to be aware of to use this API properly.</p>

<p>Be sure to include &lt;<b>avr/io.h</b>&gt; to get all of the definitions for the API. The LOCKBITS macro defines a global variable to store the lockbit data. This variable is assigned to its own linker section. Assign the desired lockbit values immediately in the variable initialization.</p>

<p>The .lock section in the ELF file will get its values from the initial variable assignment ONLY. This means that you can NOT assign values to this variable in functions and the new values will not be put into the ELF .lock section.</p>

<p>The global variable is declared in the LOCKBITS macro has two leading underscores, which means that it is reserved for the &quot;implementation&quot;, meaning the library, so it will not conflict with a user-named variable.</p>

<p>You must initialize the lockbit variable to some meaningful value, even if it is the default value. This is because the lockbits default to a logical 1, meaning unprogrammed. Normal uninitialized data defaults to all locgial zeros. So it is vital that all lockbits are initialized, even with default data. If they are not, then the lockbits may not programmed to the desired settings and can possibly put your device into an unrecoverable state.</p>

<p>Be sure to have the -mmcu=<i>device</i> flag in your compile command line and your linker command line to have the correct device selected and to have the correct I/O header file included when you include &lt;<b>avr/io.h</b>&gt;.</p>

<p>You can print out the contents of the .lock section in the ELF file by using this command line:</p>

<pre>avr-objdump -s -j .lock &lt;ELF file&gt;
</pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>

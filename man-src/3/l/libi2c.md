---
title: "libi2c(3)"
name: "libi2c"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libi2c/"
description: "libi2c – publicly accessible functions provided by the i2c library"
---

<p>libi2c – publicly accessible functions provided by the i2c library</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/i2c.h&gt;
#include &lt;i2c/smbus.h&gt;
/* Universal SMBus transaction */
__s32 i2c_smbus_access(int file, char read_write, __u8 command,
                       int size, union i2c_smbus_data *data);
/* Simple SMBus transactions */
__s32 i2c_smbus_write_quick(int file, __u8 value);
__s32 i2c_smbus_read_byte(int file);
__s32 i2c_smbus_write_byte(int file, __u8 value);
__s32 i2c_smbus_read_byte_data(int file, __u8 command);
__s32 i2c_smbus_write_byte_data(int file, __u8 command, __u8 value);
__s32 i2c_smbus_read_word_data(int file, __u8 command);
__s32 i2c_smbus_write_word_data(int file, __u8 command, __u16 value);
__s32 i2c_smbus_process_call(int file, __u8 command, __u16 value);
/* Block SMBus (and non-SMBus) transactions */
__s32 i2c_smbus_read_block_data(int file, __u8 command, __u8 *values);
__s32 i2c_smbus_write_block_data(int file, __u8 command, __u8 length,
                                 const __u8 *values);
__s32 i2c_smbus_block_process_call(int file, __u8 command, __u8 length,
                                   __u8 *values);
__s32 i2c_smbus_read_i2c_block_data(int file, __u8 command, __u8 length,
                                    __u8 *values);
__s32 i2c_smbus_write_i2c_block_data(int file, __u8 command, __u8 length,
                                     const __u8 *values);</code></pre><h2>DESCRIPTION</h2>
<p>This library offers to user-space an SMBus-level API similar to the in-kernel one. Each function is a wrapper around the appropriate ioctl call for i2c-dev to process. The i2c-dev kernel driver will convert the ioctl to its in-kernel equivalent function call, and pass the result back to the user-space caller.</p>
<p><b>i2c_smbus_access()</b> is the universal function to run any SMBus transaction. You have to fill out and link the data structures yourself. It returns 0 on success, or a negative <b>errno</b> value on error. In practice you should never need to call this function directly, instead use one of the specific functions below, which will prepare the data and then call it for you.</p>
<p><b>i2c_smbus_write_quick()</b> runs an SMBus &quot;Quick command&quot; transaction.</p>
<p><b>i2c_smbus_write_byte()</b> runs an SMBus &quot;Send byte&quot; transaction.</p>
<p><b>i2c_smbus_write_byte_data()</b> runs an SMBus &quot;Write byte&quot; transaction.</p>
<p><b>i2c_smbus_write_word_data()</b> runs an SMBus &quot;Write word&quot; transaction.</p>
<p>These write transaction functions return 0 on success. On error, a negative <b>errno</b> value is returned.</p>
<p><b>i2c_smbus_read_byte()</b> runs an SMBus &quot;Receive byte&quot; transaction.</p>
<p><b>i2c_smbus_read_byte_data()</b> runs an SMBus &quot;Read byte&quot; transaction.</p>
<p><b>i2c_smbus_read_word_data()</b> runs an SMBus &quot;Read word&quot; transaction.</p>
<p><b>i2c_smbus_process_call()</b> runs an SMBus &quot;Process call&quot; transaction.</p>
<p>These read transaction functions return the read byte or word value on success. On error, a negative <b>errno</b> value is returned.</p>
<p><b>i2c_smbus_write_block_data()</b> runs an SMBus &quot;Block write&quot; transaction.</p>
<p><b>i2c_smbus_read_block_data()</b> runs an SMBus &quot;Block read&quot; transaction.</p>
<p><b>i2c_smbus_block_process_call()</b> runs an SMBus &quot;Block write-block read process call&quot; transaction.</p>
<p>These block transaction functions return 0 on success. On error, a negative <b>errno</b> value is returned. The block length is limited to 32 bytes.</p>
<p><b>i2c_smbus_write_i2c_block_data()</b> runs an &quot;I2C block write&quot; transaction. This is typically used to write to an EEPROM up to 4 kb in size.</p>
<p><b>i2c_smbus_read_i2c_block_data()</b> runs an &quot;I2C block read&quot; transaction. This is typically used to read from an EEPROM up to 4 kb in size.</p>
<p>While technically not part of the SMBus specification, these I2C block transactions are supported by many SMBus host controllers. These block transaction functions return 0 on success. On error, a negative <b>errno</b> value is returned. Like their SMBus counterparts, the block length is limited to 32 bytes.</p>
 <h2>DATA STRUCTURES</h2>
<p>Structure <b>i2c_smbus_ioctl_data</b> is used to send data to and retrieve data from the kernel through the i2c-dev driver. It will be filled out for you by <b>i2c_smbus_access()</b> so you do not need to care about the details.</p>
<p>Union <b>i2c_smbus_data</b> is used to store all possible SMBus data.</p>
<p>union <b>i2c_smbus_data</b> { <br/> <b>__u8</b> byte; <br/> <b>__u16</b> word; <br/> <b>__u8</b> block[I2C_SMBUS_BLOCK_MAX + 2]; <br/> };</p>
<p><b>block[0]</b> is used for length and the last byte is reserved. If you use the higher-level functions, this structure will be filled out for you so you do not have to care about the details. Only if you call <b>i2c_smbus_access()</b> directly, you need to fill it out yourself.</p>
 <h2>BUGS</h2>
<p>To report bugs or send fixes, please write to the Linux I2C mailing list &lt;linux-i2c@vger.kernel.org&gt; with Cc to the current maintainer: Jean Delvare &lt;jdelvare@suse.de&gt;.</p>
 <h2>AUTHOR</h2>
<p>Simon G. Vogl, Frodo Looijaard, Jean Delvare and others</p>

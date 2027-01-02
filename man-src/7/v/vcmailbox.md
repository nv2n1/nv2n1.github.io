---
title: "vcmailbox(7)"
name: "vcmailbox"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vcmailbox/"
description: "vcmailbox – the VideoCore mailbox property interface"
---

<p>vcmailbox – the VideoCore mailbox property interface</p> <h2>DESCRIPTION</h2>
<p>The mailbox can be used by the ARM on the Raspberry Pi to communicate with the VideoCore processor. From the command line, the <b>vcmailbox</b>(1) can be used for this purpose. The mailbox operates a simple request / response protocol:</p>
<dl> 
<dt>•</dt> 
<dd>The response overwrites the request.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The callee is not allowed to return a different buffer address, this allows the caller to make independent asynchronous requests.</dd>
</dl> <ul> <li>The buffer itself is 16-byte aligned as only the upper 28 bits of the address can be passed via the mailbox.</li> <li>All u64/u32/u16 values are in host CPU endian order.</li> <li>Unknown tags are ignored (the response bit will not be set).</li> <li>Response may include unsolicited tags.</li> <li>Response tag lengths may be longer than expected if additional information is provided in a future format.</li>
</ul> <ul> <li>The response is truncated to the provided buffer length.</li> <li>Incompatible changes require a new tag so that where the buffer is the size required by a previous version the truncated part should be readable as per the previous version.</li> <li>Response length indicates the desired length even when it is longer than the buffer size filled.</li> <li>Tag value length can be used to infer the version of the request/response.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Tags should be processed in order except where an interface requires multiple tags for a single operation (like the frame buffer).</dd>
</dl> <h3>Mailbox messages</h3>
<dl> 
<dt>•</dt> 
<dd>The mailbox interface has 28 bits (MSB) available for the value and 4 bits (LSB) for the channel.</dd>
</dl> <ul> <li>Request message: 28 bits (MSB) buffer address</li> <li>Response message: 28 bits (MSB) buffer address</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Channels 8 and 9 are used.</dd>
</dl> <ul> <li>Channel 8: Request from ARM for response by VC</li> <li>Channel 9: Request from VC for response by ARM (none currently defined)</li>
</ul> <h3>Buffer contents</h3>
<dl> 
<dt><b>u32</b></dt> 
<dd>buffer size in bytes (including the header values, the end tag and padding)</dd> 
<dt><b>u32</b></dt> 
<dd>buffer request/response code</dd>
</dl> <p>Request codes:</p>
<dl> 
<dt><b>0x00000000</b></dt> 
<dd>process request</dd> 
<dt><b></b></dt> 
<dd>All other values reserved</dd>
</dl>
<p>Response codes:</p>
<dl> 
<dt><b>0x80000000</b></dt> 
<dd>request successful</dd> 
<dt><b>0x80000001</b></dt> 
<dd>error parsing request buffer (partial response)</dd> 
<dt><b></b></dt> 
<dd>All other values reserved</dd>
</dl> <dl> 
<dt><b>u8...</b></dt> 
<dd>sequence of concatenated tags</dd> 
<dt><b>u32</b></dt> 
<dd>0x0 (end tag)</dd> 
<dt><b>u8...</b></dt> 
<dd>padding</dd>
</dl> <h3>Tag format</h3>
<dl> 
<dt><b>u32</b></dt> 
<dd>tag identifier</dd> 
<dt><b>u32</b></dt> 
<dd>value buffer size in bytes</dd> 
<dt><b>u32</b></dt> 
<dd>Request codes:</dd>
</dl> <dl> 
<dt><b>b31 clear</b></dt> 
<dd>request</dd> 
<dt><b>b30-b0</b></dt> 
<dd>reserved</dd>
<dd>Response codes:</dd></dl> <dl> 
<dt><b>b31 set</b></dt> 
<dd>response</dd> 
<dt><b>b30-b0</b></dt> 
<dd>value length in bytes</dd>
</dl> <dl> 
<dt><b>u8...</b></dt> 
<dd>value buffer</dd> 
<dt><b>u8...</b></dt> 
<dd>padding to align the tag to 32 bits.</dd>
</dl> <h2>VIDEOCORE TAGS</h2> <h3>Get firmware revision</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00000001</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>firmware revision</dd>
</dl> <h2>HARDWARE TAGS</h2> <h3>Get board model</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010001</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>board model</dd>
</dl> <h3>Get board revision</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010002</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>board revision</dd>
</dl> <h3>Get board MAC address</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010003</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>6 bytes</dd>
</dl> <dl> 
<dt><b>u8...</b></dt> 
<dd>MAC address in network byte order</dd>
</dl> <h3>Get board serial</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010004</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u64</b></dt> 
<dd>board serial</dd>
</dl> <h3>Get ARM memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010005</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>base address in bytes</dd> 
<dt><b>u32</b></dt> 
<dd>size in bytes</dd>
</dl> <p>Future formats may specify multiple base+size combinations.</p> <h3>Get VC memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010006</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>base address in bytes</dd> 
<dt><b>u32</b></dt> 
<dd>size in bytes</dd>
</dl> <p>Future formats may specify multiple base+size combinations.</p> <h3>Get clocks</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00010007</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>variable bytes (multiple of 8)</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>parent clock id (0 for a root clock)</dd> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>(repeated)</b></dt> 

</dl> <p>Returns all clocks that exist <i>in top-down, breadth-first order</i>. Clocks that depend on another clock should be defined as children of that clock. Clocks that depend on no other clocks should have no parent. Clock IDs are as in the <b>CLOCK TAGS</b> section below.</p> <h2>CONFIG TAGS</h2> <h3>Get command line</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00050001</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>variable bytes</dd>
</dl> <dl> 
<dt><b>u8...</b></dt> 
<dd>ASCII command line string</dd>
</dl> <p>Caller should not assume the string is null terminated.</p> <h2>SHARED RESOURCE MANAGEMENT TAGS</h2> <h3>Get DMA channels</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00060001</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>mask</dd>
</dl> <dl> 
<dt><b>Bits 0-15</b></dt> 
<dd>DMA channels 0-15 (0=do not use, 1=usable)</dd> 
<dt><b>Bits 16-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <p>Caller assumes that the VC has enabled all the usable DMA channels.</p> <h2>POWER TAGS</h2> <h3>Unique device IDs</h3>
<dl> 
<dt><b>0x00000000</b></dt> 
<dd>SD Card</dd> 
<dt><b>0x00000001</b></dt> 
<dd>UART0</dd> 
<dt><b>0x00000002</b></dt> 
<dd>UART1</dd> 
<dt><b>0x00000003</b></dt> 
<dd>USB HCD</dd> 
<dt><b>0x00000004</b></dt> 
<dd>I2C0</dd> 
<dt><b>0x00000005</b></dt> 
<dd>I2C1</dd> 
<dt><b>0x00000006</b></dt> 
<dd>I2C2</dd> 
<dt><b>0x00000007</b></dt> 
<dd>SPI</dd> 
<dt><b>0x00000008</b></dt> 
<dd>CCP2TX</dd> 
<dt><b>0x00000009</b></dt> 
<dd>Unknown (RPi4)</dd> 
<dt><b>0x0000000a</b></dt> 
<dd>Unknown (RPi4)</dd>
</dl> <h3>Get power state</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00020001</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=device exists, 1=device does not exist</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <p>Response indicates current state.</p> <h3>Get timing</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00020002</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd> 
<dt><b>u32</b></dt> 
<dd>enable wait time in microseconds</dd>
</dl> <p>Response indicates wait time required after turning a device on before power is stable. Returns 0 wait time if the device does not exist.</p> <h3>Set power state</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00028001</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=do not wait, 1=wait</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use (set to 0)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>device id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=device exists, 1=device does not exist</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <p>Response indicates new state, with/without waiting for the power to become stable.</p> <h2>CLOCK TAGS</h2> <h3>Unique clock IDs</h3>
<dl> 
<dt><b>0x00000000</b></dt> 
<dd>reserved</dd> 
<dt><b>0x00000001</b></dt> 
<dd>EMMC</dd> 
<dt><b>0x00000002</b></dt> 
<dd>UART</dd> 
<dt><b>0x00000003</b></dt> 
<dd>ARM</dd> 
<dt><b>0x00000004</b></dt> 
<dd>CORE</dd> 
<dt><b>0x00000005</b></dt> 
<dd>V3D</dd> 
<dt><b>0x00000006</b></dt> 
<dd>H264</dd> 
<dt><b>0x00000007</b></dt> 
<dd>ISP</dd> 
<dt><b>0x00000008</b></dt> 
<dd>SDRAM</dd> 
<dt><b>0x00000009</b></dt> 
<dd>PIXEL</dd> 
<dt><b>0x0000000a</b></dt> 
<dd>PWM</dd> 
<dt><b>0x0000000b</b></dt> 
<dd>HEVC</dd> 
<dt><b>0x0000000c</b></dt> 
<dd>EMMC2</dd> 
<dt><b>0x0000000d</b></dt> 
<dd>M2MC</dd> 
<dt><b>0x0000000e</b></dt> 
<dd>PIXEL_BVB</dd>
</dl>
<p>All clocks are the <i>base clocks</i> for those peripherals, e.g. 3MHz for UART, 50/100MHz for EMMC, not the dividers applied using the peripheral.</p> <h3>Get clock state</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030001</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=clock exists, 1=clock does not exist</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <h3>Set clock state</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00038001</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=clock exists, 1=clock does not exist</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use (set to 0)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bit 1</b></dt> 
<dd>0=clock exists, 1=clock does not exist</dd> 
<dt><b>Bits 2-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <h3>Get clock rate</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030002</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>rate (in Hz)</dd>
</dl> <p>Next enable rate should be returned even if the clock is not running. A rate of 0 is returned if the clock does not exist.</p> <h3>Set clock rate</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00038002</dd> 
<dt><b>Request:</b></dt> 
<dd>12 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>rate (in Hz)</dd> 
<dt><b>u32</b></dt> 
<dd>skip setting turbo</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>rate (in Hz)</dd>
</dl> <p>Next supported enable rate should be returned even if the clock is not running. A rate of 0 is returned if the clock does not exist. The clock rate may be clamped to the supported range.</p>
<p>By default when setting arm freq above default, other turbo settings will be enabled (e.g. voltage, sdram and gpu frequencies). You can disable this effect by setting &quot;skip setting turbo&quot; to 1.</p> <h3>Get max clock rate</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030004</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>rate (in Hz)</dd>
</dl> <p>Return the maximum supported clock rate for the given clock. Clocks should not be set higher than this.</p> <h3>Get min clock rate</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030007</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>clock id</dd> 
<dt><b>u32</b></dt> 
<dd>rate (in Hz)</dd>
</dl> <p>Return the minimum supported clock rate for the given clock. This may be used when idle.</p> <h3>Get turbo</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030009</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>id</dd> 
<dt><b>u32</b></dt> 
<dd>level</dd>
</dl> <p>Get the turbo state for index id. id should be 0. level will be zero for non-turbo and one for turbo.</p> <h3>Set turbo</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00038009</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>id</dd> 
<dt><b>u32</b></dt> 
<dd>level</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>id</dd> 
<dt><b>u32</b></dt> 
<dd>level</dd>
</dl> <p>Set the turbo state for index id. id should be zero. level will be zero for non-turbo and one for turbo. This will cause GPU clocks to be set to maximum when enabled and minimum when disabled.</p> <h2>VOLTAGE TAGS</h2> <h3>Unique voltage IDs</h3>
<dl> 
<dt><b>0x00000000</b></dt> 
<dd>reserved</dd> 
<dt><b>0x00000001</b></dt> 
<dd>Core</dd> 
<dt><b>0x00000002</b></dt> 
<dd>SDRAM_C</dd> 
<dt><b>0x00000003</b></dt> 
<dd>SDRAM_P</dd> 
<dt><b>0x00000004</b></dt> 
<dd>SDRAM_I</dd>
</dl> <h3>Get voltage</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030003</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd> 
<dt><b>u32</b></dt> 
<dd>value (offset from 1.2V in units of 0.025V)</dd>
</dl> <p>The voltage value may be clamped to the supported range. A value of 0x80000000 means the id was not valid.</p> <h3>Set voltage</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00038003</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd> 
<dt><b>u32</b></dt> 
<dd>value (offset from 1.2V in units of 0.025V)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd> 
<dt><b>u32</b></dt> 
<dd>value (offset from 1.2V in units of 0.025V)</dd>
</dl> <p>The voltage value may be clamped to the supported range. A value of 0x80000000 means the id was not valid.</p> <h3>Get max voltage</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030005</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd> 
<dt><b>u32</b></dt> 
<dd>value (offset from 1.2V in units of 0.025V)</dd>
</dl> <p>Return the maximum supported voltage rate for the given id. Voltages should not be set higher than this.</p> <h3>Get min voltage</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030008</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>voltage id</dd> 
<dt><b>u32</b></dt> 
<dd>value (offset from 1.2V in units of 0.025V)</dd>
</dl> <p>Return the minimum supported voltage rate for the given id. This may be used when idle.</p> <h3>Get temperature</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030006</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>temperature id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>temperature id</dd> 
<dt><b>u32</b></dt> 
<dd>value</dd>
</dl> <p>Return the temperature of the SoC in thousandths of a degree C. id should be zero.</p> <h3>Get max temperature</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0003000a</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>temperature id</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>temperature id</dd> 
<dt><b>u32</b></dt> 
<dd>value</dd>
</dl> <p>Return the maximum safe temperature of the SoC in thousandths of a degree C. id should be zero. Overclock may be disabled above this temperature.</p> <h3>Allocate memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0003000c</dd> 
<dt><b>Request:</b></dt> 
<dd>12 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>size</dd> 
<dt><b>u32</b></dt> 
<dd>alignment</dd> 
<dt><b>u32</b></dt> 
<dd>flags</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>handle</dd>
</dl> <p>Allocates contiguous memory on the GPU. size and alignment are in bytes. flags contain:</p>

<table> <tr> <td>Name</td> <td>Value</td> <td>Comments</td> </tr> <tr> <td>_</td> <td>_</td> <td>_</td> </tr> <tr> <td>MEM_FLAG_NORMAL</td> <td>0</td> <td>normal allocating alias; don't use from ARM</td> </tr> <tr> <td>MEM_FLAG_DISCARDABLE</td> <td>1 &lt;&lt; 0</td> <td>can be resized to 0 at any time; use for cached data</td> </tr> <tr> <td>MEM_FLAG_DIRECT</td> <td>1 &lt;&lt; 2</td> <td>0xC alias uncached</td> </tr> <tr> <td>MEM_FLAG_COHERENT</td> <td>1 &lt;&lt; 3</td> <td>0x8 alias; non-allocating in L2 but coherent</td> </tr> <tr> <td>MEM_FLAG_L1_NONALLOCATING</td> <td>3 &lt;&lt; 2</td> <td>Allocating in L2</td> </tr> <tr> <td>MEM_FLAG_ZERO</td> <td>1 &lt;&lt; 4</td> <td>Initialise buffer to all zeros</td> </tr> <tr> <td>MEM_FLAG_NO_INIT</td> <td>1 &lt;&lt; 5</td> <td>Don't initialise; default is initialise to all ones</td> </tr> <tr> <td>MEM_FLAG_HINT_PERMALOCK</td> <td>1 &lt;&lt; 6</td> <td>Likely to be locked for long periods of time</td> </tr>
</table> <h3>Lock memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0003000d</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>handle</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bus address</dd>
</dl> <p>Lock buffer in place, and return a bus address. Must be done before memory can be accessed</p> <h3>Unlock memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0003000e</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>handle</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>status</dd>
</dl> <p>Unlock buffer. It retains contents, but may move. Needs to be locked before next use. status=0 is success.</p> <h3>Release Memory</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0003000f</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>handle</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>status</dd>
</dl> <p>Free the memory buffer. status=0 is success.</p> <h3>Execute Code</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030010</dd> 
<dt><b>Request:</b></dt> 
<dd>28 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>function pointer</dd> 
<dt><b>u32</b></dt> 
<dd>r0</dd> 
<dt><b>u32</b></dt> 
<dd>r1</dd> 
<dt><b>u32</b></dt> 
<dd>r2</dd> 
<dt><b>u32</b></dt> 
<dd>r3</dd> 
<dt><b>u32</b></dt> 
<dd>r4</dd> 
<dt><b>u32</b></dt> 
<dd>r5</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>r0</dd>
</dl> <p>Calls the function at given (bus) address and with arguments given. E.g. r0 = fn(r0, r1, r2, r3, r4, r5); It blocks until call completes. The (GPU) instruction cache is implicitly flushed. Setting the lsb of function pointer address will suppress the instruction cache flush if you know the buffer hasn't changed since last execution.</p> <h3>Get Dispmanx Resource mem handle</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030014</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>dispmanx resource handle</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>0 is successful</dd> 
<dt><b>u32</b></dt> 
<dd>mem handle for resource</dd>
</dl> <p>Gets the mem_handle associated with a created dispmanx resource. This can be locked and the memory directly written from the arm to avoid having to copy the image data to GPU.</p> <h3>Get EDID block</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00030020</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>block number</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>136 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>block number</dd> 
<dt><b>u32</b></dt> 
<dd>status</dd> 
<dt><b>u8...</b></dt> 
<dd>EDID block</dd>
</dl> <p>This reads the specified EDID block from attached HDMI/DVI device. There will always be at least one block of 128 bytes, but there may be additional blocks. You should keep requesting blocks (starting from 0) until the status returned is non-zero.</p> <h2>FRAME BUFFER TAGS</h2>
<ul> <li>All tags in the request are processed in one operation.</li> <li>It is not valid to mix Test tags with Get/Set tags in the same operation and no tags will be returned.</li> <li>Get tags will be processed after all Set tags.</li> <li>If an allocate buffer tag is omitted when setting parameters, then no change occurs unless it can be accommodated without changing the buffer base or size.</li> <li>When an allocate buffer response is returned, the old buffer area (if the base or size has changed) is implicitly freed.</li>
</ul>
<p>For example:</p>
<dl> 
<dt>1.</dt> 
<dd>The current values/defaults are loaded into a temporary struct</dd> 
<dt>2.</dt> 
<dd>The tags are used to overwrite some or all of the values</dd> 
<dt>3.</dt> 
<dd>Validation of Test/Set tags occurs</dd> 
<dt>4.</dt> 
<dd>The Set changes are applied and responses based on the requested Get/Test/Set tags are written to the buffer Duplicating the same tag in one request/response is prohibited. The expected result is either an error or implementation specified undefined behaviour (such as only using the last instance of the tag).</dd>
</dl> <h3>Allocate buffer</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040001</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>alignment in bytes</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>frame buffer base address in bytes</dd> 
<dt><b>u32</b></dt> 
<dd>frame buffer size in bytes</dd>
</dl> <p>If the requested alignment is unsupported then the current base and size (which may be 0 if not allocated) is returned and no change occurs.</p> <h3>Release buffer</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048001</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>0 bytes</dd>
</dl>
<p>Releases and disables the frame buffer.</p> <h3>Blank screen</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040002</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bits 1-31</b></dt> 
<dd>reserved for future use (set to 0)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>Bit 0</b></dt> 
<dd>0=off, 1=on</dd> 
<dt><b>Bits 1-31</b></dt> 
<dd>reserved for future use</dd>
</dl> <h3>Get physical (display) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040003</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>Note that the &quot;physical (display)&quot; size is the size of the allocated buffer in memory, not the resolution of the video signal sent to the display device.</p> <h3>Test physical (display) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044003</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set physical (display) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048003</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>The response may not be the same as the request so it must be checked. May be the previous width/height or 0 for unsupported.</p> <h3>Get virtual (buffer) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040004</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>Note that the &quot;virtual (buffer)&quot; size is the portion of buffer that is sent to the display device, not the resolution the buffer itself. This may be smaller than the allocated buffer size in order to implement panning.</p> <h3>Test virtual (buffer) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044004</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set virtual (buffer) width/height</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048004</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>height in pixels</dd>
</dl> <p>The response may not be the same as the request so it must be checked. May be the previous width/height or 0 for unsupported.</p> <h3>Get depth</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040005</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bits per pixel</dd>
</dl> <p>Test depth</p>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044005</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bits per pixel</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bits per pixel</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set depth</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048005</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bits per pixel</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bits per pixel</dd>
</dl> <p>The response may not be the same as the request so it must be checked. May be the previous depth or 0 for unsupported.</p> <h3>Get pixel order</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040006</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>0x0</b></dt> 
<dd>BGR</dd> 
<dt><b>0x1</b></dt> 
<dd>RGB</dd>
</dl> <h3>Test pixel order</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044006</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set pixel order</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048006</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <p>The response may not be the same as the request so it must be checked.</p> <h3>Get alpha mode</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040007</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state</dd>
</dl> <dl> 
<dt><b>0x0</b></dt> 
<dd>Alpha channel enabled (0 = fully opaque)</dd> 
<dt><b>0x1</b></dt> 
<dd>Alpha channel reversed (0 = fully transparent)</dd> 
<dt><b>0x2</b></dt> 
<dd>Alpha channel ignored</dd>
</dl> <h3>Test alpha mode</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044007</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set alpha mode</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048007</dd> 
<dt><b>Request:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>state (as above)</dd>
</dl> <p>The response may not be the same as the request so it must be checked.</p> <h3>Get pitch</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040008</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>bytes per line</dd>
</dl> <h3>Get virtual offset</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00040009</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>X in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>Y in pixels</dd>
</dl> <h3>Test virtual offset</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00044009</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>X in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>Y in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>X in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>Y in pixels</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set virtual offset</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00048009</dd> 
<dt><b>Request:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>X in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>Y in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>8 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>X in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>Y in pixels</dd>
</dl> <p>The response may not be the same as the request so it must be checked. May be the previous offset or 0 for unsupported.</p> <h3>Get overscan</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004000a</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>top in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>bottom in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>left in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>right in pixels</dd>
</dl> <h3>Test overscan</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004400a</dd> 
<dt><b>Request:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>top in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>bottom in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>left in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>right in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>top in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>bottom in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>left in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>right in pixels</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set overscan</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004800a</dd> 
<dt><b>Request:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>top in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>bottom in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>left in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>right in pixels</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>top in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>bottom in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>left in pixels</dd> 
<dt><b>u32</b></dt> 
<dd>right in pixels</dd>
</dl> <p>The response may not be the same as the request so it must be checked. May be the previous overscan or 0 for unsupported.</p> <h3>Get palette</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004000b</dd> 
<dt><b>Request:</b></dt> 
<dd>0 bytes</dd> 
<dt><b>Response:</b></dt> 
<dd>1024 bytes</dd>
</dl> <dl> 
<dt><b>u32...</b></dt> 
<dd>RGBA palette values (index 0 to 255)</dd>
</dl> <h3>Test palette</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004400b</dd> 
<dt><b>Request:</b></dt> 
<dd>24 bytes..1032 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>offset: first palette index to set (0-255)</dd> 
<dt><b>u32</b></dt> 
<dd>length: number of palette entries to set (1-256)</dd> 
<dt><b>u32...</b></dt> 
<dd>RGBA palette values (offset to offset+length-1)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>0=valid, 1=invalid</dd>
</dl> <p>Response is the same as the request (or modified), to indicate if this configuration is supported (in combination with all the other settings). Does not modify the current hardware or frame buffer state.</p> <h3>Set palette</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x0004800b</dd> 
<dt><b>Request:</b></dt> 
<dd>24 bytes..1032 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>offset: first palette index to set (0-255)</dd> 
<dt><b>u32</b></dt> 
<dd>length: number of palette entries to set (1-256)</dd> 
<dt><b>u32...</b></dt> 
<dd>RGBA palette values (offset to offset+length-1)</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>0=valid, 1=invalid</dd>
</dl> <p>The response may not be the same as the request so it must be checked. Palette changes should not be partially applied.</p> <h3>Set Cursor Info</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00008010</dd> 
<dt><b>Request:</b></dt> 
<dd>24 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>width</dd> 
<dt><b>u32</b></dt> 
<dd>height</dd> 
<dt><b>u32</b></dt> 
<dd>(unused)</dd> 
<dt><b>u32</b></dt> 
<dd>pointer to pixels</dd> 
<dt><b>u32</b></dt> 
<dd>hotspotX</dd> 
<dt><b>u32</b></dt> 
<dd>hotspotY</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>0=valid, 1=invalid</dd>
</dl> <p>Format is 32bpp (ARGB). Width and height should be &gt;= 16 and (width * height) &lt;= 64.</p> <h3>Set Cursor State</h3>
<dl> 
<dt><b>Tag:</b></dt> 
<dd>0x00008011</dd> 
<dt><b>Request:</b></dt> 
<dd>16 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>enable (1=visible, 0=invisible)</dd> 
<dt><b>u32</b></dt> 
<dd>x</dd> 
<dt><b>u32</b></dt> 
<dd>y</dd> 
<dt><b>u32</b></dt> 
<dd>flags; 0=display coords, 1=framebuffer coords</dd>
</dl> <dl> 
<dt><b>Response:</b></dt> 
<dd>4 bytes</dd>
</dl> <dl> 
<dt><b>u32</b></dt> 
<dd>0=valid, 1=invalid</dd>
</dl> <p>if Set Cursor Info hasn't been called a default cursor will be used (64x64 with hotspot at 0,0).</p>

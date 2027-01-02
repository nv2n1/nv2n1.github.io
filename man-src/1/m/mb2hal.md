---
title: "mb2hal(1)"
name: "mb2hal"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mb2hal/"
description: "mb2hal – HAL non-realtime component for Modbus"
---

<p><b>mb2hal</b> - HAL non-realtime component for Modbus</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Default component name:</dt> 
<dd>loadusr -W mb2hal config=config_file.ini</dd> 
<dt>Custom component name:</dt> 
<dd>loadusr -Wn mymodule mb2hal config=config_file.ini  </dd>
</dl><h2>DESCRIPTION</h2>
<p>MB2HAL is a generic non-realtime HAL component to communicate with one or more Modbus devices. It supports Modbus RTU and Modbus TCP.</p>

<p>See <a href="http://linuxcnc.org/docs/html/drivers/mb2hal.html">http://linuxcnc.org/docs/html/drivers/mb2hal.html</a> for more information.</p>
 <h2>PINS</h2> <h3>fnct_01_read_coils:</h3>
<dl> 
<dt><b>mb2hal.m.n.bit bit out</b></dt> 
 
<dt><b>mb2hal.m.n.bit-inv bit out</b></dt> 

</dl> <h3>fnct_02_read_discrete_inputs:</h3>
<dl> 
<dt><b>mb2hal.m.n.bit bit out</b></dt> 
 
<dt><b>mb2hal.m.n.bit-inv bit out</b></dt> 

</dl> <h3>fnct_03_read_holding_registers:</h3>
<dl> 
<dt><b>mb2hal.m.n.float float out</b></dt> 
 
<dt><b>mb2hal.m.n.int s32 out</b></dt> 

</dl> <h3>fnct_04_read_input_registers:</h3>
<dl> 
<dt><b>mb2hal.m.n.float float out</b></dt> 
 
<dt><b>mb2hal.m.n.int s32 out</b></dt> 

</dl> <h3>fnct_05_write_single_coil:</h3>
<dl> 
<dt><b>mb2hal.m.n.bit bit in</b></dt> 
<dd>NELEMENTS needs to be 1 or PIN_NAMES must contain just one name.</dd>
</dl> <h3>fnct_06_write_single_register:</h3>
<dl> 
<dt><b>mb2hal.m.n.float float in</b></dt> 
 
<dt><b>mb2hal.m.n.int s32 in</b></dt> 
<dd>NELEMENTS needs to be 1 or PIN_NAMES must contain just one name. Both pin values are added and limited to 65535 (UINT16_MAX). Use one and let the other open (read as 0).</dd>
</dl> <h3>fnct_15_write_multiple_coils:</h3>
<dl> 
<dt><b>mb2hal.m.n.bit bit in</b></dt> 

</dl> <h3>fnct_16_write_multiple_registers:</h3>
<dl> 
<dt><b>mb2hal.m.n.float float in</b></dt> 
 
<dt><b>mb2hal.m.n.int s32 in</b></dt> 
<dd>Both pin values are added and limited to 65535 (UINT16_MAX). Use one and let the other open (read as 0).</dd>
</dl>
 <h3>Each transaction</h3>
<dl> 
<dt><b>mb2hal.m.num_errors u32 in</b></dt> 
<dd>Error counter</dd>
</dl>
<p>m = HAL_TX_NAME or transaction number if not set, n = element number (NELEMENTS) <br/> Example: <br/> mb2hal.00.01.int (TRANSACTION_00, second register) <br/> mb2hal.readStatus.01.bit (HAL_TX_NAME=readStatus, first bit)</p>
 <h2>AUTHOR</h2>
<p>Victor Rocco</p> <h2>LICENSE</h2>
<p>GPL</p>

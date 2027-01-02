---
title: "xbflash.qspi(1)"
name: "xbflash-qspi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbflash-qspi/"
description: "xbflash.qspi – program, erase, and read QSPI flash on accelerator cards"
---

<p>xbflash.qspi – program, erase, and read QSPI flash on accelerator cards</p> <h2>DESCRIPTION</h2>
<p>Usage: xbflash.qspi [options]</p> <h2>OPTIONS</h2>
<p>&quot;SPI flash&quot;</p>
<p><b>--primary</b>, &lt;MCS-path&gt;, must be 1st option</p>
<dl> 
 
<dd>[--secondary &lt;MCS-path&gt;], default is empty <b>--card</b> &lt;BDF&gt; [--force, yes for prompt] [--bar &lt;BAR-index-for-QSPI&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPI&gt;], default is 0x40000</dd>
</dl>
<p>&quot;SPI factory-reset&quot;</p>
<p><b>--factory-reset</b>, must be 1st option</p>
<dl> 
 
<dd>[--dual-flash] <b>--card</b> &lt;BDF&gt; [--force, yes for prompt] [--bar &lt;BAR-index-for-QSPI&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPI&gt;], default is 0x40000</dd>
</dl>
<p>&quot;QSPIPS erase&quot;</p>
<p><b>--qspips-erase</b>, must be 1st option</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--length &lt;length-to-read&gt;], default is 96MB [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000 [--force, yes for prompt]</dd>
</dl>
<p>&quot;QSPIPS flash&quot;</p>
<p><b>--qspips-flash</b>, must be 1st option</p>
<p><b>--input</b> &lt;path-to-qspips-BOOT-BIN-file&gt;</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000 [--force, yes for prompt]</dd>
</dl>
<p>&quot;QSPIPS read back&quot;</p>
<p><b>--qspips-read</b>, must be 1st option</p>
<p><b>--output</b> &lt;output-file-to-save-read-contents&gt;</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--length &lt;length-to-read&gt;], default is 128MB [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000</dd>
</dl>
<p>xbflash.qspi [options]</p>
<p>&quot;SPI flash&quot;</p>
<p><b>--primary</b>, &lt;MCS-path&gt;, must be 1st option</p>
<dl> 
 
<dd>[--secondary &lt;MCS-path&gt;], default is empty <b>--card</b> &lt;BDF&gt; [--force, yes for prompt] [--bar &lt;BAR-index-for-QSPI&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPI&gt;], default is 0x40000</dd>
</dl>
<p>&quot;SPI factory-reset&quot;</p>
<p><b>--factory-reset</b>, must be 1st option</p>
<dl> 
 
<dd>[--dual-flash] <b>--card</b> &lt;BDF&gt; [--force, yes for prompt] [--bar &lt;BAR-index-for-QSPI&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPI&gt;], default is 0x40000</dd>
</dl>
<p>&quot;QSPIPS erase&quot;</p>
<p><b>--qspips-erase</b>, must be 1st option</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--length &lt;length-to-read&gt;], default is 96MB [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000 [--force, yes for prompt]</dd>
</dl>
<p>&quot;QSPIPS flash&quot;</p>
<p><b>--qspips-flash</b>, must be 1st option</p>
<p><b>--input</b> &lt;path-to-qspips-BOOT-BIN-file&gt;</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000 [--force, yes for prompt]</dd>
</dl>
<p>&quot;QSPIPS read back&quot;</p>
<p><b>--qspips-read</b>, must be 1st option</p>
<p><b>--output</b> &lt;output-file-to-save-read-contents&gt;</p>
<p><b>--card</b> &lt;BDF&gt;</p>
<dl> 
 
<dd>[--offset &lt;offset-on-flash-to-start-with&gt;], default is 0 [--length &lt;length-to-read&gt;], default is 128MB [--flash-type &lt;qspips-flash-type&gt;], default is qspi_ps_x2_single [--bar &lt;BAR-index-for-QSPIPS&gt;], default is 0 [--bar-offset &lt;BAR-offset-for-QSPIPS&gt;], default is 0x40000</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>xbflash.qspi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>xbflash.qspi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info xbflash.qspi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

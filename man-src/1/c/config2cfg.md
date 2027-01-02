---
title: "config2cfg(1)"
name: "config2cfg"
section: "1"
letter: "c"
url: "/docs/linux/man/1-config2cfg/"
description: "config2cfg – Atheros Configuration File Converter"
---

<p>config2cfg – Atheros Configuration File Converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>config2cfg [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>config2cfg</b> program converts an SDRAM configuration file used by the Windows Device Manager to the configuration file format used by the Qualcomm Atheros Powerline Toolkit.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<p>There are no options.</p>
 <h2>EXPLANATION</h2>
<p>The Windows Device Manager format consists of 64 ASCII hexadecomal characters. Files usually have a <b>.config</b> extension. File size is at least 64 characters. Excess characters are ignored in input. This means that files can be modified using any text editor and there is no way to detect modification. From a programmin standpoint, ASCII-to-binary convertion and checksum computation is required on input and binary-to-ASCII conversion iw required on output.</p>

<p>The Atheros Powerline Toolkit format consists of 32 binary bytes plus a 4 byte (32 bit) checksum. Files usually have a <b>.cfg</b> extension. File size is always 36 characters. The files can be edited using any hex editor but a new checksum must be computed and inserted after any change. No conversion or computation is required on input or output. Input is ready for direct insertion into a VS_SET_SDRAM message.</p>

<p>Programs <b>int6k</b> and <b>int6kf</b> expect this latter format and so you can use this program determine if a given file has the proper format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The filename of a Windows Device Manager SDRAM configuration file. The file is re-written such that the filename is preserved but the contents are not. Windows Device Manager SDRAM configuration files usually have a <b>.config</b> extension but the program makes no assumption based on filename and does not enforce any filename conventions.  </dd> 
<dt><b>-q</b></dt> 
<dd>Suppresses printing of progress messages. There are no progress messages in this version.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print additional information. There is no additional information printed in this version.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example reads file abc.cfg and validates it. The message shown indicates that the configuration file is the correct size and has a checksums and there are no read errors.</p>

<p> <br/> &gt; chkcfg abc.cfg <br/> chkcfg: abc.cfg looks good</p>

<p>The following example reads three files in succession and reports on each one. You can suppress good news with the <b>-q</b> option.</p>

<p> <br/> # chkcfg abc.cfg def.cfg ghi.cfg <br/> chkcfg: abc.cfg looks good <br/> chkcfg: def.cfg is corrupt <br/> chkcfg: ghi.cfg looks good</p>

<p>The following example displays the SDRAM configuration values in all files having names that match the wildcard pattern <b>sdram*.cfg</b>. We can confirm that the values inside are correct for their filenames. Program output could have been sent to a file and saved for later reference.</p>

<p> <br/> # chknvm -qv sdram*.cfg <br/> ------- sdram32.cfg ------- <br/> SIZE=0x02000000 (32mb) <br/> CONF=0x00143188 <br/> TIM0=0x01E1D491 <br/> TIM1=0x000883D6 <br/> CNTRL=0x00003089 <br/> REF=0x00000366 <br/> CLOCK=0x00000001 <br/> ------- sdram16.cfg ------- <br/> SIZE=0x01000000 (16mb) <br/> CONF=0x00142F68 <br/> TIM0=0x0115124E <br/> TIM1=0x000883D6 <br/> CNTRL=0x00003089 <br/> REF=0x00000493 <br/> CLOCK=0x00000001</p>
 <h2>DISCLAIMER</h2>
<p>The SDRAM file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to change the file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>int6k</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>modpib</b>(<b>1</b>), <b>chknvm</b>(<b>1</b>), <b>chkpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
